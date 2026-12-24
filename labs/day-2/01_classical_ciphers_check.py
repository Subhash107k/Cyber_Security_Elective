"""Day 2 Educational Demo: Execute Classical Cipher & Modular Math Examples and Check Matches.

WARNING: Educational demonstration only — NOT production-ready encryption.
Executes every Day 2 worked example and checks Actual vs. Expected output (MATCH / MISMATCH).
"""

import collections
import math


def check_match(label: str, actual, expected) -> bool:
    """Compare actual result with expected result and print MATCH or MISMATCH."""
    matched = actual == expected
    status = "MATCH" if matched else "MISMATCH"
    print(f"[{status:8s}] {label}")
    print(f"           Expected: {expected}")
    print(f"           Actual  : {actual}")
    return matched


def caesar_shift(text: str, shift: int) -> str:
    """Shift uppercase A-Z characters by `shift` modulo 26."""
    out = []
    for ch in text.upper():
        if "A" <= ch <= "Z":
            out.append(chr((ord(ch) - 65 + shift) % 26 + 65))
        else:
            out.append(ch)
    return "".join(out)


def substitution_encrypt(text: str, cipher_alphabet: str) -> str:
    """Encrypt uppercase A-Z text using a 26-letter substitution alphabet."""
    plain_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if len(cipher_alphabet) != 26 or len(set(cipher_alphabet)) != 26:
        raise ValueError("Substitution key must contain each letter A-Z exactly once.")
    mapping = dict(zip(plain_alphabet, cipher_alphabet))
    return "".join(mapping.get(ch, ch) for ch in text.upper())


def affine_encrypt(text: str, a: int, b: int) -> str:
    """Encrypt uppercase A-Z text with E(x) = (a*x + b) mod 26 (requires gcd(a, 26) == 1)."""
    if math.gcd(a, 26) != 1:
        raise ValueError(f"Invalid affine key a={a}: gcd({a}, 26) must be 1.")
    return "".join(chr((a * (ord(ch) - 65) + b) % 26 + 65) if "A" <= ch <= "Z" else ch for ch in text.upper())


def affine_decrypt(ciphertext: str, a: int, b: int) -> str:
    """Decrypt uppercase A-Z text with D(y) = a^(-1) * (y - b) mod 26."""
    a_inv = pow(a, -1, 26)
    return "".join(
        chr((a_inv * ((ord(ch) - 65) - b)) % 26 + 65) if "A" <= ch <= "Z" else ch
        for ch in ciphertext.upper()
    )


def main() -> None:
    print("=== Day 2 Worked Examples: Execute & Check Match ===\n")
    results = []

    # 1. Modular arithmetic example
    results.append(check_match("Modular arithmetic: 35 mod 26", 35 % 26, 9))
    results.append(check_match("Pen-and-paper check: 45 mod 26", 45 % 26, 19))

    # 2. GCD, coprime check, and modular inverse
    results.append(check_match("GCD check: gcd(5, 26) == 1 (coprime)", math.gcd(5, 26), 1))
    results.append(check_match("Modular inverse: 5^(-1) mod 26", pow(5, -1, 26), 21))

    # 3. Caesar shift example: CAT -> FDW -> CAT (key = 3)
    caesar_ct = caesar_shift("CAT", 3)
    caesar_pt = caesar_shift(caesar_ct, -3)
    results.append(check_match("Caesar encrypt: CAT (k=3)", caesar_ct, "FDW"))
    results.append(check_match("Caesar decrypt: FDW (k=3)", caesar_pt, "CAT"))

    # 4. Substitution cipher example: ABBA -> KDDK
    supplied_key = "KDMQWAPZRTBLNXOEVYSUFGHIJC"
    sub_ct = substitution_encrypt("ABBA", supplied_key)
    results.append(check_match("Substitution encrypt: ABBA", sub_ct, "KDDK"))
    results.append(check_match("Practice check: CAB with supplied table", substitution_encrypt("CAB", supplied_key), "MKD"))

    # 5. Affine cipher example: CAT -> SIZ -> CAT with (a=5, b=8)
    aff_ct = affine_encrypt("CAT", a=5, b=8)
    aff_pt = affine_decrypt(aff_ct, a=5, b=8)
    results.append(check_match("Affine encrypt: CAT (a=5, b=8)", aff_ct, "SIZ"))
    results.append(check_match("Affine decrypt: SIZ (a=5, b=8)", aff_pt, "CAT"))

    # 6. Frequency analysis worked example
    intercepted = "RJJY RJ FY YMJ YWJJ SJFW YMJ HWJJP"
    counts = collections.Counter(ch for ch in intercepted if "A" <= ch <= "Z")
    most_common_letter, most_common_count = counts.most_common(1)[0]
    inferred_shift = (ord(most_common_letter) - ord("E")) % 26
    recovered_sentence = caesar_shift(intercepted, -inferred_shift)
    results.append(
        check_match(
            "Frequency peak in ciphertext (most common letter, count)",
            (most_common_letter, most_common_count),
            ("J", 10),
        )
    )
    results.append(check_match("Inferred Caesar shift from J -> E", inferred_shift, 5))
    results.append(
        check_match(
            "Frequency-analysis decryption",
            recovered_sentence,
            "MEET ME AT THE TREE NEAR THE CREEK",
        )
    )

    passed = sum(results)
    total = len(results)
    print(f"\nSummary: {passed}/{total} Day 2 checks matched.")
    if passed != total:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
