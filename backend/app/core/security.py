"""Security utilities including password hashing, JWT tokens, and 2FA"""
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any
from jose import JWTError, jwt
from passlib.context import CryptContext
import secrets
import qrcode
import io
import base64
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib
import pyotp

from app.core.config import settings

# Password hashing
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
    bcrypt__rounds=12
)

def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash"""
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(
    data: Dict[str, Any],
    expires_delta: Optional[timedelta] = None
) -> str:
    """Create JWT access token"""
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            hours=settings.JWT_EXPIRATION_HOURS
        )
    
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )
    
    return encoded_jwt

def create_refresh_token(data: Dict[str, Any]) -> str:
    """Create JWT refresh token"""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(
        days=settings.JWT_REFRESH_EXPIRATION_DAYS
    )
    to_encode.update({"exp": expire, "type": "refresh"})
    
    encoded_jwt = jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )
    
    return encoded_jwt

def verify_token(token: str) -> Optional[Dict[str, Any]]:
    """Verify JWT token and return payload"""
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )
        return payload
    except JWTError:
        return None

def generate_totp_secret() -> str:
    """Generate a TOTP secret for 2FA"""
    return pyotp.random_base32()

def verify_totp(secret: str, token: str) -> bool:
    """Verify TOTP token"""
    totp = pyotp.TOTP(secret)
    return totp.verify(token)

def generate_qr_code(email: str, secret: str) -> str:
    """Generate QR code for TOTP setup"""
    totp = pyotp.TOTP(secret)
    totp_uri = totp.provisioning_uri(
        name=email,
        issuer_name='Signal Cheak'
    )
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(totp_uri)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    img_base64 = base64.b64encode(buf.getvalue()).decode()
    
    return img_base64

def generate_verification_code() -> str:
    """Generate random 6-digit verification code"""
    return str(int(secrets.token_hex(3), 16))[:6].zfill(6)

def generate_license_key(user_id: int, plan: str) -> str:
    """Generate unique license key"""
    timestamp = int(datetime.now(timezone.utc).timestamp())
    random_part = secrets.token_hex(8)
    license_str = f"{user_id}-{plan}-{timestamp}-{random_part}"
    return base64.b64encode(license_str.encode()).decode()[:32].upper()

class EmailService:
    """Email sending service"""
    
    @staticmethod
    async def send_email(
        to_email: str,
        subject: str,
        html_content: str,
        text_content: Optional[str] = None
    ) -> bool:
        """Send email via SMTP"""
        try:
            msg = MIMEMultipart("alternative")
            msg["Subject"] = subject
            msg["From"] = settings.SMTP_FROM_EMAIL
            msg["To"] = to_email
            
            if text_content:
                part1 = MIMEText(text_content, "plain")
                msg.attach(part1)
            
            part2 = MIMEText(html_content, "html")
            msg.attach(part2)
            
            with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
                server.starttls()
                server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
                server.sendmail(settings.SMTP_FROM_EMAIL, to_email, msg.as_string())
            
            return True
        except Exception as e:
            print(f"Error sending email: {e}")
            return False
    
    @staticmethod
    async def send_verification_email(
        to_email: str,
        verification_code: str
    ) -> bool:
        """Send email verification code"""
        html_content = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background: #000; color: #fff;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                    <h2 style="color: #D4AF37;">Welcome to Signal Cheak</h2>
                    <p>Your email verification code is:</p>
                    <h1 style="color: #D4AF37; letter-spacing: 2px;">{verification_code}</h1>
                    <p>This code will expire in 10 minutes.</p>
                    <p style="color: #999; font-size: 12px;">If you didn't request this code, please ignore this email.</p>
                </div>
            </body>
        </html>
        """
        return await EmailService.send_email(
            to_email,
            "Signal Cheak - Email Verification",
            html_content
        )
    
    @staticmethod
    async def send_password_reset_email(
        to_email: str,
        reset_token: str
    ) -> bool:
        """Send password reset email"""
        reset_url = f"https://signalcheak.com/reset-password?token={reset_token}"
        html_content = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background: #000; color: #fff;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                    <h2 style="color: #D4AF37;">Password Reset Request</h2>
                    <p>Click the link below to reset your password:</p>
                    <p><a href="{reset_url}" style="color: #D4AF37; text-decoration: none;">Reset Password</a></p>
                    <p>This link will expire in 1 hour.</p>
                    <p style="color: #999; font-size: 12px;">If you didn't request this, please ignore this email.</p>
                </div>
            </body>
        </html>
        """
        return await EmailService.send_email(
            to_email,
            "Signal Cheak - Password Reset",
            html_content
        )

    @staticmethod
    async def send_welcome_email(to_email: str, username: str) -> bool:
        """Send welcome email after successful registration"""
        html_content = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background: #000; color: #fff;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                    <h2 style="color: #D4AF37;">Welcome to Signal Cheak, {username}!</h2>
                    <p>Your account has been successfully created.</p>
                    <p>Start exploring the future of investing today:</p>
                    <ul>
                        <li>Real-time market data</li>
                        <li>AI-powered market insights</li>
                        <li>Paper trading simulator</li>
                        <li>Advanced technical analysis</li>
                    </ul>
                    <p style="color: #999; font-size: 12px;">Happy trading! 📈</p>
                </div>
            </body>
        </html>
        """
        return await EmailService.send_email(
            to_email,
            "Welcome to Signal Cheak!",
            html_content
        )
