"""
test_cylinder.py

Verification tests for hollow-cylinder
analytical solutions.
"""

import numpy as np

from veritherm.analytical.cylinder import (
    cylinder_temperature,
    cylinder_heat_rate,
)

from veritherm.analytical.thermal_resistance import (
    cylinder_resistance,
)


def test_inner_boundary_condition():
    """
    Verify inner-radius temperature.
    """

    temperature = cylinder_temperature(
        radius=0.05,
        inner_radius=0.05,
        outer_radius=0.10,
        inner_temperature=100.0,
        outer_temperature=0.0,
    )

    assert np.isclose(
        temperature,
        100.0,
    )


def test_outer_boundary_condition():
    """
    Verify outer-radius temperature.
    """

    temperature = cylinder_temperature(
        radius=0.10,
        inner_radius=0.05,
        outer_radius=0.10,
        inner_temperature=100.0,
        outer_temperature=0.0,
    )

    assert np.isclose(
        temperature,
        0.0,
    )


def test_monotonic_temperature_profile():
    """
    Verify expected temperature decrease.
    """

    radii = np.linspace(
        0.05,
        0.10,
        20,
    )

    temperatures = cylinder_temperature(
        radius=radii,
        inner_radius=0.05,
        outer_radius=0.10,
        inner_temperature=100.0,
        outer_temperature=0.0,
    )

    assert np.all(
        np.diff(temperatures) < 0
    )


def test_positive_heat_rate():
    """
    Heat should flow hot→cold.
    """

    q = cylinder_heat_rate(
        conductivity=20,
        length=1,
        inner_radius=0.05,
        outer_radius=0.10,
        inner_temperature=100,
        outer_temperature=0,
    )

    assert q > 0


def test_cylinder_resistance_positive():
    """
    Resistance must remain positive.
    """

    resistance = cylinder_resistance(
        inner_radius=0.05,
        outer_radius=0.10,
        conductivity=20.0,
        length=1.0,
    )

    assert resistance > 0