"""Day 3 Lab: Low-Level AEAD Encryption with AES-GCM (`cryptography.hazmat`).

Key security rule: A nonce may be public (sent with the ciphertext),
but NEVER reuse the same nonce with the same AES-GCM key.
"""

import os
import sys

try:
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
except ModuleNotFoundError:
    print("Missing dependency: `cryptography`. Activate .venv and run: pip install -r requirements.txt")
    sys.exit(1)


def main() -> None:
    # 1. Generate a random 256-bit (32-byte) secret key
    key = AESGCM.generate_key(bit_length=256)
    aesgcm = AESGCM(key)

    # 2. Generate a fresh random 96-bit (12-byte) nonce for THIS message only
    nonce_1 = os.urandom(12)
    message_1 = b"Lab record #1: AES-GCM protects both secrecy and integrity."
    associated_data = b"header:day3-lab-v1"  # Authenticated, not encrypted

    ciphertext_1 = aesgcm.encrypt(nonce_1, message_1, associated_data)
    recovered_1 = aesgcm.decrypt(nonce_1, ciphertext_1, associated_data)

    print("Message 1 Nonce (hex)     :", nonce_1.hex())
    print("Message 1 Ciphertext (hex):", ciphertext_1.hex())
    print("Message 1 Decrypted       :", recovered_1.decode())
    assert recovered_1 == message_1

    # 3. For a second message under the SAME key, ALWAYS generate a NEW nonce
    nonce_2 = os.urandom(12)
    assert nonce_2 != nonce_1
    message_2 = b"Lab record #2: Fresh nonce keeps keystream unique."
    ciphertext_2 = aesgcm.encrypt(nonce_2, message_2, associated_data)
    assert aesgcm.decrypt(nonce_2, ciphertext_2, associated_data) == message_2
    print("Message 2 Nonce (hex)     :", nonce_2.hex(), "(distinct from Message 1)")

    # 4. Verify tamper detection on either ciphertext or associated data
    try:
        aesgcm.decrypt(nonce_1, ciphertext_1, b"header:tampered")
        raise AssertionError("Tampered associated data must fail!")
    except InvalidTag:
        print("Integrity check passed: AES-GCM rejected altered associated data!")


if __name__ == "__main__":
    main()
