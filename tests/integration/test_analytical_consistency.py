"""
test_analytical_consistency.py

Cross-verification tests for analytical models.

Purpose
-------
Verify consistency between:

- analytical heat-rate equations
- thermal-resistance equations

This forms part of the VeriTherm
verification framework.
"""

import numpy as np

from veritherm.analytical.plane_wall import (
    plane_wall_heat_rate,
)

from veritherm.analytical.thermal_resistance import (
    plane_wall_resistance,
)

from veritherm.analytical.cylinder import (
    cylinder_heat_rate,
)

from veritherm.analytical.thermal_resistance import (
    cylinder_resistance,
)

from veritherm.analytical.sphere import (
    sphere_heat_rate,
)

from veritherm.analytical.thermal_resistance import (
    sphere_resistance,
)


def test_plane_wall_consistency():
    """
    Verify:

    Q = ΔT / R

    agrees with

    analytical heat-rate formulation.
    """

    resistance = plane_wall_resistance(
        length=0.1,
        conductivity=10.0,
        area=1.0,
    )

    q_resistance = (
        100.0 - 0.0
    ) / resistance

    q_analytical = plane_wall_heat_rate(
        conductivity=10.0,
        area=1.0,
        length=0.1,
        t_left=100.0,
        t_right=0.0,
    )

    assert np.isclose(
        q_resistance,
        q_analytical,
    )


def test_cylinder_consistency():
    """
    Verify cylindrical resistance
    formulation against analytical
    heat-rate solution.
    """

    resistance = cylinder_resistance(
        inner_radius=0.05,
        outer_radius=0.10,
        conductivity=20.0,
        length=1.0,
    )

    q_resistance = (
        100.0 - 0.0
    ) / resistance

    q_analytical = cylinder_heat_rate(
        conductivity=20.0,
        length=1.0,
        inner_radius=0.05,
        outer_radius=0.10,
        inner_temperature=100.0,
        outer_temperature=0.0,
    )

    assert np.isclose(
        q_resistance,
        q_analytical,
    )


def test_sphere_consistency():
    """
    Verify spherical resistance
    formulation against analytical
    heat-rate solution.
    """

    resistance = sphere_resistance(
        inner_radius=0.05,
        outer_radius=0.10,
        conductivity=10.0,
    )

    q_resistance = (
        100.0 - 0.0
    ) / resistance

    q_analytical = sphere_heat_rate(
        conductivity=10.0,
        inner_radius=0.05,
        outer_radius=0.10,
        inner_temperature=100.0,
        outer_temperature=0.0,
    )

    assert np.isclose(
        q_resistance,
        q_analytical,
    )


def test_resistances_positive():
    """
    Physical sanity check.

    Thermal resistances must remain
    positive for valid geometries.
    """

    plane_r = plane_wall_resistance(
        length=0.1,
        conductivity=10.0,
        area=1.0,
    )

    cyl_r = cylinder_resistance(
        inner_radius=0.05,
        outer_radius=0.10,
        conductivity=20.0,
        length=1.0,
    )

    sphere_r = sphere_resistance(
        inner_radius=0.05,
        outer_radius=0.10,
        conductivity=10.0,
    )

    assert plane_r > 0
    assert cyl_r > 0
    assert sphere_r > 0


def test_zero_temperature_difference():
    """
    Verify zero heat transfer when
    no temperature difference exists.
    """

    q = plane_wall_heat_rate(
        conductivity=10.0,
        area=1.0,
        length=0.1,
        t_left=50.0,
        t_right=50.0,
    )

    assert np.isclose(
        q,
        0.0,
    )