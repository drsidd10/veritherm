"""
helpers.py

Reusable engineering utility functions.
"""

import numpy as np


def calculate_fourier_number(
    thermal_diffusivity: float,
    dt: float,
    dx: float,
) -> float:
    """
    Calculate Fourier number.

    Fo = αΔt / Δx²

    Parameters
    ----------
    thermal_diffusivity : float
        m²/s

    dt : float
        s

    dx : float
        m

    Returns
    -------
    float
    """

    return (
        thermal_diffusivity
        * dt
        /
        dx**2
    )


def calculate_biot_number(
    convection_coefficient: float,
    characteristic_length: float,
    conductivity: float,
) -> float:
    """
    Calculate Biot number.

    Bi = hL/k

    Returns
    -------
    float
    """

    return (
        convection_coefficient
        * characteristic_length
        /
        conductivity
    )


def percentage_error(
    reference_value: float,
    predicted_value: float,
) -> float:
    """
    Percentage error.

    Returns
    -------
    float
    """

    return (
        (predicted_value - reference_value)
        /
        reference_value
        * 100.0
    )


def temperature_rise(
    final_temperature: float,
    initial_temperature: float,
) -> float:
    """
    Calculate temperature rise.

    Returns
    -------
    float
    """

    return (
        final_temperature
        - initial_temperature
    )