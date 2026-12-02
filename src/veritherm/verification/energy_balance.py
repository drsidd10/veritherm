"""
energy_balance.py

Energy-conservation verification utilities.

Purpose
-------
Verify compliance with the First Law
of Thermodynamics.

Repository Philosophy
---------------------

Numerical solutions that violate energy
conservation should not be considered
verified.
"""

from dataclasses import dataclass


@dataclass
class EnergyBalanceResult:
    """
    Energy-balance result.
    """

    energy_in: float

    energy_out: float

    generation: float

    accumulation: float

    imbalance: float

    passed: bool


def energy_balance_error(
    energy_in: float,
    energy_out: float,
    generation: float = 0.0,
    accumulation: float = 0.0,
):
    """
    Calculate residual energy imbalance.

    Returns
    -------
    float

    Units
    -----
    W
    """

    return (
        energy_in
        - energy_out
        + generation
        - accumulation
    )


def check_energy_balance(
    energy_in: float,
    energy_out: float,
    generation: float = 0.0,
    accumulation: float = 0.0,
    tolerance: float = 1e-6,
):
    """
    Assess energy conservation.

    Returns
    -------
    EnergyBalanceResult
    """

    imbalance = energy_balance_error(
        energy_in,
        energy_out,
        generation,
        accumulation,
    )

    passed = abs(
        imbalance
    ) <= tolerance

    return EnergyBalanceResult(
        energy_in=energy_in,
        energy_out=energy_out,
        generation=generation,
        accumulation=accumulation,
        imbalance=imbalance,
        passed=passed,
    )