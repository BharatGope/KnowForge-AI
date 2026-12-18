from app.db.database import SessionLocal
from app.services.permission_seed_service import seed_permissions
from app.services.permission_seed_service import (
    seed_permissions,
    assign_admin_permissions
)


def main():
    db = SessionLocal()

    try:
        seed_permissions(db)
        assign_admin_permissions(db)
        print("Permissions seeded and assigned successfully!")

    except Exception as error:
        db.rollback()
        print(f"Permission seeding failed: {error}")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()


