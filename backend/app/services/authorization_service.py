from sqlalchemy.orm import Session

from app.models.user_role import UserRole
from app.models.role import Role
from app.models.role_permission import RolePermission
from app.models.permission import Permission
from app.models.user import User


def get_user_roles(
    db: Session,
    user: User
):
    roles = (
        db.query(Role)
        .join(UserRole, UserRole.role_id == Role.id)
        .filter(
            UserRole.user_id == user.id,
            Role.organization_id == user.organization_id,
            Role.is_active.is_(True)
        )
        .all()
    )

    return roles


def get_user_permissions(
    db: Session,
    user: User
):
    permissions = (
        db.query(Permission)
        .join(
            RolePermission,
            RolePermission.permission_id == Permission.id
        )
        .join(
            Role,
            Role.id == RolePermission.role_id
        )
        .join(
            UserRole,
            UserRole.role_id == Role.id
        )
        .filter(
            UserRole.user_id == user.id,
            Role.organization_id == user.organization_id,
            Role.is_active.is_(True)
        )
        .distinct()
        .all()
    )

    return permissions