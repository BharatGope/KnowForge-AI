
from app.core.security import hash_password, verify_password


password = "MyPassword123"

# Generate password hash
hashed = hash_password(password)

print("Hashed Password:", hashed)

# Verify correct password
print("Correct Password:", verify_password(password, hashed))

# Verify incorrect password
print("Wrong Password:", verify_password("WrongPassword", hashed))
