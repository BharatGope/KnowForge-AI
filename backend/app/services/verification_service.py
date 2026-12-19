
import secrets
import hmac
import hashlib

from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.email_verification import EmailVerificationToken
from app.models.user import User
from app.services.email_service import send_email


def generate_otp() -> str:
    return f"{secrets.randbelow(1_000_000):06d}"


def hash_otp(otp: str) -> str:
    return hmac.new(
        settings.JWT_SECRET_KEY.encode("utf-8"),
        otp.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()


def verify_otp(otp: str, stored_hash: str) -> bool:
    return hmac.compare_digest(
        hash_otp(otp),
        stored_hash
    )


def send_verification_otp(
    db: Session,
    user: User
) -> bool:

    now = datetime.now(timezone.utc)

    # Check resend cooldown
    existing = (
        db.query(EmailVerificationToken)
        .filter(
            EmailVerificationToken.user_id == user.id,
            EmailVerificationToken.used_at.is_(None)
        )
        .order_by(EmailVerificationToken.created_at.desc())
        .first()
    )

    if existing and (now - existing.last_sent_at).total_seconds() < 60:
        return False

    # Generate OTP
    otp = generate_otp()

    # Store OTP hash
    token = EmailVerificationToken(
        user_id=user.id,
        code_hash=hash_otp(otp),
        expires_at=now + timedelta(minutes=10),
        last_sent_at=now
    )

    db.add(token)

    try:
        email_sent = send_email(
            recipient=user.email,
            subject="KnowForge AI - Email Verification",
            body=f"""
Hello {user.full_name},

Your KnowForge AI verification code is:

{otp}

This code expires in 10 minutes.

If you did not request this, please ignore this email.
"""
        )

        if not email_sent:
            db.rollback()
            return False

        db.commit()
        return True

    except Exception:
        db.rollback()
        raise

def verify_email_otp(
    db: Session,
    user: User,
    otp: str
) -> bool:

    now = datetime.now(timezone.utc)

    if user.is_verified:
        return True

    token = (
        db.query(EmailVerificationToken)
        .filter(
            EmailVerificationToken.user_id == user.id,
            EmailVerificationToken.used_at.is_(None)
        )
        .order_by(EmailVerificationToken.created_at.desc())
        .first()
    )

    if not token:
        return False

    # Check expiration
    if token.expires_at <= now:
        return False

    # Maximum five incorrect attempts
    if token.attempt_count >= 5:
        return False

    # Verify OTP
    if not verify_otp(otp, token.code_hash):
        token.attempt_count += 1
        db.commit()
        return False

    # Mark OTP as used
    token.used_at = now

    # Verify user's email
    user.is_verified = True

    db.commit()

    return True