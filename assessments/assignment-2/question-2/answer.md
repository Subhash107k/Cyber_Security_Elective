# Question 2

> Message encrypted and Decryption using openssl command line argument. ( can be done on windows or Linux)
> 1. Alice Using openssl generate RSA keys.
> 2. Alice distributes the Public using ( via email, whatsapp ) .
> 3. Alice composes a message in a text file ( ex:plain.txt).
> 4. Alice encrypts the text file using the private key . The encrypted file has a name msg_encrypt.
> 5. Alice sends the encrypted file to Bob via Whatapps or email.
> 6. Bob decrypts the encrypted file using the Alice public key.

The `openssl` commands are the same on Windows and Linux.

### 1. Alice generates RSA keys

```bash
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out alice_private.pem
openssl pkey -in alice_private.pem -pubout -out alice_public.pem
```

### 2. Alice distributes the public key

Alice sends **`alice_public.pem`** to Bob by email or WhatsApp (as a document). She never sends `alice_private.pem`.

### 3. Alice composes a message

```bash
echo "Hello Bob, this message is from Alice." > plain.txt
```

On Windows, Notepad can be used instead. Keep the message to 64 bytes or less: `openssl pkeyutl -sign` rejects
longer input, because it is designed to sign short hash values.

### 4. Alice encrypts the file using her private key

```bash
openssl pkeyutl -sign -inkey alice_private.pem -in plain.txt -out msg_encrypt
```

OpenSSL calls the private-key operation `-sign`. No hash is requested, so the message itself is padded and
transformed with the private key.

### 5. Alice sends the encrypted file to Bob

Alice sends `msg_encrypt` by WhatsApp (as a document) or email.

### 6. Bob decrypts the file using Alice's public key

```bash
openssl pkeyutl -verifyrecover -pubin -inkey alice_public.pem -in msg_encrypt -out decrypted.txt
cat decrypted.txt        # Windows Command Prompt: type decrypted.txt
```

## Result

```text
Hello Bob, this message is from Alice.
MATCH: decrypted.txt is identical to plain.txt
```

[openssl_demo.sh](openssl_demo.sh) runs all the steps on one computer (`bash openssl_demo.sh`), and
[output.txt](output.txt) is the full output.

### Screenshot

![Terminal running openssl_demo.sh, ending with MATCH](screenshots/01-openssl-demo.png)

This is a separate run from `output.txt`, so the key and the encrypted bytes are different. The script does Alice's and Bob's
steps on one computer, so the picture does not show the files being sent by WhatsApp or email.

## What this proves

Anyone who has Alice's public key can read `msg_encrypt`, so this method **does not keep the message secret**.
It proves that the message came from Alice, because only she has the private key. This is the idea behind a
digital signature.

To keep a message secret for Bob, Alice would use **Bob's public key**, and only Bob's private key could open it:

```bash
openssl pkeyutl -encrypt -pubin -inkey bob_public.pem -pkeyopt rsa_padding_mode:oaep -in plain.txt -out secret.bin
openssl pkeyutl -decrypt -inkey bob_private.pem -pkeyopt rsa_padding_mode:oaep -in secret.bin -out decrypted.txt
```
