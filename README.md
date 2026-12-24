# Cybersecurity & Cryptography Learning Portfolio

> **Live Website:** [https://subhash107k.github.io/Cyber_Security_Elective/](https://subhash107k.github.io/Cyber_Security_Elective/)
>
> Quick Links: [Day 1](https://subhash107k.github.io/Cyber_Security_Elective/days/day-1.html) · [Day 2](https://subhash107k.github.io/Cyber_Security_Elective/days/day-2.html) · [Day 3](https://subhash107k.github.io/Cyber_Security_Elective/days/day-3.html) · [Day 4](https://subhash107k.github.io/Cyber_Security_Elective/days/day-4.html) · [PDF & Word Notebooks](https://subhash107k.github.io/Cyber_Security_Elective/#notebooks) · [References](https://subhash107k.github.io/Cyber_Security_Elective/references.html)

A calm, beginner-friendly student learning website and Python lab repository that organizes four classes of cybersecurity and cryptography study notes. Built with plain semantic HTML, responsive CSS, vanilla JavaScript, inline SVG diagrams, and runnable local Python scripts—with zero build tools required for **GitHub Pages**.

---

## Project Overview

Each class day follows a consistent **nine-part learning layout**:
1. Day title and short overview
2. **What I studied** checklist
3. Plain-English explanations with worked examples
4. Code-built diagrams and comparison tables
5. Practical exercises, interactive toys, or local Python labs
6. **What I learned today** recap
7. Self-test review questions
8. Expandable answer section (**hidden by default**)
9. **Next class** preview

### Covered Classes
- **Day 1 (`days/day-1.html`) — Cybersecurity Introduction:** Core vocabulary, InfoSec vs. cybersecurity, threat/vulnerability/risk, six attacker types, CIA Triad & AAA, People/Process/Technology, Defense in Depth, five information labels, protocols vs. standards and regulations, industry priorities, security roles, and MGM Resorts & Change Healthcare case studies (with confirmed public facts clearly separated from analysis).
- **Day 2 (`days/day-2.html`) — Cryptography Foundations & Classical Ciphers:** Plaintext/ciphertext, why encryption alone does not guarantee integrity, cryptology vs. cryptography vs. cryptanalysis, symmetric vs. asymmetric keys, Alice/Bob/Oscar, modular arithmetic (`35 mod 26 = 9`), GCD/coprime/inverses, Caesar (`CAT → FDW`), substitution (`ABBA → KDDK`), affine cipher, frequency analysis, Kerckhoffs’s principle, and an interactive Caesar checker.
- **Day 3 (`days/day-3.html`) — Stream Ciphers, Randomness & Python Lab:** Stream ciphers, keystreams, XOR reversibility, ASCII XOR (`'A' = 65 ^ 44 = 109 → 65`), separating key/nonce/counter/keystream, nonce uniqueness rules, synchronous vs. self-synchronizing ciphers, TRNG/PRNG/CSPRNG, entropy, one-time pad limits, Python `cryptography` (`Fernet` and `AESGCM`), and 4 runnable scripts.
- **Day 4 (`days/day-4.html`) — Block Ciphers, AES, RSA & OpenSSL:** Block ciphers, obsolete DES (64-bit block, 56-bit effective key, 16 rounds), AES (128/192/256-bit keys, 128-bit block, SubBytes/ShiftRows/MixColumns/AddRoundKey), modes and padding, RSA keys & toy factorization (educational only), public-key encryption vs. signatures, hybrid encryption, OpenSSL beginner commands, Kali/Windows setup, and Jupyter notebook kernel setup.

### Day-by-Day Printable & Editable Notebooks
- **Printable PDFs (`notebooks/pdf/`):** One A4 notebook per class day (with vector SVG diagrams, Linux/Kali + Windows commands, separate Review Answer Key, and a full-page lined notes sheet) plus a compiled `Complete-Days-1-to-4-Study-Notebook.pdf` with cover page, table of contents, and references appendix.
- **Editable Word Documents (`notebooks/docx/`):** One `.docx` document per class day for adding personal lecture notes, dates, and reflections in Word, Google Docs, or LibreOffice.

---

## Repository Structure

```text
Cyber_Security_Elective/
├── index.html                      # Home page: purpose, progress, live topic search, 4 day cards
├── references.html                 # Authoritative standards, public disclosures, and textbook links
├── privacy.html                    # Privacy policy, ethical use policy, accuracy & MIT license
├── days/
│   ├── day-1.html                  # Day 1 — Cybersecurity Introduction
│   ├── day-2.html                  # Day 2 — Cryptography Foundations & Classical Ciphers
│   ├── day-3.html                  # Day 3 — Stream Ciphers, Randomness & Python Lab
│   ├── day-4.html                  # Day 4 — Block Ciphers, AES, RSA & OpenSSL
│   └── day-template.html           # Starter template for Day 5+
├── notebooks/
│   ├── README.md                   # Index of printable PDF and editable Word notebooks
│   ├── pdf/
│   │   ├── Complete-Days-1-to-4-Study-Notebook.pdf
│   │   ├── Day-1-Cybersecurity-Introduction.pdf
│   │   ├── Day-2-Cryptography-Foundations-and-Classical-Ciphers.pdf
│   │   ├── Day-3-Stream-Ciphers-Randomness-and-Python-Lab.pdf
│   │   └── Day-4-Block-Ciphers-AES-RSA-and-OpenSSL.pdf
│   └── docx/
│       ├── Day-1-Cybersecurity-Introduction.docx
│       ├── Day-2-Cryptography-Foundations-and-Classical-Ciphers.docx
│       ├── Day-3-Stream-Ciphers-Randomness-and-Python-Lab.docx
│       └── Day-4-Block-Ciphers-AES-RSA-and-OpenSSL.docx
├── labs/
│   ├── README.md                   # Lab setup guide & safety scope
│   ├── verify_all_examples.py      # All-in-one 26-check MATCH/MISMATCH verifier (Days 2–4)
│   ├── day-2/
│   │   └── 01_classical_ciphers_check.py
│   ├── day-3/
│   │   ├── 01_xor_ascii_demo.py
│   │   ├── 02_randomness_demo.py
│   │   ├── 03_fernet_high_level.py
│   │   └── 04_aes_gcm_demo.py
│   └── day-4/
│       ├── 01_aes_cbc_gcm_demo.py
│       ├── 02_rsa_toy_factor.py
│       └── 03_hybrid_encryption.py
├── assets/
│   ├── css/styles.css              # Navy & blue responsive, accessible design system
│   ├── js/site-data.js             # Central metadata powering cards, progress, and search
│   ├── js/main.js                  # Search/filtering, copy buttons, OS tabs, interactive demos
│   └── img/favicon.svg             # Shield SVG favicon
├── requirements.txt                # Python `cryptography` package for local labs
├── .gitignore                      # Ignores .venv/, *.pem, *.key, sandbox_keys/, etc.
├── .nojekyll                       # Serves static files cleanly on GitHub Pages
├── LICENSE                         # MIT License
└── README.md
```

---

## Local Preview Steps

You do not need Node.js or any build step. Python’s built-in static web server previews the site cleanly from the repository root.

### Windows (PowerShell)
```powershell
python -m http.server 8000
```

### Linux / Kali / macOS
```bash
python3 -m http.server 8000
```

Then open **http://localhost:8000** in your browser. Press `Ctrl + C` in the terminal to stop the server.

---

## Running the Local Python Labs (Days 3 & 4)

All scripts run locally on synthetic sample data only.

### Linux / Kali
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run the all-in-one verifier (26 MATCH/MISMATCH checks across Days 2–4):
python labs/verify_all_examples.py

# Or run each script individually:
python labs/day-2/01_classical_ciphers_check.py
python labs/day-3/01_xor_ascii_demo.py
python labs/day-3/02_randomness_demo.py
python labs/day-3/03_fernet_high_level.py
python labs/day-3/04_aes_gcm_demo.py
python labs/day-4/01_aes_cbc_gcm_demo.py
python labs/day-4/02_rsa_toy_factor.py
python labs/day-4/03_hybrid_encryption.py
```

### Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Run the all-in-one verifier (26 MATCH/MISMATCH checks across Days 2–4):
python labs/verify_all_examples.py

# Or run each script individually:
python labs/day-2/01_classical_ciphers_check.py
python labs/day-3/01_xor_ascii_demo.py
python labs/day-3/02_randomness_demo.py
python labs/day-3/03_fernet_high_level.py
python labs/day-3/04_aes_gcm_demo.py
python labs/day-4/01_aes_cbc_gcm_demo.py
python labs/day-4/02_rsa_toy_factor.py
python labs/day-4/03_hybrid_encryption.py
```

---

## Publishing with GitHub Pages

1. Commit and push all files to the `main` branch on GitHub:
   ```bash
   git add .
   git commit -m "Add four-day cybersecurity and cryptography learning portfolio"
   git push origin main
   ```
2. On GitHub, open your repository and go to **Settings → Pages**.
3. Under **Build and deployment**:
   - Set **Source** to **Deploy from a branch**.
   - Set **Branch** to **`main`** and folder to **`/ (root)`**, then click **Save**.
4. Wait ~1–2 minutes for GitHub Pages to deploy. Your site is live at:
   [https://subhash107k.github.io/Cyber_Security_Elective/](https://subhash107k.github.io/Cyber_Security_Elective/)

Because every link in this project uses clean relative paths (and `.nojekyll` is included), the site works identically locally and under a GitHub Pages repository subpath.

---

## How to Add Notes From a Future Class (e.g., Day 5)

1. **Create the HTML page:** Copy `days/day-template.html` to `days/day-5.html` and fill in the 9 clearly marked sections.
2. **Register Day 5 in `assets/js/site-data.js`:**
   - Update `totalPlannedDays: 5` (or your full course total).
   - Append a new object for Day 5 inside `SITE_DATA.days` (number, path, title, summary, tags, and topic section anchors).
   - The Home page cards, progress bar, and live topic search will automatically include Day 5!
3. **Update navigation links:** Add `<a href="days/day-5.html">Day 5</a>` (or `day-5.html` inside `days/`) to the header `<nav>` and update the "Next class" button at the bottom of `days/day-4.html`.
4. **Add any new Python scripts** under `labs/day-5/` and add new references in `references.html`.

---

## Safety & Accuracy Principles

- **No secrets or personal information:** Never commit private keys (`*.pem`, `*.key`), passwords, tokens, or personal details. `.gitignore` blocks common key and `.env` files automatically.
- **Educational demonstrations only:** Classical ciphers, raw XOR scripts, and toy RSA factorization are clearly labeled as learning tools—never production security.
- **Facts vs. analysis:** Real-world incident case studies explicitly separate publicly confirmed disclosures from student analysis.
- **Standard libraries only:** Production examples use audited tools (`cryptography`, OpenSSL, AES-GCM, RSA-OAEP, RSA-PSS) rather than custom cryptography.
