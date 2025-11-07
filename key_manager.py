from qkd_simulator import bb84_generate_key
import hashlib

class KeyManager:
    def __init__(self):
        # Store shared keys between node pairs
        self.keys = {}

    def get_shared_key(self, peer_a, peer_b):
        """Ensure both peers share the same symmetric AES key."""
        key_id = tuple(sorted([peer_a, peer_b]))

        if key_id not in self.keys:
            print(f"No shared key between {peer_a} and {peer_b}, generating new one.")

            # Generate quantum bits and derive AES key
            raw_key_bits = bb84_generate_key()
            bit_string = ''.join(map(str, raw_key_bits))

            # Derive fixed-length 16-byte AES key
            aes_key = hashlib.sha256(bit_string.encode()).digest()[:16]
            self.keys[key_id] = aes_key

            print(f"Quantum shared key established between {peer_a} and {peer_b}\n")

        return self.keys[key_id]
