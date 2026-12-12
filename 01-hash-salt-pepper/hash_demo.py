
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

# Password
password = "password123"

# Create a PasswordHasher
ph = PasswordHasher()

# Generate an Argon2id hash
hash_value = ph.hash(password)

print("Original password:", password)
print("\nArgon2id hash:")
print(hash_value)

# Verify the password
try:
    ph.verify(hash_value, password)
    print("\nPassword verification: SUCCESS")
except VerifyMismatchError:
    print("\nPassword verification: FAILED")
