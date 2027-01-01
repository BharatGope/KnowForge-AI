import secrets
import hmac
import hashlib

from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import hash_password

from app.models.user import User
from app.models.refresh_token import RefreshToken
from app.models.password_reset_token import PasswordResetToken

from app.services.email_service import send_email


def hash_reset_token(token: str) -> str:

    return hmac.new(
        settings.PASSWORD_RESET_SECRET.encode("utf-8"),
        token.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()


def request_password_reset(
    db: Session,
    email: str
):

    email = email.strip().lower()

    user = (
        db.query(User)
        .filter(
            User.email == email,
            User.is_active.is_(True),
            User.is_verified.is_(True)
        )
        .first()
    )

    # Always allow the API to return a generic response.
    if not user:
        return

    now = datetime.now(timezone.utc)

    # Enforce a 60-second cooldown.
    latest_token = (
        db.query(PasswordResetToken)
        .filter(
            PasswordResetToken.user_id == user.id
        )
        .order_by(
            PasswordResetToken.created_at.desc()
        )
        .first()
    )

    if latest_token:
        elapsed = (
            now - latest_token.created_at
        ).total_seconds()

        if elapsed < 60:
            return

    # Invalidate previous unused reset tokens.
    old_tokens = (
        db.query(PasswordResetToken)
        .filter(
            PasswordResetToken.user_id == user.id,
            PasswordResetToken.used_at.is_(None)
        )
        .all()
    )

    for old_token in old_tokens:
        old_token.used_at = now

    # Generate a secure random token.
    raw_token = secrets.token_urlsafe(32)

    token_record = PasswordResetToken(
        user_id=user.id,
        token_hash=hash_reset_token(raw_token),
        expires_at=now + timedelta(
            minutes=settings.PASSWORD_RESET_TOKEN_EXPIRE_MINUTES
        )
    )

    db.add(token_record)

    # Store the token before sending the email.
    db.commit()

    reset_link = (
        f"{settings.FRONTEND_URL.rstrip('/')}"
        f"/reset-password?token={raw_token}"
    )

    email_sent = send_email(
        recipient=user.email,
        subject="KnowForge AI - Password Reset",
        body=f"""
Hello {user.full_name},

We received a request to reset your KnowForge AI password.

Click the link below to create a new password:

{reset_link}

This link expires in 15 minutes and can only be used once.

If you did not request a password reset, please ignore this email.

Regards,
KnowForge AI Team
"""
    )

    # Invalidate the token if the email could not be sent.
    if not email_sent:
        token_record.used_at = datetime.now(timezone.utc)
        db.commit()


def reset_password(
    db: Session,
    raw_token: str,
    new_password: str
) -> bool:

    now = datetime.now(timezone.utc)

    token_hash = hash_reset_token(raw_token)

    # Lock the token row to prevent concurrent reuse.
    token_record = (
        db.query(PasswordResetToken)
        .filter(
            PasswordResetToken.token_hash == token_hash,
            PasswordResetToken.used_at.is_(None)
        )
        .with_for_update()
        .first()
    )

    if not token_record:
        return False

    if token_record.expires_at <= now:
        return False

    user = (
        db.query(User)
        .filter(
            User.id == token_record.user_id,
            User.is_active.is_(True)
        )
        .first()
    )

    if not user:
        return False

    try:
        # Securely hash the new password using Argon2.
        user.password_hash = hash_password(new_password)

        # Mark this reset token as used.
        token_record.used_at = now

        # Invalidate all other reset tokens for this user.
        other_tokens = (
            db.query(PasswordResetToken)
            .filter(
                PasswordResetToken.user_id == user.id,
                PasswordResetToken.used_at.is_(None)
            )
            .all()
        )

        for token in other_tokens:
            token.used_at = now

        # Revoke all existing refresh-token sessions.
        active_sessions = (
            db.query(RefreshToken)
            .filter(
                RefreshToken.user_id == user.id,
                RefreshToken.revoked_at.is_(None)
            )
            .all()
        )

        for session in active_sessions:
            session.revoked_at = now

        db.commit()

        return True

    except Exception:
        db.rollback()
        raise