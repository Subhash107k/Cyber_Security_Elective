/**
 * Central course catalog for the Cybersecurity & Cryptography Learning Portfolio.
 *
 * HOW TO ADD A NEW CLASS (e.g., Day 5):
 * 1. Copy days/day-template.html to days/day-5.html and fill in your notes.
 * 2. Add a new object to SITE_DATA.days below.
 * The home page day list and topic search update automatically.
 */

window.SITE_DATA = {
  days: [
    {
      number: 1,
      id: "day-1",
      path: "days/day-1.html",
      pdfPath: "notebooks/pdf/Day-1-Cybersecurity-Introduction.pdf",
      docxPath: "notebooks/docx/Day-1-Cybersecurity-Introduction.docx",
      title: "Cybersecurity Introduction",
      shortTitle: "Day 1",
      categoryLabel: "Security Foundations",
      summary: "What security protects, who attacks it, and what went wrong at MGM Resorts and Change Healthcare.",
      labLabel: "2 real incidents",
      tags: [
        "CIA Triad",
        "Threat & Risk",
        "Defense in Depth",
        "Attacker Types",
        "Data Labels",
        "Blue & Red Team",
        "MGM & Change Healthcare"
      ],
      topics: [
        { label: "Cyber, Cybersecurity & InfoSec", anchor: "core-definitions" },
        { label: "Attack, Threat, Vulnerability & Risk", anchor: "threat-vulnerability-risk" },
        { label: "Common Attacker Types", anchor: "attacker-types" },
        { label: "CIA Triad & AAA", anchor: "cia-triad" },
        { label: "People, Process & Technology", anchor: "ppt-defense-in-depth" },
        { label: "Defense in Depth", anchor: "ppt-defense-in-depth" },
        { label: "Information Labels (Public to Secret)", anchor: "information-labels" },
        { label: "Protocols vs. Standards & Regulations", anchor: "protocols-standards-industries" },
        { label: "Cybersecurity Roles (Blue/Red/GRC)", anchor: "cybersecurity-roles" },
        { label: "MGM Resorts & Change Healthcare Cases", anchor: "real-world-incidents" }
      ]
    },
    {
      number: 2,
      id: "day-2",
      path: "days/day-2.html",
      pdfPath: "notebooks/pdf/Day-2-Cryptography-Foundations-and-Classical-Ciphers.pdf",
      docxPath: "notebooks/docx/Day-2-Cryptography-Foundations-and-Classical-Ciphers.docx",
      title: "Cryptography Foundations & Classical Ciphers",
      shortTitle: "Day 2",
      categoryLabel: "Classical Crypto",
      summary: "How secret messages work, and why old ciphers like Caesar are so easy to break.",
      labLabel: "Interactive Caesar cipher",
      tags: [
        "Plaintext & Ciphertext",
        "Alice, Bob & Oscar",
        "Symmetric vs. Asymmetric",
        "Caesar & Affine",
        "Modular Arithmetic",
        "Frequency Analysis",
        "Kerckhoffs's Principle"
      ],
      topics: [
        { label: "Cryptography, Cryptology & Cryptanalysis", anchor: "crypto-basics" },
        { label: "Why Encryption Alone ≠ Integrity", anchor: "security-goals" },
        { label: "Symmetric vs. Asymmetric Cryptography", anchor: "symmetric-vs-asymmetric" },
        { label: "Alice, Bob, and Oscar Model", anchor: "alice-bob-oscar" },
        { label: "Caesar Shift (CAT → FDW)", anchor: "classical-ciphers" },
        { label: "Substitution (ABBA → KDDK) & Affine", anchor: "classical-ciphers" },
        { label: "Modular Arithmetic (35 mod 26 = 9)", anchor: "modular-math" },
        { label: "GCD, Coprime Numbers & Modular Inverses", anchor: "modular-math" },
        { label: "Keyspace, Brute Force & Frequency Analysis", anchor: "breaking-classical" },
        { label: "Kerckhoffs’s Principle", anchor: "kerckhoffs-principle" }
      ]
    },
    {
      number: 3,
      id: "day-3",
      path: "days/day-3.html",
      pdfPath: "notebooks/pdf/Day-3-Stream-Ciphers-Randomness-and-Python-Lab.pdf",
      docxPath: "notebooks/docx/Day-3-Stream-Ciphers-Randomness-and-Python-Lab.docx",
      title: "Stream Ciphers, Randomness & Python Lab",
      shortTitle: "Day 3",
      categoryLabel: "Stream & Python Lab",
      summary: "Encrypting data one byte at a time with XOR, and where safe random numbers come from.",
      labLabel: "4 Python scripts",
      tags: [
        "Stream Ciphers",
        "XOR (65 ^ 44 = 109)",
        "Nonce Rules",
        "TRNG / PRNG / CSPRNG",
        "Entropy & OTP",
        "Python cryptography",
        "AES-GCM"
      ],
      topics: [
        { label: "Stream Ciphers & Keystreams", anchor: "stream-ciphers" },
        { label: "ASCII XOR Example (A = 65 ⊕ 44 = 109)", anchor: "xor-example" },
        { label: "Nonce, Secret Key, Counter & Keystream", anchor: "nonce-rules" },
        { label: "Synchronous vs. Self-Synchronizing", anchor: "sync-vs-self-sync" },
        { label: "TRNG, Ordinary PRNG & CSPRNG", anchor: "randomness-entropy" },
        { label: "Entropy & One-Time Pad Limits", anchor: "otp-limits" },
        { label: "Python cryptography (Fernet & AES-GCM)", anchor: "python-cryptography" },
        { label: "Running Day 3 Scripts in .venv", anchor: "practical-exercise" }
      ]
    },
    {
      number: 4,
      id: "day-4",
      path: "days/day-4.html",
      pdfPath: "notebooks/pdf/Day-4-Block-Ciphers-AES-RSA-and-OpenSSL.pdf",
      docxPath: "notebooks/docx/Day-4-Block-Ciphers-AES-RSA-and-OpenSSL.docx",
      title: "Block Ciphers, AES, RSA & OpenSSL",
      shortTitle: "Day 4",
      categoryLabel: "Block, RSA & OpenSSL",
      summary: "How AES and RSA protect real data, with OpenSSL commands to try yourself.",
      labLabel: "3 Python scripts and OpenSSL",
      tags: [
        "DES (Obsolete)",
        "AES Rounds",
        "Modes & Padding",
        "RSA & Toy Factoring",
        "Hybrid Encryption",
        "OpenSSL Commands",
        "Kali & Jupyter Kernel"
      ],
      topics: [
        { label: "Block Ciphers & Obsolete DES", anchor: "block-ciphers-des" },
        { label: "AES Key Sizes & Four Round Operations", anchor: "aes-overview" },
        { label: "Stream vs. Block Ciphers", anchor: "stream-vs-block" },
        { label: "Modes of Operation & Padding", anchor: "modes-padding" },
        { label: "RSA Keys & Toy Factorization", anchor: "rsa-foundations" },
        { label: "Public-Key Encryption vs. Signatures", anchor: "public-key-workflows" },
        { label: "Hybrid Encryption for Files", anchor: "hybrid-encryption" },
        { label: "OpenSSL Beginner Commands", anchor: "openssl-commands" },
        { label: "Kali / Windows Setup & Notebook Kernel", anchor: "environment-setup" }
      ]
    }
  ]
};
