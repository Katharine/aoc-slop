# 2020 Day 25: Combo Breaker

## Part 1

The cryptographic handshake between the RFID card and the door is a Diffie-Hellman key exchange modulo $p = 20201227$ with generator (subject number) $g = 7$:

- $\text{pk}_{\text{card}} \equiv 7^{a} \pmod{20201227}$
- $\text{pk}_{\text{door}} \equiv 7^{b} \pmod{20201227}$
- $\text{key} \equiv \text{pk}_{\text{door}}^{a} \equiv \text{pk}_{\text{card}}^{b} \equiv 7^{ab} \pmod{20201227}$

In [`part1.py`](part1.py), we solve the discrete logarithm problem for each public key using **Baby-Step Giant-Step (BSGS)** in $O(\sqrt{p})$ time and space ($\sqrt{20201227} \approx 4495$ steps), verify that both sides derive the same shared secret, and output the encryption key.

- **Answer**: `11288669`

## Part 2

As the final puzzle of Advent of Code 2020, Part 2 requires no additional computation—once Part 1 is solved alongside all 48 prior stars (49 stars total), the 50th star is claimed automatically to cover the room deposit and complete the 2020 calendar (`50*`).
