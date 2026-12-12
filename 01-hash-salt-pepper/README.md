
# 01. Hash Function, Salt and Pepper

## 1. Learning Objectives

Understand how hash functions work and how salt and pepper improve password security.

## 2. Topics

- Hash functions
- SHA-256
- One-way properties
- Avalanche effect
- Salt
- Pepper
- Password hashing
- Argon2id

## 3. Experiments

- [x] Experiment 1: Generate a SHA-256 hash.
- [x] Experiment 2: Compare hash values for different inputs.
- [x] Experiment 3: Generate different hashes using salt.
- [x] Experiment 4: Understand pepper.
- [x] Experiment 5: Implement password hashing with Argon2id.

## 4. Key Findings

### Experiment 1: SHA-256

- SHA-256 generates a 256-bit hash value.
- The hexadecimal representation consists of 64 characters.
- The same input always generates the same hash value.

### Experiment 2: Different Inputs

- Changing one character in the input produces a significantly different hash.
- SHA-256 always generates a 256-bit hash value.

### Experiment 3: Salt

- The same password with different salts produces different hash values.
- Salt helps prevent identical passwords from producing identical hashes.
- Salt makes precomputed attacks, such as rainbow table attacks, more difficult.
- Salt does not need to be kept secret.

### Experiment 4: Pepper

- Adding pepper changes the hash value.
- Pepper should be kept secret.
- Pepper should be stored separately from the password database.

### Experiment 5: Argon2id

- Installed the `argon2-cffi` Python library.
- Generated a password hash using Argon2id.
- Argon2id automatically generates a random salt.
- The same password can produce different hash values because of the random salt.
- Verified the password using `ph.verify()`.
- Password verification was successful.

#### Argon2id Configuration

- Algorithm: Argon2id
- Version: 19
- Memory cost: 65536 KiB (64 MiB)
- Time cost: 3
- Parallelism: 4

### Conclusion

Salt and pepper provide different layers of protection for password storage.

SHA-256 alone is not recommended for password storage. Dedicated password hashing algorithms, such as Argon2id, should be used.

Argon2id uses computational and memory costs to make password-guessing attacks more difficult.

<<<<<<< HEAD
<<<<<<< HEAD
The salt and pepper experiments are simplified demonstrations.
They are not production-ready password storage implementations.

=======
>>>>>>> 40943de (Document Argon2id password hashing experiment)
=======
The salt and pepper experiments are simplified demonstrations.
They are not production-ready password storage implementations.

>>>>>>> 80782a8 (Clarify password storage experiment limitations)
## 5. References

- OWASP Password Storage Cheat Sheet
- Python hashlib documentation
- Python secrets documentation
<<<<<<< HEAD
- argon2-cffi documentation
=======
- argon2-cffi documentation
>>>>>>> 40943de (Document Argon2id password hashing experiment)
