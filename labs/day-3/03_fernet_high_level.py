"""Day 3 Lab: High-Level Authenticated Encryption with Python `cryptography` (Fernet).

Run inside your project virtual environment after `pip install -r requirements.txt`.
"""

import sys

try:
    from cryptography.fernet import Fernet, InvalidToken
except ModuleNotFoundError:
    print("Missing dependency: `cryptography`. Activate .venv and run: pip install -r requirements.txt")
    sys.exit(1)


def main() -> None:
    # 1. Generate a fresh CSPRNG key in memory (never commit real keys to Git)
    key = Fernet.generate_key()
    cipher = Fernet(key)

    # 2. Encrypt a local synthetic message (Fernet handles IV, AES-CBC, and HMAC)
    plaintext = b"Student lab note: Fernet provides confidentiality + integrity."
    token = cipher.encrypt(plaintext)

    # 3. Decrypt and verify integrity automatically
    decrypted = cipher.decrypt(token)

    print("Fernet token (URL-safe Base64):", token.decode())
    print("Decrypted plaintext           :", decrypted.decode())
    assert decrypted == plaintext

    # 4. Demonstrate tamper detection: flipping the final character fails HMAC check
    tampered_token = token[:-1] + (b"A" if token[-1:] != b"A" else b"B")
    try:
        cipher.decrypt(tampered_token)
        raise AssertionError("Tampered token should never succeed!")
    except InvalidToken:
        print("Tamper test passed: Fernet rejected the modified ciphertext!")


if __name__ == "__main__":
    main()
