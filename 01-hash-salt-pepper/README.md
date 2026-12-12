# 01. Hash Function, Salt and Pepper

## 1. Learning Objectives

Understand how hash functions work and how salt and pepper improve password security.

## 2. Topics

- Hash functions
- SHA-256
- One-way properties
- Salt
- Pepper
- Password hashing

## 3. Experiments

- [ ] Experiment 1: Generate a SHA-256 hash.
- [ ] Experiment 2: Compare hash values for different inputs.
- [ ] Experiment 3: Generate different hashes using salt.
- [ ] Experiment 4: Understand pepper.
- [ ] Experiment 5: Implement password hashing with Argon2id.

## 4. Key Findings

To be completed.

## 5. References

- OWASP Password Storage Cheat Sheet
- Python hashlib documentation
- Python secrets documentation

## 6. Key Findings

### Experiment 1: SHA-256

- SHA-256 generates a 256-bit hash value.
- The hexadecimal representation consists of 64 characters.
- Changing one character in the input produces a significantly different hash.
- The same input always generates the same hash value.

### Conclusion

SHA-256 is a one-way hash function.
However, SHA-256 alone is not recommended
for password storage.


## Experiment 2: Salt

### Objective
Understand how a salt changes the hash value
even when the password remains the same.

### Test Conditions

- Password: password123
- Salt 1: random_salt_A
- Salt 2: random_salt_B

### Findings

- The same password with different salts produces different hash values.
- A salt helps prevent identical passwords from producing identical hashes.
- A salt makes precomputed attacks, such as rainbow table attacks, more difficult.
- A salt does not need to be kept secret.

### Conclusion

A salt is a unique random value added to a password
before hashing.

It helps protect password hashes against
precomputed attacks.


## Experiment 3: Salt and Pepper

### Objective
Compare SHA-256 hashes generated using:
- Password only
- Password + Salt
- Password + Salt + Pepper

### Results

| Pattern | Hash |
|---|---|
| Password only | ef92b778... |
| Password + Salt | 0e43d6f7... |
| Password + Salt + Pepper | d0989fe3... |

### Findings
- Adding a salt changes the hash value.
- Adding a pepper also changes the hash value.
- Salt can be stored with the password hash.
- Pepper should be stored separately as a secret.

### Conclusion
Salt and pepper provide different layers of protection
for password storage.

