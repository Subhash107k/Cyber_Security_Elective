# Breaking Small RSA Keys

This project shows why small RSA keys are not safe. It makes a small RSA key, breaks it using only the public values, and
reads the secret message.

> This is only for learning. Do not use this code to protect real data, and do not attack keys that are not yours.

## Files

| File | What it is |
|---|---|
| [rsa_factorization.ipynb](rsa_factorization.ipynb) | The notebook with the code, explanations and results |
| [rsa_interactive.py](rsa_interactive.py) | A program that asks for your own key size and message, then runs the attack |
| [answer.md](answer.md) | The question, a short answer, and where to find each part |
| [screenshots](screenshots/) | Pictures of the notebook running |

## What you need

- Python 3.10 or newer
- VS Code with the Jupyter extension, or any other Jupyter program
- The `ipykernel` package, which lets Python run notebooks:

```
python -m pip install ipykernel
```

The code itself uses only what comes with Python.

## How to run it

1. Open `rsa_factorization.ipynb`.
2. Click **Select Kernel** and choose your Python.
3. Click **Restart**, then **Run All**.

It may take up to a minute, because the timing section breaks 35 keys.

To try another key size, change `KEY_BITS` in section 4 and run all the cells again. Sizes from 24 to 64 bits break quickly.

### Try your own values

```
python rsa_interactive.py
```

It asks for a key size (24 to 96 bits) and a message. Press Enter to use the suggested value.

## How it works

1. Alice makes two secret primes, `p` and `q`, and multiplies them to get `N`.
2. She shares `N` and `e`. Anyone can use them to encrypt a message for her.
3. The attacker takes `N` and finds `p` and `q` with a method called Pollard's rho.
4. With `p` and `q`, the attacker calculates the private key `d`.
5. The attacker uses `d` to read the message.

## Result

Small keys break in seconds or less, and each extra bit makes the attack slower. The times for each key size are in section 10
of the notebook. They change on every run, because the keys are random and the attack depends on luck.

Real RSA keys should be at least 2048 bits. This attack cannot break a key that large.
