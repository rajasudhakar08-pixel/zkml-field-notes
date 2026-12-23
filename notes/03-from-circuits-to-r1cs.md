# From "I ran this model" to R1CS

Sketch of the chain I'm trying to understand, written before building it:

1. A model's inference is an arithmetic circuit: additions and multiplications.
2. Floating point doesn't live in a prime field, so weights/activations get
   quantized to integers (and scaled by some factor like 2^8 or 2^16).
3. Every multiplication `a * b = c` becomes a rank-1 constraint:
   `(A · w) * (B · w) = (C · w)`, where `w` is the witness vector
   (inputs, intermediate values, outputs, and the constant 1).
4. Non-linearities like ReLU or comparisons need range checks: prove that a
   value is in `[0, 2^k)` by decomposing it into bits and constraining
   `bit * (bit - 1) = 0` for each bit. That blows up constraint count fast.
5. A SNARK then proves knowledge of a witness `w` satisfying all constraints,
   without revealing the private parts of `w`.

Open questions I still have:

- How many constraints does even a 2-layer MLP actually take once you include
  range checks?
- Who decides the quantization scale, and how do you bound the error against
  the original float model?
- What exactly does the verifier check about the *model* vs the *inputs*?
  A proof that "some model produced this output" is useless unless the model
  is committed to.

That last question is probably the thing I want to answer with my next project.
