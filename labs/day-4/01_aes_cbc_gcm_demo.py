"""Day 4 Lab: Comparing AES-CBC (requires PKCS#7 padding) vs. AES-GCM (AEAD).

Demonstrates block cipher block sizes (16 bytes), PKCS#7 padding for CBC,
and why modern applications prefer authenticated modes like AES-GCM.
"""

import os
import sys

try:
    from cryptography.hazmat.primitives import padding
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
except ModuleNotFoundError:
    print("Missing dependency: `cryptography`. Activate .venv and run: pip install -r requirements.txt")
    sys.exit(1)


def main() -> None:
    # Plaintext is 21 bytes (NOT a multiple of AES's 16-byte block size)
    plaintext = b"Hello AES block mode!"
    print(f"Original plaintext ({len(plaintext)} bytes): {plaintext.decode()}")

    # --- Approach A: AES-256-CBC (needs PKCS#7 padding + random 16-byte IV) ---
    # Note: Plain CBC provides confidentiality ONLY; production CBC must also use HMAC!
    cbc_key = os.urandom(32)
    iv = os.urandom(16)

    padder = padding.PKCS7(128).padder()  # 128 bits = 16 bytes
    padded_data = padder.update(plaintext) + padder.finalize()
    print(f"After PKCS#7 padding ({len(padded_data)} bytes): {padded_data.hex()}")

    cipher = Cipher(algorithms.AES(cbc_key), modes.CBC(iv))
    encryptor = cipher.encryptor()
    cbc_ciphertext = encryptor.update(padded_data) + encryptor.finalize()

    decryptor = cipher.decryptor()
    recovered_padded = decryptor.update(cbc_ciphertext) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    recovered_cbc = unpadder.update(recovered_padded) + unpadder.finalize()
    assert recovered_cbc == plaintext
    print("AES-CBC recovered :", recovered_cbc.decode())

    # --- Approach B: AES-256-GCM (modern default: no padding + built-in tag) ---
    gcm_key = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)  # Fresh 12-byte nonce per encryption
    aesgcm = AESGCM(gcm_key)

    gcm_ciphertext = aesgcm.encrypt(nonce, plaintext, associated_data=None)
    recovered_gcm = aesgcm.decrypt(nonce, gcm_ciphertext, associated_data=None)
    assert recovered_gcm == plaintext

    print(
        f"AES-GCM output    : {len(gcm_ciphertext)} bytes "
        f"({len(plaintext)} ciphertext + 16-byte authentication tag, no padding needed)"
    )
    print("AES-GCM recovered :", recovered_gcm.decode())


if __name__ == "__main__":
    main()
