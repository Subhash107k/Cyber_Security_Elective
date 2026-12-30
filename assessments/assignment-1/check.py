"""Self-checker for Assignment 1, Part C. Exits 0 only when all five tasks pass."""

import sys

import starter

try:
    from cryptography.exceptions import InvalidTag
except ModuleNotFoundError:
    InvalidTag = None


def expect(actual, expected, what: str) -> None:
    if actual != expected:
        raise AssertionError(f"{what}: expected {expected!r}, got {actual!r}")


def expect_error(error, func, *args) -> None:
    try:
        func(*args)
    except error:
        return
    raise AssertionError(f"{func.__name__} should raise {error.__name__} for this input")


def check_c1() -> None:
    expect(starter.caesar_encrypt("XYZ", 3), "ABC", "wrap-around")
    expect(starter.caesar_encrypt("Meet me, Bob!", 5), "RJJY RJ, GTG!", "case and punctuation")
    expect(starter.caesar_encrypt("ABC", -3), "XYZ", "negative shift")


def check_c2() -> None:
    expect(starter.affine_decrypt("SIZ", 5, 8), "CAT", "Day 2 example")
    expect(starter.affine_decrypt("S IZ!", 5, 8), "C AT!", "other characters")
    expect_error(ValueError, starter.affine_decrypt, "ABC", 13, 4)


def check_c3() -> None:
    expect(starter.xor_bytes(b"A", bytes([44])), b"m", "Day 3 example")
    keystream = bytes(range(100, 120))
    encrypted = starter.xor_bytes(b"lab note", keystream)
    expect(starter.xor_bytes(encrypted, keystream), b"lab note", "round trip")
    expect_error(ValueError, starter.xor_bytes, b"too long", b"k")


def check_c4() -> None:
    expect(starter.toy_rsa_private_exponent(3233, 17), 2753, "n=3233, e=17")
    expect(starter.toy_rsa_private_exponent(143, 7), 103, "n=143, e=7")


def check_c5() -> None:
    key, message, label = bytes(range(32)), b"synthetic note", b"assignment-1"
    nonce, ciphertext = starter.encrypt_note(key, message, label)
    expect(len(nonce), 12, "nonce length")
    expect(starter.decrypt_note(key, nonce, ciphertext, label), message, "round trip")
    if starter.encrypt_note(key, message, label)[0] == nonce:
        raise AssertionError("the nonce was reused; generate a new one on every call")
    altered = bytes([ciphertext[0] ^ 1]) + ciphertext[1:]
    expect_error(InvalidTag, starter.decrypt_note, key, nonce, altered, label)
    expect_error(InvalidTag, starter.decrypt_note, key, nonce, ciphertext, b"other")


TASKS = [
    ("C1 Caesar encrypt", check_c1),
    ("C2 Affine decrypt", check_c2),
    ("C3 XOR bytes", check_c3),
    ("C4 Toy RSA exponent", check_c4),
    ("C5 AES-GCM note", check_c5),
]


def main() -> int:
    passed = 0
    for name, check in TASKS:
        if check is check_c5 and InvalidTag is None:
            print(f"[SKIP] {name}: run `pip install -r requirements.txt` first")
            continue
        try:
            check()
        except NotImplementedError:
            print(f"[TODO] {name}")
        except Exception as error:  # Report any bug in the student's code and continue.
            print(f"[FAIL] {name}: {type(error).__name__}: {error}")
        else:
            passed += 1
            print(f"[PASS] {name}")
    print(f"\n{passed}/{len(TASKS)} tasks passed ({passed * 3}/{len(TASKS) * 3} marks)")
    return 0 if passed == len(TASKS) else 1


if __name__ == "__main__":
    sys.exit(main())
