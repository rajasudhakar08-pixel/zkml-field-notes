# Finite fields, the slow way

I kept seeing `mod p` in every zkML paper and nodding along without really
feeling why it works. So I wrote a tiny module to play with it.

The field I'm using is the scalar field of BN254:

`p = 21888242871839275222246405745257275088696311157297823662689037894645226208583`

Everything stays in `[0, p-1]`. Division means multiplying by `a^(p-2) mod p`
(Fermat's little theorem), which `pow(a, -1, p)` does in Python 3.8+.

Things that clicked once I actually ran numbers:

- `(a + b) mod p` and `(a * b) mod p` behave like normal arithmetic, just wrapping.
- Negative numbers are fine: `-1 mod p` is `p - 1`.
- You cannot divide by zero, obviously, and the field has no notion of "close to zero" —
  there's no epsilon, no floating point drift.
- That exactness is the whole reason ZK circuits use fields instead of floats.

Next I need to understand how a polynomial identity becomes a constraint,
and why a prover can convince someone of an evaluation without revealing the input.
