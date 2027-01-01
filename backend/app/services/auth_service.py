import jwt

from app.core.jwt_service import decode_token
from app.services.token_service import verify_refresh_token
from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.models.user import User
from app.models.refresh_token import RefreshToken

from app.core.security import verify_password
from app.core.config import settings
from app.core.jwt_service import (
    create_access_token,
    create_refresh_token
)
from app.services.token_service import hash_refresh_token


def login_user(
    db: Session,
    email: str,
    password: str
):

    email = email.strip().lower()

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    # Check credentials
    if not user or not verify_password(
        password,
        user.password_hash
    ):
        return None

    # Check account status
    if not user.is_active:
        return None

    if not user.is_verified:
        return None

    # Generate JWT tokens
    access_token = create_access_token(str(user.id))
    refresh_token = create_refresh_token(str(user.id))

    # Store only the refresh token hash
    token_record = RefreshToken(
        user_id=user.id,
        token_hash=hash_refresh_token(refresh_token),
        expires_at=datetime.now(timezone.utc) + timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS
        )
    )

    db.add(token_record)
    db.commit()

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


def refresh_access_token(db: Session, refresh_token: str):

    try:
        payload = decode_token(
            token=refresh_token,
            expected_type="refresh"
        )

        user_id = payload.get("sub")

        if not user_id:
            return None

    except (jwt.InvalidTokenError, ValueError):
        return None

    token_records = (
        db.query(RefreshToken)
        .filter(
            RefreshToken.user_id == user_id,
            RefreshToken.revoked_at.is_(None)
        )
        .all()
    )

    token_record = None

    for record in token_records:
        if verify_refresh_token(
            refresh_token,
            record.token_hash
        ):
            token_record = record
            break

    if not token_record:
        return None

    now = datetime.now(timezone.utc)

    if token_record.expires_at <= now:
        return None

    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if not user or not user.is_active or not user.is_verified:
        return None

    # Revoke old refresh token
    token_record.revoked_at = now

    # Generate new tokens
    new_access_token = create_access_token(str(user.id))
    new_refresh_token = create_refresh_token(str(user.id))

    new_record = RefreshToken(
        user_id=user.id,
        token_hash=hash_refresh_token(new_refresh_token),
        expires_at=now + timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS
        )
    )

    db.add(new_record)
    db.commit()

    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer"
    }


def logout_user(db: Session, refresh_token: str):

    try:
        payload = decode_token(
            token=refresh_token,
            expected_type="refresh"
        )

        user_id = payload.get("sub")

        if not user_id:
            return False

    except (jwt.InvalidTokenError, ValueError):
        return False

    token_records = (
        db.query(RefreshToken)
        .filter(
            RefreshToken.user_id == user_id,
            RefreshToken.revoked_at.is_(None)
        )
        .all()
    )

    for record in token_records:
        if verify_refresh_token(
            refresh_token,
            record.token_hash
        ):
            record.revoked_at = datetime.now(timezone.utc)
            db.commit()
            return True

    return False