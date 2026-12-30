# Question 7

> List three important learning from today's session.

1. **RSA is only as strong as the difficulty of factoring N.** With only N and e, my program recovered p, q and d
   for a 64-bit key in a fraction of a second. Real keys must be at least 2048 bits.
2. **Which key is used decides what is protected.** Encrypting with Alice's private key proves that the message came
   from Alice, but anyone with her public key can read it. For secrecy, the sender must use the receiver's public key.
3. **Each extra key bit doubles the brute-force work, but only if the key is truly random.** A 16-bit key falls in
   under a second, while a 128-bit key is out of reach. Keys must come from a secure source such as `secrets`,
   because numbers from a known seed can be predicted.
