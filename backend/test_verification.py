from app.services.verification_service import (
    generate_otp,
    hash_otp,
    verify_otp
)

# Generate OTP
otp = generate_otp()

# Hash OTP
hashed_otp = hash_otp(otp)

print("Generated OTP:", otp)
print("Hashed OTP:", hashed_otp)

# Verify correct OTP
print("Correct OTP:", verify_otp(otp, hashed_otp))

# Verify incorrect OTP
print("Wrong OTP:", verify_otp("000000", hashed_otp))