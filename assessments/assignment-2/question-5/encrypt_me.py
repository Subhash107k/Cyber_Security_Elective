"""Question 5, program 1: encrypt "12345" with a random key of the given length in bits.

    python encrypt_me.py 16
"""

import secrets
import sys

from toy_cipher import crypt

if len(sys.argv) != 2 or not sys.argv[1].isdigit() or int(sys.argv[1]) < 8 or int(sys.argv[1]) % 8:
    sys.exit("Usage: python encrypt_me.py KEYLENGTH   (bits, a multiple of 8)")

key = secrets.token_bytes(int(sys.argv[1]) // 8)
print(crypt(b"12345", key).hex())  # Hex, because the raw bytes are often unprintable.
