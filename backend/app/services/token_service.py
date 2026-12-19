import hmac
import hashlib

from app.core.config import settings


def hash_refresh_token(token: str) -> str:
    return hmac.new(
        settings.JWT_SECRET_KEY.encode("utf-8"),
        token.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()


def verify_refresh_token(
    token: str,
    hashed_token: str
) -> bool:
    return hmac.compare_digest(
        hash_refresh_token(token),
        hashed_token
    )