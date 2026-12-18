
import re
import secrets

from sqlalchemy.orm import Session

from app.models.organization import Organization
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole

from app.core.security import hash_password
from app.services.verification_service import send_verification_otp


def create_organization_account(
    db: Session,
    organization_name: str,
    admin_name: str,
    email: str,
    password: str
):

    email = email.strip().lower()

    # Check whether email already exists
    existing_user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if existing_user:
        return {
            "success": False,
            "message": "An account with this email already exists."
        }

    # Generate a unique organization slug
    base_slug = re.sub(
        r"[^a-z0-9]+",
        "-",
        organization_name.lower()
    ).strip("-")

    slug = f"{base_slug}-{secrets.token_hex(3)}"

    try:
        # Create organization
        organization = Organization(
            name=organization_name.strip(),
            slug=slug
        )

        db.add(organization)
        db.flush()

        # Create first organization administrator
        user = User(
            organization_id=organization.id,
            full_name=admin_name.strip(),
            email=email,
            password_hash=hash_password(password),
            is_active=True,
            is_verified=False
        )

        db.add(user)
        db.flush()

        # Create organization admin role
        admin_role = Role(
            organization_id=organization.id,
            name="Organization Admin",
            description="Administrator of the organization"
        )

        db.add(admin_role)
        db.flush()

        # Assign role to administrator
        user_role = UserRole(
            user_id=user.id,
            role_id=admin_role.id
        )

        db.add(user_role)

        # Save all registration records together
        db.commit()

    except Exception:
        db.rollback()
        raise

    # Send verification OTP after database commit
    otp_sent = send_verification_otp(db, user)

    return {
        "success": True,
        "message": (
            "Account created. Verification code sent."
            if otp_sent
            else "Account created, but verification email could not be sent."
        ),
        "email_sent": otp_sent
    }
