import random

def bb84_generate_key():
    """Simulate BB84 Quantum Key Distribution."""
    n = 16  # number of qubits

    # Alice's random bits and bases
    alice_bits = [random.randint(0, 1) for _ in range(n)]
    alice_bases = [random.choice(['Z', 'X']) for _ in range(n)]

    # Bob’s random bases
    bob_bases = [random.choice(['Z', 'X']) for _ in range(n)]

    # Shared key from matching bases
    shared_key = [alice_bits[i] for i in range(n) if alice_bases[i] == bob_bases[i]]

    print("\n[QKD Simulation]")
    print("Alice bits:  ", alice_bits)
    print("Alice bases: ", alice_bases)
    print("Bob bases:   ", bob_bases)
    print("Shared key:  ", shared_key)

    return shared_key
