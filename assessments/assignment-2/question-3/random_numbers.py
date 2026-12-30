"""Question 3: print random numbers and study how random they are.

The program asks how many numbers to print and the range to pick them from.
Run it several times with the same input: sections 1 and 3 change on every run, section 2 never does.
"""

import random
import secrets
from collections import Counter


def ask_int(prompt: str, minimum: int | None = None) -> int:
    """Keep asking until the user types a whole number that is at least `minimum`."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("   Please enter a whole number.")
            continue
        if minimum is None or value >= minimum:
            return value
        print(f"   Please enter {minimum} or more.")


def show_distribution(count: int) -> None:
    """Roll a die `count` times and show how often each face appears."""
    rolls = Counter(random.randint(1, 6) for _ in range(count))
    expected = count / 6
    worst = max(abs(rolls[face] - expected) / expected for face in range(1, 7))
    counts = "  ".join(f"{face}:{rolls[face]}" for face in range(1, 7))
    print(f"{count:>7} rolls -> {counts}  (largest deviation {worst:.1%})")


how_many = ask_int("How many random numbers? ", minimum=1)
low = ask_int("Smallest number: ")
high = ask_int("Largest number: ", minimum=low)

print("\n1. random module, no seed (changes every run)")
print(f"   Integers {low} to {high}:", [random.randint(low, high) for _ in range(how_many)])
print("   Float 0 to 1:", random.random())

print("\n2. random module, seed 42 (identical every run, so it is predictable)")
for attempt in ("first ", "second"):
    generator = random.Random(42)
    print(f"   {attempt}:", [generator.randint(low, high) for _ in range(how_many)])

print("\n3. secrets module (operating-system randomness, safe for keys)")
print(f"   Integers {low} to {high}:", [secrets.randbelow(high - low + 1) + low for _ in range(how_many)])
print("   128-bit key:", secrets.token_hex(16))

print("\n4. Is it uniform? Dice rolls even out as the sample grows")
for size in (60, 6_000, 600_000):
    show_distribution(size)
