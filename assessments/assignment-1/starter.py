"""Assignment 1, Part C: complete the five tasks below.

Replace each `raise NotImplementedError` with your own code, then run:

    python assessments/assignment-1/check.py

Tasks C1-C4 are educational only and must never protect real data.
"""


# C1 (3 marks)
def caesar_encrypt(text: str, shift: int) -> str:
    """Shift A-Z letters by `shift`, wrapping after Z.

    Convert the input to uppercase. Leave spaces and punctuation unchanged.
    """
    raise NotImplementedError


# C2 (3 marks)
def affine_decrypt(ciphertext: str, a: int, b: int) -> str:
    """Reverse E(x) = (a*x + b) mod 26 for uppercase A-Z text.

    Leave other characters unchanged. Raise ValueError if `a` has no inverse mod 26.
    """
    raise NotImplementedError


# C3 (3 marks)
def xor_bytes(data: bytes, keystream: bytes) -> bytes:
    """XOR each data byte with the matching keystream byte.

    Raise ValueError if the keystream is shorter than the data: it must never repeat.
    """
    raise NotImplementedError


# C4 (3 marks)
def toy_rsa_private_exponent(n: int, e: int) -> int:
    """Factor a small n = p * q (two different primes) and return d = e^-1 mod phi(n)."""
    raise NotImplementedError


# C5 (3 marks): use AESGCM from the `cryptography` package.
def encrypt_note(key: bytes, plaintext: bytes, associated_data: bytes) -> tuple[bytes, bytes]:
    """Encrypt with AES-GCM and return (nonce, ciphertext).

    Generate a fresh 12-byte nonce on every call.
    """
    raise NotImplementedError


def decrypt_note(key: bytes, nonce: bytes, ciphertext: bytes, associated_data: bytes) -> bytes:
    """Decrypt an encrypt_note() result. Let InvalidTag propagate if anything was altered."""
    raise NotImplementedError
