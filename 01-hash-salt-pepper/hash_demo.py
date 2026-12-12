<<<<<<< HEAD
=======

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
>>>>>>> 3ee4b15 (Implement Argon2id password hashing)

<<<<<<< HEAD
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
=======
# Password
password = "password123"

# Create a PasswordHasher
ph = PasswordHasher()

# Generate an Argon2id hash
hash_value = ph.hash(password)

print("Original password:", password)
print("\nArgon2id hash:")
print(hash_value)

<<<<<<< HEAD
# C: Password + Salt + Pepper
hash_c = hashlib.sha256(
    (password + salt + pepper).encode("utf-8")
).hexdigest()

# Display results
print("A: Password only")
print(hash_a)

print("\nB: Password + Salt")
print(hash_b)

print("\nC: Password + Salt + Pepper")
print(hash_c)

print("\nA == B:", hash_a == hash_b)
print("B == C:", hash_b == hash_c)
>>>>>>> b3b1eec (Document hash, salt and pepper experiments)
=======
# Verify the password
try:
    ph.verify(hash_value, password)
    print("\nPassword verification: SUCCESS")
except VerifyMismatchError:
    print("\nPassword verification: FAILED")
>>>>>>> 3ee4b15 (Implement Argon2id password hashing)
