import time
import random
from datetime import datetime


# -------------------------
# Simulate network latency
# -------------------------
def simulate_latency():
    delay = random.uniform(0.2, 1.0)  # seconds
    time.sleep(delay)
    return round(delay, 3)


# -------------------------
# Transmit data
# -------------------------
def transmit_data(payload):
    start_time = time.time()

    latency = simulate_latency()

    end_time = time.time()
    total_time = round(end_time - start_time, 3)

    transmission_packet = {
        "payload": payload,
        "metadata": {
            "status": "transmitted",
            "latency_seconds": latency,
            "total_time_seconds": total_time,
            "timestamp": datetime.now().isoformat()
        }
    }

    return transmission_packet


# -------------------------
# Receive data
# -------------------------
def receive_data(packet):
    payload = packet.get("payload")

    metadata = packet.get("metadata", {})
    metadata["status"] = "received"

    return {
        "payload": payload,
        "metadata": metadata
    }