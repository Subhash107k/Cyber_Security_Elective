# Question 3 - Random numbers

## Program

[random_numbers.py](random_numbers.py) asks how many numbers I want and the range to pick them from. Then it makes random
numbers in different ways so I can compare them.

```bash
python random_numbers.py
```

The full output of one run is in [output.txt](output.txt). For that run I asked for 10 numbers from 1 to 100.

## What I found

**1. `random` without a seed.** The numbers change every time I run the program. They look random, but Python makes them
with a formula, so they are called *pseudo-random*.

**2. `random` with seed 42.** I got the same list twice:

```text
first : [82, 15, 4, 95, 36, 32, 29, 18, 95, 14]
second: [82, 15, 4, 95, 36, 32, 29, 18, 95, 14]
```

Anyone who knows the seed can make the same numbers. This is useful for testing a program, but it is bad for a password
or a key.

**3. `secrets`.** This module takes its randomness from the operating system. There is no seed for me to set, and the
numbers cannot be guessed from earlier ones. I also used it to make a 128-bit key.

**4. Are the numbers spread evenly?** I rolled a dice in the program and counted each face. If it is fair, each face
should come up about the same number of times.

| Rolls | Biggest difference from the expected count |
|---:|---:|
| 60 | 20.0% |
| 6,000 | 3.1% |
| 600,000 | 0.5% |

With only 60 rolls the counts are uneven, but with more rolls they get close to equal.

## Conclusion

Numbers can be spread evenly and still be unsafe. The list from seed 42 looks random, but it is the same every time. So for
games and tests I can use `random`, but for keys, passwords and tokens I should use `secrets`.
