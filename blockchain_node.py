from key_manager import KeyManager
from encrypt_utils import encrypt_data, decrypt_data

key_manager = KeyManager()

class BlockchainNode:
    def __init__(self, node_id):
        self.node_id = node_id

    def send_transaction(self, receiver, message):
        print(f"\n[{self.node_id}] Sending transaction to {receiver.node_id}")
        key = key_manager.get_shared_key(self.node_id, receiver.node_id)

        nonce, ciphertext, tag = encrypt_data(key, message)
        receiver.receive_transaction(self, nonce, ciphertext, tag)

    def receive_transaction(self, sender, nonce, ciphertext, tag):
        print(f"\n[{self.node_id}] Receiving transaction from {sender.node_id}")
        key = key_manager.get_shared_key(self.node_id, sender.node_id)

        try:
            decrypted_message = decrypt_data(key, nonce, ciphertext, tag)
            print(f"✅ Decrypted message: {decrypted_message}\n")
        except Exception as e:
            print(f"❌ Failed to decrypt message: {e}\n")
