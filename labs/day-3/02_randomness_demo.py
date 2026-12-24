"""Day 3 Educational Demo: Ordinary PRNG (random) vs. CSPRNG (secrets) and Entropy.

Demonstrates why Python's `random` module is predictable and why stretching a
weak seed into a long output does not create real cryptographic entropy.
"""

import hashlib
import random
import secrets


def main() -> None:
    print("=== 1. Ordinary PRNG (`random`) Is Deterministic & Predictable ===")
    # Two separate runs with the same seed produce the exact same sequence
    rng_a = random.Random(1234)
    rng_b = random.Random(1234)
    seq_a = [rng_a.randint(0, 255) for _ in range(6)]
    seq_b = [rng_b.randint(0, 255) for _ in range(6)]
    print("Generator A (seed 1234):", seq_a)
    print("Generator B (seed 1234):", seq_b)
    print("Identical outputs?     :", seq_a == seq_b)
    print("Lesson: Fine for games/simulations, NEVER for keys or tokens.\n")

    print("=== 2. CSPRNG (`secrets`) Uses OS Entropy ===")
    # Fresh 256-bit (32-byte) key and 96-bit (12-byte) nonce
    key_1 = secrets.token_hex(32)
    key_2 = secrets.token_hex(32)
    nonce = secrets.token_hex(12)
    print("Random 256-bit key #1  :", key_1)
    print("Random 256-bit key #2  :", key_2)
    print("Random 96-bit nonce    :", nonce)
    assert key_1 != key_2

    print("\n=== 3. Why Long Output Cannot Fix a Weak Seed ===")
    # Educational simulation: stretching a weak 4-digit PIN into 64 hex chars
    secret_pin = "0427"  # Only 10,000 possible 4-digit PINs (~13.3 bits entropy)
    long_output = hashlib.sha512(secret_pin.encode()).hexdigest()
    print(f"Target 512-bit output (looks long & random): {long_output[:32]}...")

    # Because the seed space has only 10,000 values, recovery is instant locally
    recovered_pin = None
    for guess in range(10000):
        candidate = f"{guess:04d}"
        if hashlib.sha512(candidate.encode()).hexdigest() == long_output:
            recovered_pin = candidate
            break

    print(f"Recovered weak seed in <=10,000 tries: '{recovered_pin}'")
    assert recovered_pin == secret_pin
    print("Lesson: Always start with high entropy (e.g., 128–256 bits from `secrets`).")


if __name__ == "__main__":
    main()
