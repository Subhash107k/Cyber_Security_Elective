"""Day 4 Lab: Correct Hybrid Encryption (AES-256-GCM + RSA-2048-OAEP) & RSA-PSS Signatures.

Demonstrates two distinct public-key rules:
1. Confidentiality: encrypt a large payload with a fresh AES-GCM key, and wrap
   that small AES key using the RECIPIENT'S PUBLIC KEY (recipient decrypts with
   their PRIVATE KEY).
2. Authenticity & Integrity: sign with the SENDER'S PRIVATE KEY, and verify
   with the SENDER'S PUBLIC KEY.
"""

import os
import sys

try:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import padding as asym_padding
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
except ModuleNotFoundError:
    print("Missing dependency: `cryptography`. Activate .venv and run: pip install -r requirements.txt")
    sys.exit(1)


def main() -> None:
    # Generate ephemeral 2048-bit RSA key pairs for Alice (sender) and Bob (recipient)
    alice_private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    alice_public = alice_private.public_key()

    bob_private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    bob_public = bob_private.public_key()

    # Large synthetic document (far larger than RSA's direct ~190-byte limit)
    document = (b"Confidential course report line.\n" * 50)
    print(f"Synthetic document size: {len(document)} bytes")

    # =========================================================================
    # PART 1: HYBRID ENCRYPTION (Alice -> Bob for Confidentiality)
    # =========================================================================
    # Step A: Alice generates a fresh 256-bit AES session key + 12-byte nonce
    session_key = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)
    encrypted_document = AESGCM(session_key).encrypt(nonce, document, associated_data=None)

    # Step B: Alice wraps ONLY the 32-byte AES key with BOB'S PUBLIC KEY (OAEP-SHA256)
    wrapped_session_key = bob_public.encrypt(
        session_key,
        asym_padding.OAEP(
            mgf=asym_padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )

    # Step C: Bob unwraps the AES key with BOB'S PRIVATE KEY, then decrypts document
    bob_session_key = bob_private.decrypt(
        wrapped_session_key,
        asym_padding.OAEP(
            mgf=asym_padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )
    recovered_document = AESGCM(bob_session_key).decrypt(nonce, encrypted_document, associated_data=None)
    assert recovered_document == document
    print("Hybrid encryption succeeded: Bob decrypted the full document cleanly!")

    # =========================================================================
    # PART 2: DIGITAL SIGNATURE (Alice signs -> Bob verifies Authenticity)
    # =========================================================================
    # Alice signs using ALICE'S PRIVATE KEY (RSA-PSS + SHA-256)
    signature = alice_private.sign(
        document,
        asym_padding.PSS(
            mgf=asym_padding.MGF1(hashes.SHA256()),
            salt_length=asym_padding.PSS.MAX_LENGTH,
        ),
        hashes.SHA256(),
    )

    # Bob verifies using ALICE'S PUBLIC KEY
    alice_public.verify(
        signature,
        document,
        asym_padding.PSS(
            mgf=asym_padding.MGF1(hashes.SHA256()),
            salt_length=asym_padding.PSS.MAX_LENGTH,
        ),
        hashes.SHA256(),
    )
    print("Digital signature verified: Confirmed authored by Alice and untampered!")

    # Tamper check: altering 1 byte invalidates Alice's signature
    try:
        alice_public.verify(
            signature,
            document + b"!",
            asym_padding.PSS(
                mgf=asym_padding.MGF1(hashes.SHA256()),
                salt_length=asym_padding.PSS.MAX_LENGTH,
            ),
            hashes.SHA256(),
        )
        raise AssertionError("Tampered document should fail signature verification!")
    except InvalidSignature:
        print("Signature tamper test passed: Modified document was rejected!")


if __name__ == "__main__":
    main()
