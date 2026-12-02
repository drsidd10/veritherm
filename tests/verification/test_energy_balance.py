"""
test_energy_balance.py

Verification tests for energy balance utilities.
"""

from veritherm.verification.energy_balance import (
    energy_balance_error,
)

from veritherm.verification.energy_balance import (
    check_energy_balance,
)


def test_perfect_balance():

    imbalance = energy_balance_error(
        energy_in=100.0,
        energy_out=100.0,
    )

    assert imbalance == 0.0


def test_steady_state_case():

    result = check_energy_balance(
        energy_in=500.0,
        energy_out=500.0,
    )

    assert result.passed


def test_transient_case():

    result = check_energy_balance(
        energy_in=1000,
        energy_out=800,
        accumulation=200,
    )

    assert result.passed


def test_generation_case():

    result = check_energy_balance(
        energy_in=500,
        energy_out=700,
        generation=200,
    )

    assert result.passed


def test_detect_imbalance():

    result = check_energy_balance(
        energy_in=500,
        energy_out=400,
        generation=50,
        accumulation=0,
    )

    assert not result.passed


def test_positive_imbalance():

    imbalance = energy_balance_error(
        500,
        400,
    )

    assert imbalance > 0


def test_negative_imbalance():

    imbalance = energy_balance_error(
        400,
        500,
    )

    assert imbalance < 0


def test_result_fields():

    result = check_energy_balance(
        energy_in=100,
        energy_out=100,
    )

    assert hasattr(
        result,
        "passed",
    )

    assert hasattr(
        result,
        "imbalance",
    )


def test_custom_tolerance():

    result = check_energy_balance(
        energy_in=100.0,
        energy_out=99.9999,
        tolerance=1e-3,
    )

    assert result.passed