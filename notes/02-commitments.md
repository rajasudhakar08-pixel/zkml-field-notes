# Commitments: what am I actually committing to?

A commitment should be like sealing a value in an envelope: I can't change it
later, and I can open it to prove what's inside.

The Merkle tree in `merkle_demo.py` is the simplest version: hash all the leaves,
hash pairs upward, publish the root. To prove I meant `values[4]`, I hand over
the value plus one sibling hash per level. The verifier recomputes the root.

What it does *not* give me:

- The proof size grows with log(n), and the verifier still has to know the tree size.
- It commits to a fixed array, not to a polynomial I can evaluate at a secret point.

That last point seems to be why real ZK systems (Groth16, PLONK, STARKs) use
polynomial commitments (KZG, IPA, FRI) instead. KZG gives a constant-size
commitment and a constant-size opening proof, at the cost of a trusted setup.

I wrote a test for odd-sized trees because I realized a missing sibling could
be filled with zero padding in more than one way if the verifier doesn't know
the exact leaf count. Small detail, but it's the kind of thing that would be
easy to wave away when reading a paper.
