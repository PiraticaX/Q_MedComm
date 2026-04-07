import random


# -------------------------
# Generate random bits (0/1)
# -------------------------
def generate_bits(n: int):
    return [random.randint(0, 1) for _ in range(n)]


# -------------------------
# Generate random bases (Z or X)
# -------------------------
def generate_bases(n: int):
    return [random.choice(["Z", "X"]) for _ in range(n)]


# -------------------------
# Measurement simulation
# -------------------------
def measure(bits, sender_bases, receiver_bases):
    measured = []

    for i in range(len(bits)):
        if sender_bases[i] == receiver_bases[i]:
            # Same basis → correct measurement
            measured.append(bits[i])
        else:
            # Different basis → random result
            measured.append(random.randint(0, 1))

    return measured


# -------------------------
# Key sifting (keep only matching bases)
# -------------------------
def sift_key(sender_bases, receiver_bases, measured_bits):
    key = []
    matching_indices = []

    for i in range(len(sender_bases)):
        if sender_bases[i] == receiver_bases[i]:
            key.append(measured_bits[i])
            matching_indices.append(i)

    return key, matching_indices


# -------------------------
# BB84 Protocol Simulation
# -------------------------
def run_bb84(n: int = 128):
    # Step 1: Alice generates bits + bases
    sender_bits = generate_bits(n)
    sender_bases = generate_bases(n)

    # Step 2: Bob chooses random bases
    receiver_bases = generate_bases(n)

    # Step 3: Measurement
    measured_bits = measure(sender_bits, sender_bases, receiver_bases)

    # Step 4: Key sifting
    shared_key, matching_indices = sift_key(
        sender_bases, receiver_bases, measured_bits
    )

    # Step 5: Agreement ratio
    agreement_ratio = len(shared_key) / n if n > 0 else 0

    return {
        "sender_bits": sender_bits,
        "sender_bases": sender_bases,
        "receiver_bases": receiver_bases,
        "measured_bits": measured_bits,
        "matching_indices": matching_indices,
        "shared_key": shared_key,
        "agreement_ratio": round(agreement_ratio, 3),
        "key_length": len(shared_key)
    }