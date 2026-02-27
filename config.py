# config.py

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5000

# Pre-shared master password (used for key derivation)
MASTER_PASSWORD = b"SuperSecureSharedPassword123"

# PBKDF2 settings
SALT = b"secure_salt_value"
ITERATIONS = 100000

BUFFER_SIZE = 4096