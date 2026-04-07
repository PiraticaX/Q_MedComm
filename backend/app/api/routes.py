from fastapi import APIRouter, UploadFile, File
from datetime import datetime
import base64

from app.core.qkd import run_bb84
from app.core.encryption import process_encryption, process_decryption
from app.core.transmission import transmit_data, receive_data
from app.core.attack import (
    tamper_encrypted_data,
    tamper_signature,
    simulate_qkd_attack
)

router = APIRouter()

# -------------------------
# In-memory state (PoC only)
# -------------------------
LOGS = []
LAST_QKD = {}
LAST_PACKET = {}
LAST_DECRYPTED = {}


def add_log(message: str):
    timestamp = datetime.now().strftime("%H:%M:%S")
    LOGS.append(f"[{timestamp}] {message}")


# -------------------------
# Health Check
# -------------------------
@router.get("/health")
def health_check():
    add_log("Health check called")
    return {"status": "OK"}


# -------------------------
# Step 1: Generate QKD Key
# -------------------------
@router.post("/generate-key")
def generate_key():
    global LAST_QKD

    result = run_bb84()
    LAST_QKD = result

    add_log("QKD key generated")
    add_log(f"Agreement ratio: {result['agreement_ratio']}")

    return result


# -------------------------
# Step 2: Encrypt File
# -------------------------
@router.post("/encrypt")
async def encrypt_file(file: UploadFile = File(...)):
    global LAST_PACKET

    file_bytes = await file.read()

    enc_payload = process_encryption(file_bytes)

    add_log("File encrypted using PQC (Kyber + Dilithium)")

    LAST_PACKET = enc_payload

    return {
        "message": "File encrypted",
        "payload": enc_payload
    }


# -------------------------
# Step 3: Transmit
# -------------------------
@router.post("/transmit")
def transmit():
    global LAST_PACKET

    packet = transmit_data(LAST_PACKET)

    add_log("Data transmitted from Hospital A → B")
    add_log(f"Latency: {packet['metadata']['latency_seconds']}s")

    LAST_PACKET = packet

    return packet


# -------------------------
# Step 4: Receive
# -------------------------
@router.post("/receive")
def receive():
    global LAST_PACKET

    received = receive_data(LAST_PACKET)

    add_log("Data received at Hospital B")

    LAST_PACKET = received["payload"]

    return received


# -------------------------
# Step 5: Decrypt
# -------------------------
@router.post("/decrypt")
def decrypt():
    global LAST_PACKET, LAST_DECRYPTED

    result = process_decryption(LAST_PACKET)

    if result["success"]:
        add_log("Decryption successful")

        if result["signature_valid"]:
            add_log("Signature verified ✅")
        else:
            add_log("Signature invalid ❌")

    else:
        add_log("Decryption failed ❌")

    LAST_DECRYPTED = result

    return result


# -------------------------
# Attack: Tamper Data
# -------------------------
@router.post("/attack/tamper")
def attack_tamper():
    global LAST_PACKET

    result = tamper_encrypted_data(LAST_PACKET)

    LAST_PACKET = result["payload"]

    add_log("⚠️ Attack: Encrypted data tampered")

    return result


# -------------------------
# Attack: Signature
# -------------------------
@router.post("/attack/signature")
def attack_signature():
    global LAST_PACKET

    result = tamper_signature(LAST_PACKET)

    LAST_PACKET = result["payload"]

    add_log("⚠️ Attack: Signature corrupted")

    return result


# -------------------------
# Attack: QKD
# -------------------------
@router.post("/attack/qkd")
def attack_qkd():
    result = simulate_qkd_attack(LAST_QKD)

    add_log("⚠️ QKD attack simulated")

    return result


# -------------------------
# Logs
# -------------------------
@router.get("/logs")
def get_logs():
    return {"logs": LOGS[-50:]}


# -------------------------
# Metrics
# -------------------------
@router.get("/metrics")
def get_metrics():
    return {
        "qkd_generated": bool(LAST_QKD),
        "packet_available": bool(LAST_PACKET),
        "last_decryption": LAST_DECRYPTED.get("success", False),
        "system_status": "operational"
    }