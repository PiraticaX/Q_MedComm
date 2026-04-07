# Quantum-Secure Medical Data Transmission System (Q-MedComm)

## Overview

Q-MedComm is a Quantum AI-powered secure communication system designed for transmitting sensitive medical data such as MRI and CT scans.

It combines:
- Quantum Key Distribution (QKD - BB84 simulation)
- Post-Quantum Cryptography (Kyber + Dilithium)
- Real-time attack detection

---

## Features

- Quantum key generation (BB84)
- Post-quantum encryption (Kyber)
- Digital signatures (Dilithium)
- Secure file transmission
- Attack simulation (tampering detection)
- Real-time logs and metrics dashboard

---

## System Architecture

Hospital A → QKD → Encryption → Transmission → Hospital B → Decryption → Verification

---

## Tech Stack

### Backend
- FastAPI
- pqcrypto (Kyber, Dilithium)
- Cryptography (Fernet)

### Frontend
- React (Vite)
- Axios

---

## Demo Flow

1. Generate quantum key
2. Upload DICOM file
3. Encrypt data
4. Transmit data
5. Receive data
6. Decrypt and verify

---

## Attack Simulation

- Data tampering
- Signature corruption
- QKD disturbance

---

## How to Run

### Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py