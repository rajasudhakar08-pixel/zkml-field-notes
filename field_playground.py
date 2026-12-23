"""Small finite-field playground used while learning zkML primitives.

Nothing here is optimized or cryptographically interesting on its own; it is
just a way to get intuition for arithmetic mod the BN254 scalar field.
"""

from __future__ import annotations

from typing import Iterable

# Scalar field modulus of BN254 (the curve most zkML tools target).
P = 21888242871839275222246405745257275088696311157297823662689037894645226208583


class FieldElement:
    """An integer modulo P with the usual field operations."""

    def __init__(self, value: int) -> None:
        self.value = value % P

    @property
    def inverse(self) -> "FieldElement":
        if self.value == 0:
            raise ZeroDivisionError("zero has no inverse in a field")
        return FieldElement(pow(self.value, -1, P))

    def __add__(self, other: "FieldElement") -> "FieldElement":
        return FieldElement(self.value + other.value)

    def __neg__(self) -> "FieldElement":
        return FieldElement(-self.value)

    def __sub__(self, other: "FieldElement") -> "FieldElement":
        return FieldElement(self.value - other.value)

    def __mul__(self, other: "FieldElement") -> "FieldElement":
        return FieldElement(self.value * other.value)

    def __truediv__(self, other: "FieldElement") -> "FieldElement":
        return self * other.inverse

    def __pow__(self, exponent: int) -> "FieldElement":
        return FieldElement(pow(self.value, exponent, P))

    def __eq__(self, other: object) -> bool:
        return isinstance(other, FieldElement) and self.value == other.value

    def __repr__(self) -> str:
        return f"FieldElement({self.value})"


def polynomial_eval(coeffs: Iterable[int], x: int) -> int:
    """Evaluate a polynomial with integer coefficients at x in the field."""
    acc = FieldElement(0)
    point = FieldElement(x)
    for coeff in reversed(list(coeffs)):
        acc = acc * point + FieldElement(coeff)
    return acc.value


def lagrange_interpolate(xs: list[int], ys: list[int], x: int) -> int:
    """Interpolate a polynomial through (xs, ys) and evaluate at x.

    This is the small trick behind "I know a polynomial passing through these
    points": any two distinct points already determine a unique line, and a
    commitment to that polynomial can be checked at a random point.
    """
    if len(xs) != len(ys) or not xs:
        raise ValueError("need matching, non-empty x and y lists")
    if len(set(xs)) != len(xs):
        raise ValueError("x values must be distinct")

    result = FieldElement(0)
    for i, xi in enumerate(xs):
        basis = FieldElement(1)
        for j, xj in enumerate(xs):
            if i == j:
                continue
            basis = basis * (FieldElement(x - xj) / FieldElement(xi - xj))
        result = result + FieldElement(ys[i]) * basis
    return result.value


if __name__ == "__main__":
    a, b = FieldElement(17), FieldElement(5)
    print("a + b =", a + b)
    print("a / b =", a / b)
    print("(a / b) * b == a:", (a / b) * b == a)
    print("-1 + 1 == 0:", FieldElement(-1) + FieldElement(1) == FieldElement(0))
    print("poly [3, 0, 2] at x=4:", polynomial_eval([3, 0, 2], 4))
    print("interpolated value:", lagrange_interpolate([1, 2, 3], [1, 4, 9], 7))
