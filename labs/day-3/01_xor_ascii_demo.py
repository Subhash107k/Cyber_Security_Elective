"""Day 3 Educational Demo: ASCII XOR encryption, decryption, and keystream reuse.

WARNING: Educational demonstration only — NOT production-ready encryption.
Never use a hardcoded byte or reused keystream to protect real data.
"""


def xor_bytes(data: bytes, keystream: bytes) -> bytes:
    """XOR two equal-length byte sequences byte by byte."""
    if len(data) != len(keystream):
        raise ValueError("Data and keystream must have the exact same length.")
    return bytes(p ^ k for p, k in zip(data, keystream))


def main() -> None:
    print("=== Part 1: One-Character ASCII XOR Example ===")
    plaintext_char = "A"
    plaintext_byte = ord(plaintext_char)  # ASCII 'A' = 65
    keystream_byte = 44  # Sample keystream byte = 44

    # Encrypt: P XOR K
    ciphertext_byte = plaintext_byte ^ keystream_byte

    # Decrypt: C XOR K = (P XOR K) XOR K = P
    recovered_byte = ciphertext_byte ^ keystream_byte
    recovered_char = chr(recovered_byte)

    print(f"Plaintext  : '{plaintext_char}' = {plaintext_byte:3d} = {plaintext_byte:08b}")
    print(f"Keystream  :       {keystream_byte:3d} = {keystream_byte:08b}")
    print(f"Ciphertext : '{chr(ciphertext_byte)}' = {ciphertext_byte:3d} = {ciphertext_byte:08b}")
    print(f"Decrypted  : '{recovered_char}' = {recovered_byte:3d} = {recovered_byte:08b}")
    assert ciphertext_byte == 109
    assert recovered_char == plaintext_char

    print("\n=== Part 2: Why Reusing a Keystream Breaks Confidentiality ===")
    p1 = b"PAY $100"
    p2 = b"PAY $900"
    reused_keystream = bytes([44, 91, 17, 203, 88, 12, 77, 155])

    c1 = xor_bytes(p1, reused_keystream)
    c2 = xor_bytes(p2, reused_keystream)

    # An eavesdropper who sees C1 and C2 can compute C1 XOR C2 = P1 XOR P2
    leaked_xor = xor_bytes(c1, c2)
    direct_plaintext_xor = xor_bytes(p1, p2)

    print("C1 XOR C2 (hex):", leaked_xor.hex())
    print("P1 XOR P2 (hex):", direct_plaintext_xor.hex())
    print("Identical?     :", leaked_xor == direct_plaintext_xor)
    print("Notice: Zero bytes (00) reveal exact positions where P1 and P2 match!")
    assert leaked_xor == direct_plaintext_xor


if __name__ == "__main__":
    main()
