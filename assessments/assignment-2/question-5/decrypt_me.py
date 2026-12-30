"""Question 5, program 2: recover "12345" by brute force, without knowing the key.

    python decrypt_me.py 16 <hex output of encrypt_me.py>
    python decrypt_me.py 32 <hex> --limit 0      # no time limit

If the time limit (default 10 s) is reached, it prints the estimated time to try every key.
"""

import argparse
import multiprocessing as mp
import os
import sys
import time
from decimal import Decimal
from hashlib import sha256

from toy_cipher import crypt

CHUNK = 1 << 18  # Keys tested per work item


def search(job: tuple[int, int, int, bytes]) -> tuple[int, int | None]:
    """Try the keys in [start, stop). Return (keys tried, matching key or None)."""
    start, stop, key_bytes, encrypted = job
    # The plaintext is known, so the keystream the right key must produce is known too.
    # Comparing against it is the same test as decrypting, but several times faster.
    size = len(encrypted)
    needed = bytes(c ^ m for c, m in zip(encrypted, b"12345"))
    for number in range(start, stop):
        key = number.to_bytes(key_bytes, "big")
        if sha256(key).digest()[:size] == needed:
            decrypt_data = crypt(encrypted, key)
            if decrypt_data == b"12345":
                return number - start + 1, number
    return stop - start, None


def jobs(total: int, key_bytes: int, encrypted: bytes):
    start = 0
    while start < total:
        yield start, min(start + CHUNK, total), key_bytes, encrypted
        start += CHUNK


def brute_force(bits: int, encrypted: bytes, limit: float, workers: int) -> int:
    total, tried = 2 ** bits, 0
    work = jobs(total, bits // 8, encrypted)
    if total <= CHUNK:  # Too few keys to be worth starting extra processes.
        pool, begin = None, time.perf_counter()
        results = map(search, work)
    else:
        pool = mp.Pool(workers)
        pool.map(abs, range(workers))  # Wait until the workers are up before timing.
        begin = time.perf_counter()
        # Feed work gradually: imap would queue the whole key space at once.
        results = feed(pool, work, workers * 2)
    try:
        for count, key in results:
            tried += count
            elapsed = time.perf_counter() - begin
            if key is not None:
                print("DONE")
                print(f"Key found  : {key:0{bits // 4}x}")
                print(f"Keys tried : {tried:,} of {total:,}")
                print(f"Time taken : {elapsed:.4f} s")
                return 0
            if limit and elapsed > limit:
                seconds = Decimal(total) * Decimal(elapsed / tried)  # 2**1024 overflows a float
                print(f"NOT FOUND within {limit:g} s")
                print(f"Speed      : {tried / elapsed:,.0f} keys/s")
                print(f"Full search: {seconds:.2e} s = {seconds / 31_557_600:.2e} years (estimate)")
                return 1
    finally:
        if pool:
            pool.terminate()
    print("No key produced 12345. Check the key length and the encrypted data.")
    return 1


def feed(pool, work, depth: int):
    """Yield results in order while keeping only `depth` jobs queued."""
    pending = [pool.apply_async(search, (job,)) for _, job in zip(range(depth), work)]
    while pending:
        yield pending.pop(0).get()
        job = next(work, None)
        if job is not None:
            pending.append(pool.apply_async(search, (job,)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Brute-force the key used by encrypt_me.py.")
    parser.add_argument("keylength", type=int, help="key length in bits, a multiple of 8")
    parser.add_argument("encrypted", nargs="?", help="hex output of encrypt_me.py (asked for if omitted)")
    parser.add_argument("--limit", type=float, default=10, help="seconds before stopping; 0 = never")
    parser.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    args = parser.parse_args()
    if args.keylength < 8 or args.keylength % 8:
        parser.error("keylength must be a positive multiple of 8")
    try:
        data = bytes.fromhex(args.encrypted or input("Encrypted data (hex): "))
    except ValueError:
        parser.error("encrypted data must be hex, as printed by encrypt_me.py")
    if len(data) != 5:
        parser.error("encrypted data must be 5 bytes (10 hex digits)")
    sys.exit(brute_force(args.keylength, data, args.limit, args.workers))
