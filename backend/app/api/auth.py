from app.schemas.auth import LoginRequest, TokenResponse
from app.services.auth_service import login_user
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.schemas.auth import VerifyEmailRequest
from app.services.verification_service import verify_email_otp

from app.schemas.auth import OrganizationRegisterRequest
from app.services.registration_service import create_organization_account
from app.core.dependencies import get_current_user

from app.schemas.auth import RefreshTokenRequest
from app.services.auth_service import refresh_access_token

from app.services.authorization_service import (
    get_user_roles,
    get_user_permissions
)

from app.schemas.auth import LogoutRequest
from app.services.auth_service import logout_user

from app.schemas.auth import (
    ForgotPasswordRequest,
    ResetPasswordRequest
)

from app.services.password_reset_service import (
    request_password_reset,
    reset_password
)

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/verify-email")
def verify_email(
    request: VerifyEmailRequest,
    db: Session = Depends(get_db)
):

    email = str(request.email).strip().lower()

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=400,
            detail="Invalid verification request."
        )

    success = verify_email_otp(
        db=db,
        user=user,
        otp=request.otp
    )

    if not success:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired verification code."
        )

    return {
        "message": "Email verified successfully."
    }


@router.post("/register")
def register_organization(
    request: OrganizationRegisterRequest,
    db: Session = Depends(get_db)
):
    result = create_organization_account(
        db=db,
        organization_name=request.organization_name,
        admin_name=request.admin_name,
        email=str(request.email).strip().lower(),
        password=request.password
    )

    if not result["success"]:
        raise HTTPException(
            status_code=409,
            detail=result["message"]
        )

    return result


@router.post("/login", response_model=TokenResponse)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    result = login_user(
        db=db,
        email=str(request.email),
        password=request.password
    )

    if not result:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials or account not verified."
        )

    return result


@router.get("/me")
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": str(current_user.id),
        "organization_id": str(current_user.organization_id),
        "full_name": current_user.full_name,
        "email": current_user.email,
        "is_active": current_user.is_active,
        "is_verified": current_user.is_verified
    }


@router.get("/access")
def get_my_access(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    roles = get_user_roles(db, current_user)
    permissions = get_user_permissions(db, current_user)

    return {
        "user": current_user.full_name,
        "roles": [
            role.name for role in roles
        ],
        "permissions": [
            permission.code for permission in permissions
        ]
    }


@router.post("/refresh", response_model=TokenResponse)
def refresh_token(
    request: RefreshTokenRequest,
    db: Session = Depends(get_db)
):
    result = refresh_access_token(
        db=db,
        refresh_token=request.refresh_token
    )

    if not result:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired refresh token."
        )

    return result


@router.post("/logout")
def logout(
    request: LogoutRequest,
    db: Session = Depends(get_db)
):
    success = logout_user(
        db=db,
        refresh_token=request.refresh_token
    )

    if not success:
        raise HTTPException(
            status_code=401,
            detail="Invalid or already revoked refresh token."
        )

    return {
        "message": "Successfully logged out."
    }


@router.post("/forgot-password")
def forgot_password(
    request: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):

    request_password_reset(
        db=db,
        email=request.email
    )

    return {
        "message": (
            "If an eligible account exists, "
            "a password reset link has been sent."
        )
    }


@router.post("/reset-password")
def reset_password_endpoint(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):

    if request.new_password != request.confirm_password:
        raise HTTPException(
            status_code=400,
            detail="Passwords do not match."
        )

    success = reset_password(
        db=db,
        raw_token=request.token,
        new_password=request.new_password
    )

    if not success:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired password reset link."
        )

    return {
        "message": "Password reset successfully. Please log in again."
    }