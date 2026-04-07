from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.backends import default_backend
from cryptography.fernet import Fernet


# -------------------------
# Generate RSA keys (signature)
# -------------------------
def generate_pqc_keys():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )

    public_key = private_key.public_key()

    return {
        "private_key": private_key,
        "public_key": public_key
    }


# -------------------------
# Serialize keys (for API)
# -------------------------
def serialize_public_key(public_key):
    return public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )


def serialize_private_key(private_key):
    return private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )


def load_public_key(data):
    return serialization.load_pem_public_key(data, backend=default_backend())


def load_private_key(data):
    return serialization.load_pem_private_key(data, password=None, backend=default_backend())


# -------------------------
# Symmetric encryption
# -------------------------
def generate_symmetric_key():
    return Fernet.generate_key()


def encrypt_file(data_bytes, key):
    cipher = Fernet(key)
    return cipher.encrypt(data_bytes)


def decrypt_file(encrypted_data, key):
    cipher = Fernet(key)
    return cipher.decrypt(encrypted_data)


# -------------------------
# Sign data
# -------------------------
def sign_data(data_bytes, private_key):
    return private_key.sign(
        data_bytes,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )


# -------------------------
# Verify signature
# -------------------------
def verify_signature(data_bytes, signature, public_key):
    try:
        public_key.verify(
            signature,
            data_bytes,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True
    except Exception:
        return False