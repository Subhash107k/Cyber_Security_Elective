"""Toy cipher shared by encrypt_me.py and decrypt_me.py.

AES accepts only 128, 192 and 256-bit keys, but this question also needs 8, 16, 32, 64 and 1024.
So the data is XORed with SHA-256(key), which works for a key of any length.
For learning only: one 32-byte block, no nonce, no integrity check.
"""

from hashlib import sha256


def crypt(data: bytes, key: bytes) -> bytes:
    """Encrypt or decrypt up to 32 bytes. XOR is its own inverse, so both are the same step."""
    size = len(data)
    stream = int.from_bytes(sha256(key).digest()[:size], "big")
    return (int.from_bytes(data, "big") ^ stream).to_bytes(size, "big")
