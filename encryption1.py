from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"


def load_or_create_key():
    # If key file already exists → load it
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()
    else:
        # First time only → generate and SAVE it
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        return key


# ✅ Always loads the SAME key — never regenerates on restart
key = load_or_create_key()
cipher = Fernet(key)


def encrypt_password(password):
    return cipher.encrypt(password.encode()).decode()


def decrypt_password(password):
    return cipher.decrypt(password.encode()).decode()