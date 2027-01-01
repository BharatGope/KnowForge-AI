from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User

from app.core.dependencies import get_current_user
from app.services.authorization_service import get_user_permissions


def require_permission(permission_code: str):

    def permission_checker(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):

        permissions = get_user_permissions(
            db=db,
            user=current_user
        )

        has_permission = any(
            permission.code == permission_code
            for permission in permissions
        )

        if not has_permission:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to perform this action."
            )

        return current_user

    return permission_checker