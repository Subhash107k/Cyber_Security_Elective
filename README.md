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
├── assessments/
│   ├── README.md                   # Assignment index and how to add another
│   ├── assignment-1/
│   │   ├── index.html              # Questions (50-mark practice paper, Days 1–4)
│   │   ├── submission.md           # Answer sheet
│   │   ├── starter.py              # Python tasks to complete
│   │   └── check.py                # Self-checker for the Python tasks
│   └── assignment-2/
│       ├── README.md               # Question index
│       ├── question-1/RSA_Factorization/  # Breaking small RSA keys: notebook, program, screenshots
│       ├── question-2/             # RSA with OpenSSL: answer, notebook, shell script, output
│       ├── question-3/             # Random numbers: program and output
│       ├── question-4/             # AES-128/192/256 file encryption: program, notebook, sample file
│       ├── question-6/             # Key length and brute force: answer, programs, notebook, output
│       └── question-7/             # Three important learnings: answer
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

## Running the Local Python Labs (Days 2–4)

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

## Assignments

| Assignment | Covers | Status |
|---|---|---|
| [Assignment 1](assessments/assignment-1/) | Days 1–4 practice paper (50 marks) | Not started |
| [Assignment 2](assessments/assignment-2/) | RSA, OpenSSL, randomness, AES, post-quantum cryptography (PQC), brute force | In progress |

### Assignment 1

A self-made practice paper, not an official class handout. Write answers in `submission.md`, complete `starter.py`,
then check the Python tasks:

```bash
python assessments/assignment-1/check.py
```

### Assignment 2

| Question | Topic | Files | Status |
|---|---|---|---|
| 1 | Factoring small RSA keys | [Answer](assessments/assignment-2/question-1/RSA_Factorization/answer.md) · [Notebook](assessments/assignment-2/question-1/RSA_Factorization/rsa_factorization.ipynb) · [Program](assessments/assignment-2/question-1/RSA_Factorization/rsa_interactive.py) | Answered |
| 2 | RSA with OpenSSL | [Answer](assessments/assignment-2/question-2/answer.md) · [Notebook](assessments/assignment-2/question-2/openssl_rsa.ipynb) · [Script](assessments/assignment-2/question-2/openssl_demo.sh) | Answered; screenshots to add |
| 3 | Random numbers | [Program](assessments/assignment-2/question-3/random_numbers.py) · [Output](assessments/assignment-2/question-3/output.txt) | Program done; written answer to add |
| 4 | AES-128, AES-192 and AES-256 | [Program](assessments/assignment-2/question-4/aes_file.py) · [Notebook](assessments/assignment-2/question-4/aes_analysis.ipynb) | Program done; written answer to add |
| 5 | Interest in PQC | – | To add |
| 6 | Key length, key space and brute force | [Answer](assessments/assignment-2/question-6/answer.md) · [Notebook](assessments/assignment-2/question-6/brute_force.ipynb) · [Encrypt](assessments/assignment-2/question-6/encrypt_me.py) · [Decrypt](assessments/assignment-2/question-6/decrypt_me.py) | Answered; screenshots to add |
| 7 | Three important learnings | [Answer](assessments/assignment-2/question-7/answer.md) | Answered |
| 8 | Session feedback | – | To add |

**Main results** (times are from one laptop and change on every run):

- **RSA:** using only `N` and `e`, an 80-bit key was broken in about 1.1 seconds. Real keys need at least 2048 bits.
- **OpenSSL:** encrypting with Alice's private key shows who sent the message, but does not keep it secret.
- **AES-GCM:** a wrong key or a single changed bit is detected and rejected.
- **Brute force:** a 16-bit key took 0.07 seconds and a 32-bit key took 17.7 minutes. Trying every 64-bit key would take
  about 190,000 years at the same speed.

Run the programs from the repository root with Python 3.10 or newer:

```bash
# Question 1: break a small RSA key (asks for a key size and message)
python assessments/assignment-2/question-1/RSA_Factorization/rsa_interactive.py

# Question 2: OpenSSL demo (Linux, or Git Bash on Windows)
bash assessments/assignment-2/question-2/openssl_demo.sh

# Question 3: random numbers (asks how many and the range)
python assessments/assignment-2/question-3/random_numbers.py

# Question 4: encrypt a file with each AES key size (needs requirements.txt installed)
python assessments/assignment-2/question-4/aes_file.py assessments/assignment-2/question-4/sample.txt

# Question 6: encrypt "12345", then find the key by brute force
python assessments/assignment-2/question-6/encrypt_me.py 16
python assessments/assignment-2/question-6/decrypt_me.py 16 68968dcf90   # or your own output from encrypt_me.py
```

To run the notebooks, install the kernel with `python -m pip install ipykernel`, then open them in VS Code or Jupyter.
The keys and encrypted files made by Questions 2 and 4 stay on your computer, because `.gitignore` excludes them.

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
- **Educational demonstrations only:** Classical ciphers, raw XOR scripts, toy RSA factorization, and the brute-force toy cipher are clearly labeled as learning tools—never production security.
- **Facts vs. analysis:** Real-world incident case studies explicitly separate publicly confirmed disclosures from student analysis.
- **Standard libraries only:** Production examples use audited tools (`cryptography`, OpenSSL, AES-GCM, RSA-OAEP, RSA-PSS) rather than custom cryptography.
