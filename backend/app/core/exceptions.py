"""Exception handling and custom exceptions"""
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import IntegrityError
import logging

logger = logging.getLogger(__name__)

class SignalCheakException(Exception):
    """Base exception for Signal Cheak"""
    def __init__(self, detail: str, status_code: int = 400):
        self.detail = detail
        self.status_code = status_code
        super().__init__(self.detail)

class EmailAlreadyExists(SignalCheakException):
    def __init__(self):
        super().__init__("Email already registered", 409)

class UsernameAlreadyExists(SignalCheakException):
    def __init__(self):
        super().__init__("Username already taken", 409)

class InvalidCredentials(SignalCheakException):
    def __init__(self):
        super().__init__("Invalid email or password", 401)

class UserNotFound(SignalCheakException):
    def __init__(self):
        super().__init__("User not found", 404)

class TokenExpired(SignalCheakException):
    def __init__(self):
        super().__init__("Token has expired", 401)

class InvalidToken(SignalCheakException):
    def __init__(self):
        super().__init__("Invalid token", 401)

class InsufficientPermissions(SignalCheakException):
    def __init__(self):
        super().__init__("Insufficient permissions", 403)

class SubscriptionExpired(SignalCheakException):
    def __init__(self):
        super().__init__("Subscription has expired", 402)

class InvalidLicenseKey(SignalCheakException):
    def __init__(self):
        super().__init__("Invalid or expired license key", 401)

class DeviceLimitExceeded(SignalCheakException):
    def __init__(self):
        super().__init__("Device limit exceeded for this subscription", 429)

class PaymentFailed(SignalCheakException):
    def __init__(self, message: str = "Payment processing failed"):
        super().__init__(message, 402)

class ResourceNotFound(SignalCheakException):
    def __init__(self, resource: str = "Resource"):
        super().__init__(f"{resource} not found", 404)

def setup_exception_handlers(app: FastAPI):
    """Setup exception handlers for the FastAPI app"""
    
    @app.exception_handler(SignalCheakException)
    async def signal_cheak_exception_handler(
        request: Request,
        exc: SignalCheakException
    ):
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail, "status": "error"}
        )
    
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError
    ):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={
                "detail": "Validation error",
                "errors": exc.errors(),
                "status": "error"
            }
        )
    
    @app.exception_handler(IntegrityError)
    async def integrity_error_handler(
        request: Request,
        exc: IntegrityError
    ):
        logger.error(f"Database integrity error: {exc}")
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={
                "detail": "Resource already exists",
                "status": "error"
            }
        )
    
    @app.exception_handler(Exception)
    async def generic_exception_handler(
        request: Request,
        exc: Exception
    ):
        logger.error(f"Unhandled exception: {exc}", exc_info=True)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "detail": "Internal server error",
                "status": "error"
            }
        )
