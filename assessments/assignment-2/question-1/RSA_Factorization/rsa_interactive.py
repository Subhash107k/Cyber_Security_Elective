"""Break a small RSA key, using a key size and message that you choose.

Run it with:  python rsa_interactive.py

This is only for learning. Do not use it to protect real data.
"""

import math
import secrets
import statistics
import time

MIN_BITS = 24
MAX_BITS = 96       # bigger keys would take too long to break


# ----- Making the key -----

def is_prime(n, rounds=40):
    """Miller-Rabin primality test."""
    if n < 2:
        return False
    for small in (2, 3, 5, 7, 11, 13):
        if n % small == 0:
            return n == small

    # Write n - 1 as odd * 2**twos
    odd, twos = n - 1, 0
    while odd % 2 == 0:
        odd //= 2
        twos += 1

    for _ in range(rounds):
        x = pow(secrets.randbelow(n - 3) + 2, odd, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(twos - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False     # this base proves that n is not prime
    return True


def random_prime(bits):
    """Return a random prime with exactly `bits` bits."""
    while True:
        # Set the top two bits (so N has full length) and the last bit (so the number is odd)
        number = secrets.randbits(bits) | (0b11 << (bits - 2)) | 1
        if is_prime(number):
            return number


def generate_key(bits):
    """Return an RSA key whose N has exactly `bits` bits."""
    if bits < 24:
        raise ValueError("use a key size of at least 24 bits")
    e = 65537
    while True:
        p = random_prime((bits + 1) // 2)
        q = random_prime(bits // 2)
        phi = (p - 1) * (q - 1)
        if p != q and math.gcd(e, phi) == 1:
            return {"p": p, "q": q, "N": p * q, "phi": phi, "e": e, "d": pow(e, -1, phi)}


# ----- Encrypting and decrypting -----

def encrypt(message, N, e):
    data = message.encode()
    size = (N.bit_length() - 1) // 8 - 1        # message bytes in each block
    blocks = [b"\x01" + data[i:i + size] for i in range(0, len(data), size)]
    return [pow(int.from_bytes(block, "big"), e, N) for block in blocks]


def decrypt(ciphertext, N, d):
    data = b""
    for c in ciphertext:
        m = pow(c, d, N)
        block = m.to_bytes((m.bit_length() + 7) // 8, "big")
        data += block[1:]                       # remove the 0x01 marker
    return data.decode()


# ----- The attack -----

def pollard_rho(N):
    """Return one prime factor of an RSA modulus N."""
    while True:
        c = secrets.randbelow(N - 3) + 1
        slow = fast = secrets.randbelow(N)
        g = 1
        while g == 1:
            slow = (slow * slow + c) % N
            fast = (fast * fast + c) % N
            fast = (fast * fast + c) % N
            g = math.gcd(slow - fast, N)
        if g != N:           # g == N means this try failed, so use a new sequence
            return g


# ----- Questions for the user -----

def ask_key_size():
    while True:
        answer = input(f"Key size in bits ({MIN_BITS} to {MAX_BITS}) [64]: ").strip()
        if answer == "":
            return 64
        if answer.isdecimal() and MIN_BITS <= int(answer) <= MAX_BITS:
            return int(answer)
        print(f"  Please type a whole number from {MIN_BITS} to {MAX_BITS}.")


def ask_message():
    answer = input("Message to encrypt [Meet me at 5 PM]: ")
    return answer if answer.strip() else "Meet me at 5 PM"


def ask_yes_no(question):
    while True:
        answer = input(f"{question} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please type y or n.")


# ----- Main program -----

def run_attack(bits, message):
    print("\n1. Alice makes her key")
    alice = generate_key(bits)
    print("   Public :  N   =", alice["N"])
    print("             e   =", alice["e"])
    print("   Private:  p   =", alice["p"])
    print("             q   =", alice["q"])
    print("             phi =", alice["phi"])
    print("             d   =", alice["d"])

    print("\n2. The message is encrypted")
    ciphertext = encrypt(message, alice["N"], alice["e"])
    print("   Message   :", message)
    print("   Ciphertext:", ciphertext)

    print("\n3. The attacker gets only N and e")
    N, e = alice["N"], alice["e"]
    print("   N =", N)
    print("   e =", e)

    print("\n4. The attacker looks for p and q (big keys can take a minute or more)...")
    start = time.perf_counter()
    p = pollard_rho(N)
    q = N // p
    seconds = time.perf_counter() - start
    print("   Found p =", p)
    print("   Found q =", q)
    print(f"   Time    = {seconds:.4f} seconds")

    print("\n5. The attacker calculates d")
    d = pow(e, -1, (p - 1) * (q - 1))
    print("   Found d =", d)

    print("\n6. The attacker reads the message")
    stolen = decrypt(ciphertext, N, d)
    print("   Message:", stolen)
    print("   ATTACK SUCCESSFUL" if stolen == message and d == alice["d"] else "   ATTACK FAILED")


def compare_sizes():
    print("\nKey bits | Middle time of 5 attacks")
    print("-" * 36)
    for bits in (32, 40, 48, 56, 64, 72):
        times = []
        for _ in range(5):
            N = generate_key(bits)["N"]
            start = time.perf_counter()
            pollard_rho(N)
            times.append(time.perf_counter() - start)
        print(f"{bits:>8} | {statistics.median(times):.5f} seconds")


def main():
    print("BREAKING A SMALL RSA KEY")
    print("Press Enter to use the value in [brackets].\n")
    while True:
        run_attack(ask_key_size(), ask_message())
        if not ask_yes_no("\nTry another key?"):
            break
        print()
    if ask_yes_no("Compare the time for different key sizes?"):
        compare_sizes()
    print("\nDone.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nStopped.")
