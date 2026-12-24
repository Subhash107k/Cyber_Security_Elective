# Python Cryptography Labs (Days 3 & 4)

All scripts in this folder are **safe, local, educational demonstrations** operating only on synthetic test strings in memory. They do not target external networks, Wi-Fi, websites, or user accounts, and they never write private keys to this repository.

## Setup Inside a Virtual Environment

### Linux / Kali
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Available Scripts

### All-in-One Verification Runner (Days 2–4)
- `labs/verify_all_examples.py` — Runs all 26 worked examples across Days 2, 3, and 4, compares Expected vs. Actual output, and reports `[MATCH]` or `[MISMATCH]` for each check.

### Day 2 — Classical Ciphers & Modular Math
1. `labs/day-2/01_classical_ciphers_check.py` — Educational-only script that executes and verifies `35 mod 26 = 9`, `45 mod 26 = 19`, `gcd(5, 26) = 1`, `5^-1 mod 26 = 21`, Caesar (`CAT -> FDW`), Substitution (`ABBA -> KDDK`), Affine (`CAT -> SIZ`), and Frequency Analysis (`RJJY... -> MEET ME AT THE TREE NEAR THE CREEK`).

### Day 3 — Stream Ciphers, Randomness, and Python `cryptography`
1. `labs/day-3/01_xor_ascii_demo.py` — Educational-only ASCII XOR demonstration (`'A'` = `65` ^ `44` = `109` -> `65`) plus why keystream reuse cancels out (`C1 ^ C2 = P1 ^ P2`).
2. `labs/day-3/02_randomness_demo.py` — Compares predictable ordinary PRNG (`random`) against OS-backed CSPRNG (`secrets`) and shows why long output cannot rescue a weak seed.
3. `labs/day-3/03_fernet_high_level.py` — High-level authenticated encryption with `cryptography.fernet.Fernet` plus tamper detection.
4. `labs/day-3/04_aes_gcm_demo.py` — Low-level authenticated encryption with `AESGCM`, fresh 12-byte nonces, associated data, and tamper detection.

### Day 4 — Block Ciphers, AES, RSA, and Hybrid Encryption
1. `labs/day-4/01_aes_cbc_gcm_demo.py` — Compares AES-CBC (with PKCS#7 padding and random IV) against modern padding-free authenticated AES-GCM.
2. `labs/day-4/02_rsa_toy_factor.py` — Educational-only toy RSA factorization (`n = 3233 = 53 * 61`, recovering `d = 2753`). **Not real security.**
3. `labs/day-4/03_hybrid_encryption.py` — Production-style pattern: hybrid file/message encryption (AES-256-GCM + RSA-2048-OAEP) and RSA-PSS digital signatures.
