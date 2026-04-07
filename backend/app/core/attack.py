import base64
import random


# -------------------------
# Attack 1: Tamper encrypted data
# -------------------------
def tamper_encrypted_data(payload):
    try:
        encrypted_data = base64.b64decode(payload["encrypted_data"])

        # Convert to mutable
        corrupted = bytearray(encrypted_data)

        # Flip random byte
        if len(corrupted) > 0:
            index = random.randint(0, len(corrupted) - 1)
            corrupted[index] ^= 0xFF  # bit flip

        # Encode back
        payload["encrypted_data"] = base64.b64encode(bytes(corrupted)).decode()

        return {
            "status": "tampered",
            "message": "Encrypted data has been modified",
            "payload": payload
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


# -------------------------
# Attack 2: Corrupt signature
# -------------------------
def tamper_signature(payload):
    try:
        signature = base64.b64decode(payload["signature"])

        corrupted = bytearray(signature)

        if len(corrupted) > 0:
            index = random.randint(0, len(corrupted) - 1)
            corrupted[index] ^= 0xAA

        payload["signature"] = base64.b64encode(bytes(corrupted)).decode()

        return {
            "status": "tampered",
            "message": "Signature has been corrupted",
            "payload": payload
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


# -------------------------
# Attack 3: Simulate QKD eavesdropping
# -------------------------
def simulate_qkd_attack(qkd_result):
    try:
        key = qkd_result.get("shared_key", [])

        if len(key) == 0:
            return {
                "status": "no_key",
                "message": "No key available"
            }

        corrupted_key = key.copy()

        # Flip ~20% bits
        flips = max(1, int(len(corrupted_key) * 0.2))

        for _ in range(flips):
            idx = random.randint(0, len(corrupted_key) - 1)
            corrupted_key[idx] = 1 - corrupted_key[idx]

        return {
            "status": "compromised",
            "original_key": key,
            "corrupted_key": corrupted_key,
            "message": "QKD key disturbed — possible eavesdropping"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }