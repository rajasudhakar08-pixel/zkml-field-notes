import pytest

from field_playground import P, FieldElement, lagrange_interpolate, polynomial_eval


def test_additive_and_multiplicative_inverses():
    a = FieldElement(12345)
    assert a + (-a) == FieldElement(0)
    assert (a / a) == FieldElement(1)
    assert (a * a.inverse) == FieldElement(1)


def test_modular_wraparound():
    assert FieldElement(P - 1) + FieldElement(1) == FieldElement(0)
    assert FieldElement(-7).value == P - 7


def test_zero_has_no_inverse():
    with pytest.raises(ZeroDivisionError):
        _ = FieldElement(0).inverse


def test_polynomial_eval_matches_plain_arithmetic():
    # 3 + 0*x + 2*x^2 at x = 4 -> 35
    assert polynomial_eval([3, 0, 2], 4) == 35


def test_lagrange_interpolation_recovers_quadratic():
    # y = x^2 through (1,1), (2,4), (3,9); at x = 7 -> 49
    assert lagrange_interpolate([1, 2, 3], [1, 4, 9], 7) == 49


def test_lagrange_rejects_duplicate_x():
    with pytest.raises(ValueError):
        lagrange_interpolate([1, 1], [2, 3], 0)
