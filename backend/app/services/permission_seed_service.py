from sqlalchemy.orm import Session

from app.models.permission import Permission
from app.models.role import Role
from app.models.role_permission import RolePermission


DEFAULT_PERMISSIONS = [
    # Knowledge permissions
    ("knowledge.create", "Create knowledge", "Knowledge"),
    ("knowledge.read", "View knowledge", "Knowledge"),
    ("knowledge.update", "Update knowledge", "Knowledge"),
    ("knowledge.delete", "Delete knowledge", "Knowledge"),
    ("knowledge.approve", "Approve knowledge", "Knowledge"),

    # User permissions
    ("users.create", "Create users", "Users"),
    ("users.read", "View users", "Users"),
    ("users.update", "Update users", "Users"),
    ("users.delete", "Delete users", "Users"),
    ("users.manage", "Manage users", "Users"),

    # Role permissions
    ("roles.create", "Create roles", "Roles"),
    ("roles.read", "View roles", "Roles"),
    ("roles.update", "Update roles", "Roles"),
    ("roles.delete", "Delete roles", "Roles"),
    ("roles.manage", "Manage roles", "Roles"),

    # Analytics permissions
    ("analytics.view", "View analytics", "Analytics"),
    ("analytics.export", "Export analytics", "Analytics"),

    # Organization permissions
    ("organization.read", "View organization", "Organization"),
    ("organization.update", "Update organization", "Organization"),
]


def seed_permissions(db: Session):

    for code, description, module in DEFAULT_PERMISSIONS:

        existing = (
            db.query(Permission)
            .filter(Permission.code == code)
            .first()
        )

        if existing:
            continue

        permission = Permission(
            code=code,
            description=description,
            module=module
        )

        db.add(permission)

    db.commit()



def assign_admin_permissions(db: Session):

    admin_role = (
        db.query(Role)
        .filter(Role.name == "Organization Admin")
        .all()
    )

    for role in admin_role:

        permissions = db.query(Permission).all()

        for permission in permissions:

            existing = (
                db.query(RolePermission)
                .filter(
                    RolePermission.role_id == role.id,
                    RolePermission.permission_id == permission.id
                )
                .first()
            )

            if existing:
                continue

            assignment = RolePermission(
                role_id=role.id,
                permission_id=permission.id
            )

            db.add(assignment)

    db.commit()