# Question 5

> KeyLength , Key Space and Brute Force assignment
> https://forms.gle/kEMxLyedVg834jQp6

The question inside the form:

> Write a phython program that takes Keylength as input.
> The program should encrypt the data "12345".
> The encrypted data is printed on the console.
> ./encrypt_me 16
> @#$!@
>
> Write a program that takes Keylength and encrypted data as input.
> The program should decrypt  the data which is the output of the previous program
> Since the encryption key is not known, brute force approach should be followed.
> Measure the time taken to perform brute force attack when the keylength is
> 8, 16, 32, 64, 128,256,1024
>
> Hint Use this so that u are not in a loop
> if ( decryt_data == "12345" )
> print "DONE"
> return 0
>
> ./decrypt_me 16

## Programs

- [encrypt_me.py](encrypt_me.py) encrypts `12345` with a random key and prints the result in hex.
- [decrypt_me.py](decrypt_me.py) tries every key until the result is `12345`, then prints `DONE` and the time.
- [toy_cipher.py](toy_cipher.py) is the cipher both programs share. AES accepts only 128, 192 and 256-bit keys, so I
  used XOR with SHA-256(key), which accepts every length in the question.

```bash
python encrypt_me.py 16
python decrypt_me.py 16 68968dcf90
python decrypt_me.py 32 <encrypted data> --limit 0    # no time limit
```

## Time taken

Measured with 6 processes on a 12-thread laptop. Full output: [output.txt](output.txt).

| Key length (bits) | Key space | Result | Time |
|---:|---:|---|---|
| 8 | 256 | Key found | 0.0003 s |
| 16 | 65,536 | Key found | 0.0718 s |
| 32 | 4.29 × 10⁹ | Key found | 1059.3 s (17.7 minutes) |
| 64 | 1.84 × 10¹⁹ | Not finished | about 1.9 × 10⁵ years (estimate) |
| 128 | 3.40 × 10³⁸ | Not finished | about 3.5 × 10²⁴ years (estimate) |
| 256 | 1.16 × 10⁷⁷ | Not finished | about 1.3 × 10⁶³ years (estimate) |
| 1024 | 1.80 × 10³⁰⁸ | Not finished | about 2 × 10²⁹⁴ years (estimate) |

### Screenshot

![Terminal running encrypt_me.py and decrypt_me.py for 8, 16, 64, 128, 256 and 1024 bits](screenshots/01-brute-force.png)

This is a separate run from the table, so the keys, speeds and times are different. It leaves out 32 bits because that search
takes many minutes. The 32-bit result is in [output.txt](output.txt).

### Notes on the times

The 32-bit key was found after about 65% of the key space. Trying all of it would take about 27 minutes.

For 64 bits and above, the search cannot finish. The program ran for 5 seconds to measure its speed (about
3 million keys per second), then calculated:

**Time to try every key = 2^(key length) ÷ keys per second**

On average the key is found halfway, so the expected time is half of this.

## Conclusions

- **Each extra bit doubles the key space.** Going from 16 to 32 bits multiplies the work by 65,536, not by 2.
- Keys of 32 bits or less give no real protection. A 64-bit key defeats one laptop, but not an attacker with
  large amounts of specialised hardware.
- Keys of 128 bits or more cannot be brute-forced with any known technology.
- A 1024-bit key adds nothing in practice. In this toy cipher, SHA-256 also limits the real strength to 256 bits.
- With only 5 bytes (40 bits) of known data, more than one key can produce `12345` when the key is about 40 bits or
  longer. A real attacker would need more known data to be sure of the key.
- RSA key lengths cannot be compared with these. RSA is attacked by factoring, so it needs 2048 bits or more.
 