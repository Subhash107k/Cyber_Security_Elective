# Question 4 - AES-128, AES-192 and AES-256

## Program

[aes_file.py](aes_file.py) takes a file and encrypts it three times, with a 128-bit, a 192-bit and a 256-bit key. After each
one it decrypts the file again and checks that it is the same as the original.

```bash
pip install cryptography
python aes_file.py sample.txt
```

For each key size it makes two files: a `.enc` file with the encrypted data and a `.key` file with the key. I did not upload
these, because a key should never be shared. Running the program makes new ones.

I also made a notebook, [aes_analysis.ipynb](aes_analysis.ipynb), that goes through each step slowly.

## Result

All three key sizes gave back the original file.

| | AES-128 | AES-192 | AES-256 |
|---|---:|---:|---:|
| Key size | 16 bytes | 24 bytes | 32 bytes |
| Rounds | 10 | 12 | 14 |
| Original file | 77 bytes | 77 bytes | 77 bytes |
| Encrypted file | 105 bytes | 105 bytes | 105 bytes |
| Time for 32 MB | 30.8 ms | 36.7 ms | 28.3 ms |

The encrypted file is 28 bytes bigger than the original. It has a 12-byte nonce at the start and a 16-byte tag at the end.
The size does not depend on the key.

## What I learned

- **AES uses the same key to encrypt and decrypt.** If someone gets the key, they can read the file.
- **The nonce makes each result different.** When I encrypted the same file twice with the same key, the two results did not
  match. The nonce is not secret, but it must not be used twice with the same key.
- **The tag finds changes.** I used AES in GCM mode. When I tried a wrong key, or changed just one bit of the encrypted data,
  the program refused to decrypt it.
- **A small change in the key changes a lot.** Changing one bit of the key changed about half of the encrypted bits.
- **A longer key was not clearly slower.** AES-256 does more rounds, so I expected it to be the slowest, but in my test it was
  the fastest. The times are very close and change on every run, so this test does not show a real difference.

## Conclusion

All three are safe today if the key is random and kept secret. The main difference is the key length and the number of
rounds. AES-128 is enough for normal use, and AES-256 gives extra safety for data that must stay secret for a long time.
