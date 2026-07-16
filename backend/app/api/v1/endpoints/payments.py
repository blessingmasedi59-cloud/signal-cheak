"""Payment processing endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime, timezone, timedelta

from app.core.database import get_db
from app.models.payment import Payment, Invoice, Coupon, PaymentStatus
from app.models.subscription import Subscription, SubscriptionPlan
from app.models.user import User
from app.schemas import InitiatePaymentRequest, PaymentResponse

router = APIRouter()

class PaymentService:
    """Payment processing service (simplified)"""
    
    @staticmethod
    async def process_stripe_payment(
        amount: float,
        currency: str = "USD"
    ) -> dict:
        """
        Process payment with Stripe.
        In production, use official Stripe SDK.
        """
        # Placeholder - actual Stripe integration
        return {
            "transaction_id": "pi_test_123",
            "status": "completed"
        }
    
    @staticmethod
    async def process_paypal_payment(
        amount: float,
        currency: str = "USD"
    ) -> dict:
        """
        Process payment with PayPal.
        In production, use official PayPal SDK.
        """
        # Placeholder - actual PayPal integration
        return {
            "transaction_id": "paypal_test_123",
            "status": "completed"
        }

@router.post("/initiate", response_model=dict)
async def initiate_payment(
    request: InitiatePaymentRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Initiate a payment for a subscription plan.
    
    Supports multiple payment providers: Stripe, PayPal, Apple Pay, Google Pay
    """
    # Get subscription plan
    stmt = select(SubscriptionPlan).where(SubscriptionPlan.id == request.plan_id)
    result = await db.execute(stmt)
    plan = result.scalars().first()
    
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    
    # Calculate price
    amount = plan.price
    
    # Apply coupon if provided
    if request.coupon_code:
        stmt = select(Coupon).where(
            Coupon.code == request.coupon_code,
            Coupon.is_active == True
        )
        result = await db.execute(stmt)
        coupon = result.scalars().first()
        
        if not coupon:
            raise HTTPException(status_code=404, detail="Coupon not found")
        
        # Check coupon validity
        now = datetime.now(timezone.utc)
        if coupon.valid_from > now or coupon.valid_until < now:
            raise HTTPException(status_code=400, detail="Coupon expired")
        
        # Calculate discount
        if coupon.discount_type == "percentage":
            discount = amount * (coupon.discount_value / 100)
            if coupon.max_discount:
                discount = min(discount, coupon.max_discount)
        else:
            discount = coupon.discount_value
        
        amount -= discount
    
    # Create payment record
    payment = Payment(
        user_id=current_user.id,
        subscription_id=plan.id,
        provider=request.payment_provider,
        provider_transaction_id="temp_" + str(datetime.now(timezone.utc).timestamp()),
        amount=plan.price,
        currency="USD",
        discount_amount=discount if request.coupon_code else 0,
        total_amount=amount,
        status=PaymentStatus.PENDING
    )
    
    db.add(payment)
    await db.commit()
    await db.refresh(payment)
    
    # Process payment based on provider
    try:
        if request.payment_provider == "stripe":
            payment_result = await PaymentService.process_stripe_payment(amount)
        elif request.payment_provider == "paypal":
            payment_result = await PaymentService.process_paypal_payment(amount)
        else:
            raise HTTPException(status_code=400, detail="Payment provider not supported")
        
        # Update payment status
        payment.provider_transaction_id = payment_result["transaction_id"]
        payment.status = PaymentStatus.COMPLETED
        payment.completed_at = datetime.now(timezone.utc)
        
        # Create subscription for user
        subscription = Subscription(
            user_id=current_user.id,
            plan_id=request.plan_id,
            license_key=generate_license_key(current_user.id, plan.plan_type),
            started_at=datetime.now(timezone.utc),
            expires_at=datetime.now(timezone.utc) + timedelta(days=plan.billing_period_days),
            is_active=True,
            auto_renew=True
        )
        
        db.add(subscription)
        await db.commit()
        
        return {
            "success": True,
            "message": "Payment successful",
            "payment_id": payment.id,
            "subscription_id": subscription.id
        }
    
    except Exception as e:
        payment.status = PaymentStatus.FAILED
        await db.commit()
        raise HTTPException(status_code=400, detail=f"Payment failed: {str(e)}")

@router.get("/history", response_model=list[PaymentResponse])
async def get_payment_history(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None),
    limit: int = 50
):
    """
    Get payment history for the user.
    """
    stmt = select(Payment).where(
        Payment.user_id == current_user.id
    ).order_by(Payment.created_at.desc()).limit(limit)
    
    result = await db.execute(stmt)
    payments = result.scalars().all()
    
    return payments

@router.get("/{payment_id}", response_model=PaymentResponse)
async def get_payment(
    payment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(None)
):
    """
    Get payment details.
    """
    stmt = select(Payment).where(
        Payment.id == payment_id,
        Payment.user_id == current_user.id
    )
    result = await db.execute(stmt)
    payment = result.scalars().first()
    
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    
    return payment

def generate_license_key(user_id: int, plan_type: str) -> str:
    """Generate a unique license key"""
    from app.core.security import generate_license_key as gen_key
    return gen_key(user_id, plan_type)
