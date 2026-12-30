#!/usr/bin/env bash
# Question 2: run every step on one machine (Linux, or Git Bash on Windows).
# Files go in sandbox_keys/, which .gitignore excludes, so the private key is never committed.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p sandbox_keys && cd sandbox_keys
set -x

# 1. Alice generates her RSA keys
openssl genpkey -quiet -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out alice_private.pem
openssl pkey -in alice_private.pem -pubout -out alice_public.pem

# 2. Alice sends alice_public.pem (never alice_private.pem) to Bob
cat alice_public.pem

# 3. Alice composes the message
echo "Hello Bob, this message is from Alice." > plain.txt

# 4. Alice encrypts it with her PRIVATE key
openssl pkeyutl -sign -inkey alice_private.pem -in plain.txt -out msg_encrypt
od -A x -t x1 msg_encrypt | head -n 4

# 5. Alice sends msg_encrypt to Bob

# 6. Bob decrypts it with Alice's PUBLIC key
openssl pkeyutl -verifyrecover -pubin -inkey alice_public.pem -in msg_encrypt -out decrypted.txt
cat decrypted.txt
cmp plain.txt decrypted.txt && echo "MATCH: decrypted.txt is identical to plain.txt"
