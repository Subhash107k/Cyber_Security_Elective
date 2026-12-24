"""Day 4 Educational Demo: Toy RSA Factorization.

STRICTLY EDUCATIONAL — NOT REAL SECURITY!
Real RSA uses 2048-bit or 3072-bit moduli and OAEP/PSS padding via audited
libraries. This tiny example shows why small RSA keys break in milliseconds.
"""

import math


def factor_toy_modulus(n: int) -> tuple[int, int]:
    """Factor a small semiprime n = p * q by simple trial division."""
    if n % 2 == 0:
        return 2, n // 2
    limit = math.isqrt(n)
    for candidate in range(3, limit + 1, 2):
        if n % candidate == 0:
            return candidate, n // candidate
    raise ValueError(f"{n} appears to be prime or could not be factored.")


def main() -> None:
    print("=== Toy RSA Public Key (Educational Only — NOT Secure) ===")
    # Classic small textbook parameters: p = 61, q = 53 -> n = 3233, e = 17
    public_n = 3233
    public_e = 17
    print(f"Published Public Key: (n = {public_n}, e = {public_e})")

    # Step 1: Attacker factors tiny modulus n into primes p and q
    p, q = factor_toy_modulus(public_n)
    phi_n = (p - 1) * (q - 1)

    # Step 2: Attacker computes modular inverse d = e^(-1) mod phi(n)
    recovered_d = pow(public_e, -1, phi_n)

    print(f"Factored primes     : p = {p}, q = {q} (check: {p * q} == {public_n})")
    print(f"Euler totient phi(n): ({p}-1)*({q}-1) = {phi_n}")
    print(f"Recovered private d : {recovered_d}")
    assert (public_e * recovered_d) % phi_n == 1

    # Step 3: Verify raw textbook RSA encrypt/decrypt on a tiny integer m = 65 ('A')
    message_int = 65
    ciphertext_int = pow(message_int, public_e, public_n)
    decrypted_int = pow(ciphertext_int, recovered_d, public_n)

    print(f"\nToy message m = {message_int} ('{chr(message_int)}')")
    print(f"Ciphertext  c = m^e mod n = {ciphertext_int}")
    print(f"Recovered   m = c^d mod n = {decrypted_int} ('{chr(decrypted_int)}')")
    assert decrypted_int == message_int
    print("\nTakeaway: Production RSA requires 2048+ bit keys and OAEP/PSS padding.")


if __name__ == "__main__":
    main()
