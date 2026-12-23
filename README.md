# zkml-field-notes

A learning log while I work through the math behind zero-knowledge machine learning.

I'm starting from zero here: I know a bit of Python, I've read a couple of
zkML papers (ezkl, Jolt Atlas), and I want to actually understand what a
"constraint" is before I try to compile a neural network into one.

Honestly the first few days were mostly me realizing how much of the terminology
I'd been using without understanding. So this repo is deliberately small and
slow: one toy program per concept, plus notes written while it's still fresh.

## What's in here

- `notes/01-finite-fields.md` — why everything happens `mod p`
- `notes/02-commitments.md` — Merkle commitments and what they don't give you
- `notes/03-from-circuits-to-r1cs.md` — my current (incomplete) mental model
- `field_playground.py` — field arithmetic and Lagrange interpolation, from scratch
- `merkle_demo.py` — a toy Merkle tree with inclusion proofs

## Running it

```bash
python -m pytest -q
python field_playground.py
python merkle_demo.py
```

Only Python 3.10+ standard library needed for now.

## Where this is going

This is project 1 of a sequence I'm building to get to verifiable inference:

1. **this repo** — field and commitment basics
2. `onnx-int8-playground` — quantizing a tiny neural net and seeing what breaks
3. `r1cs-ml-compiler` — turning that quantized net into actual constraints
4. `groth16-ml-prover` — proving and verifying those constraints
5. `verifiable-inference-market` — putting the pieces behind a service

No claims of security or performance. If you spot a mistake in the notes,
an issue would genuinely be appreciated.
