import base64
from app.core.pqc import (
    generate_pqc_keys,
    generate_symmetric_key,
    encrypt_file,
    decrypt_file,
    sign_data,
    verify_signature,
    serialize_public_key,
    serialize_private_key,
    load_public_key,
    load_private_key
)


# -------------------------
# Encrypt full payload
# -------------------------
def process_encryption(file_bytes):
    keys = generate_pqc_keys()

    symmetric_key = generate_symmetric_key()
    encrypted_data = encrypt_file(file_bytes, symmetric_key)

    signature = sign_data(file_bytes, keys["private_key"])

    return {
        "encrypted_data": base64.b64encode(encrypted_data).decode(),
        "symmetric_key": base64.b64encode(symmetric_key).decode(),
        "signature": base64.b64encode(signature).decode(),
        "public_keys": {
            "public_key": base64.b64encode(
                serialize_public_key(keys["public_key"])
            ).decode()
        },
        "private_keys": {
            "private_key": base64.b64encode(
                serialize_private_key(keys["private_key"])
            ).decode()
        }
    }


# -------------------------
# Decrypt + verify
# -------------------------
def process_decryption(payload):
    try:
        encrypted_data = base64.b64decode(payload["encrypted_data"])
        symmetric_key = base64.b64decode(payload["symmetric_key"])
        signature = base64.b64decode(payload["signature"])

        public_key = load_public_key(
            base64.b64decode(payload["public_keys"]["public_key"])
        )

        decrypted_data = decrypt_file(encrypted_data, symmetric_key)

        is_valid = verify_signature(
            decrypted_data,
            signature,
            public_key
        )

        return {
            "success": True,
            "signature_valid": is_valid,
            "decrypted_data": base64.b64encode(decrypted_data).decode()
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }