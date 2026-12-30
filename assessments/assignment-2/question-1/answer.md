# Question 1

> Objective: Demonstrate why small RSA keys are vulnerable to factorization.
>
> Requirements:
> 1. Generate RSA key pairs of configurable sizes.
> 2. Display public and private key parameters.
> 3. Encrypt a sample message.
> 4. Give the attacker only N and e.
> 5. Recover p and q through factorization.
> 6. Calculate private exponent d.
> 7. Decrypt the ciphertext.
>
> Expected submission:
> - Python source code.
> - Screenshots of execution.
> - Execution time for different key sizes.
> - Explanation of the mathematical principles.
> - Observations and conclusions.

## Answer

The full answer, with code and results, is in this notebook: [rsa_factorization.ipynb](rsa_factorization.ipynb).
There is also a program that asks for your own key size and message: [rsa_interactive.py](rsa_interactive.py).

RSA is safe only if nobody can find the two primes, `p` and `q`, that were multiplied to make `N`. In the notebook, Alice
makes a small key and encrypts a message. The attacker gets only `N` and `e`, finds `p` and `q`, calculates the private key
`d`, and reads the message.

We also timed the attack. In the saved run, a 32-bit key was broken in about 0.0002 seconds and an 80-bit key in about 1.1
seconds. Bigger keys take much longer to break, which is why real RSA keys should be at least 2048 bits.

### Where to find each part

| Expected submission | Section in the notebook |
|---|---|
| Python source code | 3 to 10, and [rsa_interactive.py](rsa_interactive.py) |
| Screenshots of execution | See [Screenshots](#screenshots) below |
| Execution time for different key sizes | 10 |
| Explanation of the mathematical principles | 2 |
| Observations and conclusions | 11 and 12 |

| Requirement | Section |
|---|---|
| 1. Make keys of different sizes | 3 |
| 2. Show the public and private values | 4 |
| 3. Encrypt a message | 5 |
| 4. Give the attacker only N and e | 6 |
| 5. Find p and q | 7 |
| 6. Calculate d | 8 |
| 7. Decrypt the message | 9 |

### Screenshots

The first seven pictures show the notebook's code and its real output, all from the same run. They were made from the saved
notebook with a browser, so they do not show the VS Code window. The last picture is a real terminal window running
`rsa_interactive.py`. It is a separate run, so its key and times are different.

| Screenshot | What it shows |
|---|---|
| [Key parameters](screenshots/01-key-parameters.png) | The public and private values |
| [Encryption](screenshots/02-encryption.png) | The message and the encrypted blocks |
| [Attacker's values](screenshots/03-attacker-values.png) | The attacker has only N and e |
| [Factorization](screenshots/04-factorization.png) | p and q are found |
| [Private key](screenshots/05-private-key.png) | d is calculated |
| [Decryption](screenshots/06-decryption.png) | The message is read |
| [Execution time](screenshots/07-execution-time.png) | The time for each key size |
| [Terminal](screenshots/08-terminal.png) | The program asking for input and running the whole attack |
