"""All-in-One Example Execution & Match Checker (Days 2, 3, and 4).

Executes every local worked example across the portfolio, prints Expected vs. Actual
values, and reports whether every check is a MATCH or MISMATCH.

Safe local educational use only — operates only on synthetic data in memory.
"""

import importlib.util
import math
import os
import secrets
import sys
from pathlib import Path

try:
    from cryptography.exceptions import InvalidSignature, InvalidTag
    from cryptography.fernet import Fernet, InvalidToken
    from cryptography.hazmat.primitives import hashes, padding
    from cryptography.hazmat.primitives.asymmetric import padding as asym_padding
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM

    HAS_CRYPTOGRAPHY = True
except ModuleNotFoundError:
    HAS_CRYPTOGRAPHY = False


class MatchReport:
    """Tracks passed, failed, and skipped verification checks."""

    def __init__(self) -> None:
        self.passed = 0
        self.failed = 0
        self.skipped = 0

    def check(self, label: str, actual, expected) -> None:
        if actual == expected:
            self.passed += 1
            print(f"  [MATCH   ] {label}  ({actual})")
        else:
            self.failed += 1
            print(f"  [MISMATCH] {label}")
            print(f"             Expected: {expected}")
            print(f"             Actual  : {actual}")

    def skip(self, label: str, reason: str) -> None:
        self.skipped += 1
        print(f"  [SKIPPED ] {label} — {reason}")


def run_day_2_checks(report: MatchReport) -> None:
    print("\n=== Day 2 — Cryptography Foundations & Classical Ciphers ===")
    day2_path = Path(__file__).parent / "day-2" / "01_classical_ciphers_check.py"
    spec = importlib.util.spec_from_file_location("day2_check", day2_path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)

    report.check("35 mod 26 == 9", 35 % 26, 9)
    report.check("5^(-1) mod 26 == 21", pow(5, -1, 26), 21)
    report.check("Caesar encrypt CAT (k=3) -> FDW", mod.caesar_shift("CAT", 3), "FDW")
    report.check("Caesar decrypt FDW (k=3) -> CAT", mod.caesar_shift("FDW", -3), "CAT")
    report.check(
        "Substitution ABBA -> KDDK",
        mod.substitution_encrypt("ABBA", "KDMQWAPZRTBLNXOEVYSUFGHIJC"),
        "KDDK",
    )
    report.check("Affine encrypt CAT (a=5, b=8) -> SIZ", mod.affine_encrypt("CAT", 5, 8), "SIZ")
    report.check("Affine decrypt SIZ (a=5, b=8) -> CAT", mod.affine_decrypt("SIZ", 5, 8), "CAT")
    report.check(
        "Frequency analysis decrypt (k=5)",
        mod.caesar_shift("RJJY RJ FY YMJ YWJJ SJFW YMJ HWJJP", -5),
        "MEET ME AT THE TREE NEAR THE CREEK",
    )


def run_day_3_checks(report: MatchReport) -> None:
    print("\n=== Day 3 — Stream Ciphers, Randomness & Python Lab ===")
    # 1. ASCII XOR worked example
    p_byte = ord("A")
    k_byte = 44
    c_byte = p_byte ^ k_byte
    recovered = c_byte ^ k_byte
    report.check("ASCII 'A' == 65", p_byte, 65)
    report.check("XOR encrypt: 65 ^ 44 == 109 ('m')", (c_byte, chr(c_byte)), (109, "m"))
    report.check("XOR decrypt: 109 ^ 44 == 65 ('A')", (recovered, chr(recovered)), (65, "A"))

    # 2. Keystream reuse cancellation check
    p1, p2 = b"PAY $100", b"PAY $900"
    ks = bytes([44, 91, 17, 203, 88, 12, 77, 155])
    c1 = bytes(a ^ b for a, b in zip(p1, ks))
    c2 = bytes(a ^ b for a, b in zip(p2, ks))
    report.check(
        "Nonce/keystream reuse cancels: C1 ^ C2 == P1 ^ P2",
        bytes(a ^ b for a, b in zip(c1, c2)),
        bytes(a ^ b for a, b in zip(p1, p2)),
    )

    # 3. CSPRNG produces unique 256-bit keys
    report.check("CSPRNG secrets.token_bytes(32) uniqueness", secrets.token_bytes(32) != secrets.token_bytes(32), True)

    # 4. Python cryptography library labs (Fernet & AES-GCM)
    if not HAS_CRYPTOGRAPHY:
        report.skip("Fernet & AES-GCM checks", "install `cryptography` in .venv (pip install -r requirements.txt)")
        return

    f = Fernet(Fernet.generate_key())
    msg = b"Day 3 Fernet verification payload"
    tok = f.encrypt(msg)
    report.check("Fernet encrypt/decrypt round-trip", f.decrypt(tok), msg)

    tampered = tok[:-1] + (b"A" if tok[-1:] != b"A" else b"B")
    rejected_fernet = False
    try:
        f.decrypt(tampered)
    except InvalidToken:
        rejected_fernet = True
    report.check("Fernet rejects tampered token", rejected_fernet, True)

    aesgcm = AESGCM(AESGCM.generate_key(bit_length=256))
    nonce = os.urandom(12)
    aad = b"day3-check"
    ct = aesgcm.encrypt(nonce, msg, aad)
    report.check("AES-256-GCM encrypt/decrypt round-trip", aesgcm.decrypt(nonce, ct, aad), msg)

    rejected_gcm = False
    try:
        aesgcm.decrypt(nonce, ct, b"day3-tampered")
    except InvalidTag:
        rejected_gcm = True
    report.check("AES-256-GCM rejects tampered associated data", rejected_gcm, True)


def run_day_4_checks(report: MatchReport) -> None:
    print("\n=== Day 4 — Block Ciphers, AES, RSA & OpenSSL ===")
    # 1. Toy RSA factorization (Educational Only)
    n, e = 3233, 17
    p = next(cand for cand in range(3, math.isqrt(n) + 1, 2) if n % cand == 0)
    q = n // p
    phi_n = (p - 1) * (q - 1)
    d = pow(e, -1, phi_n)
    report.check("Toy RSA factor n=3233 -> (53, 61)", (p, q), (53, 61))
    report.check("Toy RSA Euler totient phi(3233) == 3120", phi_n, 3120)
    report.check("Toy RSA private exponent d == 2753", d, 2753)
    c_int = pow(65, e, n)
    report.check("Toy RSA round-trip m=65 -> c=2790 -> m=65", (c_int, pow(c_int, d, n)), (2790, 65))

    if not HAS_CRYPTOGRAPHY:
        report.skip("AES-CBC/GCM & Hybrid RSA checks", "install `cryptography` in .venv (pip install -r requirements.txt)")
        return

    # 2. AES-256-CBC with PKCS#7 padding
    sample = b"Hello AES block mode!"
    padder = padding.PKCS7(128).padder()
    padded = padder.update(sample) + padder.finalize()
    report.check("PKCS#7 pads 21-byte text to 32 bytes (2 AES blocks)", len(padded), 32)
    cipher = Cipher(algorithms.AES(os.urandom(32)), modes.CBC(os.urandom(16)))
    encryptor, decryptor = cipher.encryptor(), cipher.decryptor()
    enc = encryptor.update(padded) + encryptor.finalize()
    dec_padded = decryptor.update(enc) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    recovered_cbc = unpadder.update(dec_padded) + unpadder.finalize()
    report.check("AES-256-CBC encrypt/decrypt round-trip", recovered_cbc, sample)

    # 3. Hybrid Encryption (AES-256-GCM + RSA-2048-OAEP) + RSA-PSS Signature
    alice_priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    bob_priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)

    doc = b"Hybrid encryption test payload.\n" * 40
    session_key = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)
    enc_doc = AESGCM(session_key).encrypt(nonce, doc, None)
    oaep = asym_padding.OAEP(
        mgf=asym_padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None,
    )
    wrapped_key = bob_priv.public_key().encrypt(session_key, oaep)
    unwrapped_key = bob_priv.decrypt(wrapped_key, oaep)
    recovered_doc = AESGCM(unwrapped_key).decrypt(nonce, enc_doc, None)
    report.check("Hybrid encryption (Bob public -> Bob private + AES-GCM)", recovered_doc == doc, True)

    pss = asym_padding.PSS(mgf=asym_padding.MGF1(hashes.SHA256()), salt_length=asym_padding.PSS.MAX_LENGTH)
    sig = alice_priv.sign(doc, pss, hashes.SHA256())
    sig_valid = False
    try:
        alice_priv.public_key().verify(sig, doc, pss, hashes.SHA256())
        sig_valid = True
    except InvalidSignature:
        sig_valid = False
    report.check("Digital signature valid (Alice private -> Alice public)", sig_valid, True)

    sig_rejected = False
    try:
        alice_priv.public_key().verify(sig, doc + b"!", pss, hashes.SHA256())
    except InvalidSignature:
        sig_rejected = True
    report.check("Digital signature rejects modified document", sig_rejected, True)


def main() -> None:
    print("============================================================")
    print("  Cybersecurity & Cryptography — Example Match Verifier")
    print("============================================================")
    report = MatchReport()
    run_day_2_checks(report)
    run_day_3_checks(report)
    run_day_4_checks(report)

    print("\n============================================================")
    print(
        f"  RESULT: {report.passed} MATCHED | {report.failed} MISMATCHED | {report.skipped} SKIPPED"
    )
    print("============================================================")
    if report.failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
