"""
test_plane_wall.py

Verification tests for analytical
plane-wall conduction solutions.
"""

import numpy as np

from veritherm.analytical.plane_wall import (
    plane_wall_temperature,
    plane_wall_heat_flux,
    plane_wall_heat_rate,
)

from veritherm.analytical.thermal_resistance import (
    plane_wall_resistance,
)


def test_temperature_left_boundary():
    """
    Verify left boundary condition.
    """

    temperature = plane_wall_temperature(
        x=0.0,
        length=0.1,
        t_left=100.0,
        t_right=0.0,
    )

    assert np.isclose(
        temperature,
        100.0,
    )


def test_temperature_right_boundary():
    """
    Verify right boundary condition.
    """

    temperature = plane_wall_temperature(
        x=0.1,
        length=0.1,
        t_left=100.0,
        t_right=0.0,
    )

    assert np.isclose(
        temperature,
        0.0,
    )


def test_temperature_midpoint():
    """
    Linear profile midpoint.
    """

    temperature = plane_wall_temperature(
        x=0.05,
        length=0.1,
        t_left=100.0,
        t_right=0.0,
    )

    assert np.isclose(
        temperature,
        50.0,
    )


def test_heat_flux():
    """
    Fourier-law verification.
    """

    q = plane_wall_heat_flux(
        conductivity=10.0,
        length=0.1,
        t_left=100.0,
        t_right=0.0,
    )

    assert np.isclose(
        q,
        10000.0,
    )


def test_heat_rate():
    """
    Area-scaled heat transfer.
    """

    q = plane_wall_heat_rate(
        conductivity=10.0,
        area=2.0,
        length=0.1,
        t_left=100.0,
        t_right=0.0,
    )

    assert np.isclose(
        q,
        20000.0,
    )


def test_plane_wall_resistance():
    """
    Thermal resistance verification.
    """

    resistance = plane_wall_resistance(
        length=0.1,
        conductivity=10.0,
        area=2.0,
    )

    assert np.isclose(
        resistance,
        0.005,
    )


def test_array_input():
    """
    Ensure vectorised operation.
    """

    x = np.array([0.0, 0.05, 0.1])

    temperatures = plane_wall_temperature(
        x=x,
        length=0.1,
        t_left=100,
        t_right=0,
    )

    expected = np.array(
        [100, 50, 0]
    )

    assert np.allclose(
        temperatures,
        expected,
    )