"""
test_sphere.py

Verification tests for spherical
analytical solutions.
"""

import numpy as np

from veritherm.analytical.sphere import (
    sphere_temperature,
    sphere_heat_rate,
)

from veritherm.analytical.thermal_resistance import (
    sphere_resistance,
)


def test_inner_boundary_condition():
    """
    Verify temperature at inner radius.
    """

    temperature = sphere_temperature(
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
    Verify temperature at outer radius.
    """

    temperature = sphere_temperature(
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


def test_temperature_decrease():
    """
    Temperature should decrease with radius.
    """

    radii = np.linspace(
        0.05,
        0.10,
        25,
    )

    temperatures = sphere_temperature(
        radius=radii,
        inner_radius=0.05,
        outer_radius=0.10,
        inner_temperature=100,
        outer_temperature=0,
    )

    assert np.all(
        np.diff(temperatures) < 0
    )


def test_positive_heat_rate():
    """
    Verify heat transfer direction.
    """

    q = sphere_heat_rate(
        conductivity=10,
        inner_radius=0.05,
        outer_radius=0.10,
        inner_temperature=100,
        outer_temperature=0,
    )

    assert q > 0


def test_sphere_resistance_positive():
    """
    Resistance should always be positive.
    """

    resistance = sphere_resistance(
        inner_radius=0.05,
        outer_radius=0.10,
        conductivity=10,
    )

    assert resistance > 0