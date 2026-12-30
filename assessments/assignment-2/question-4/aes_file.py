"""Encrypt a file with AES-128, AES-192 and AES-256 (GCM mode).

Setup:  pip install cryptography
Usage:  python aes_file.py sample.txt

For each key size this creates:
    <file>.aes<bits>.enc   12-byte nonce + ciphertext + 16-byte authentication tag
    <file>.aes<bits>.key   the random key in hex (keep this secret)
"""

import os
import sys
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

NONCE_SIZE = 12


def encrypt(data: bytes, key: bytes) -> bytes:
    nonce = os.urandom(NONCE_SIZE)  # must be new for every encryption
    return nonce + AESGCM(key).encrypt(nonce, data, None)


def decrypt(blob: bytes, key: bytes) -> bytes:
    """Raises InvalidTag if the key is wrong or the data was changed."""
    return AESGCM(key).decrypt(blob[:NONCE_SIZE], blob[NONCE_SIZE:], None)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Usage: python aes_file.py <file>")
    source = Path(sys.argv[1])
    if not source.is_file():
        sys.exit(f"File not found: {source}")

    original = source.read_bytes()
    print(f"Input: {source.name} ({len(original)} bytes)\n")

    for bits in (128, 192, 256):
        key = AESGCM.generate_key(bit_length=bits)
        encrypted_file = Path(f"{source}.aes{bits}.enc")
        key_file = Path(f"{source}.aes{bits}.key")
        encrypted_file.write_bytes(encrypt(original, key))
        key_file.write_text(key.hex())

        # Read both files back to prove that decryption works.
        restored = decrypt(encrypted_file.read_bytes(), bytes.fromhex(key_file.read_text()))
        print(f"AES-{bits}")
        print(f"  Key            : {key.hex()}")
        print(f"  Encrypted file : {encrypted_file.name} ({encrypted_file.stat().st_size} bytes)")
        print(f"  Decrypts to original: {restored == original}\n")


if __name__ == "__main__":
    main()
