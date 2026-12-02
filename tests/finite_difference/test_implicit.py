"""
test_implicit.py

Verification tests for Implicit1D.
"""

import numpy as np

from veritherm.finite_difference.implicit import (
    Implicit1D,
)


def test_grid_creation():

    solver = Implicit1D(
        length=0.1,
        nodes=11,
        thermal_diffusivity=1e-5,
        dt=0.1,
    )

    assert len(solver.x) == 11


def test_solution_shape():

    solver = Implicit1D(
        length=0.1,
        nodes=11,
        thermal_diffusivity=1e-5,
        dt=0.1,
    )

    history = solver.solve(
        20,
        100,
        0,
        1,
    )

    assert history.ndim == 2


def test_boundary_conditions():

    solver = Implicit1D(
        length=0.1,
        nodes=21,
        thermal_diffusivity=1e-5,
        dt=0.1,
    )

    history = solver.solve(
        20,
        100,
        0,
        2,
    )

    assert np.allclose(
        history[:, 0],
        100,
    )

    assert np.allclose(
        history[:, -1],
        0,
    )


def test_temperature_bounds():

    solver = Implicit1D(
        length=0.1,
        nodes=21,
        thermal_diffusivity=1e-5,
        dt=0.1,
    )

    history = solver.solve(
        20,
        100,
        0,
        2,
    )

    assert history.min() >= 0

    assert history.max() <= 100


def test_converges_to_steady_state():

    solver = Implicit1D(
        length=0.1,
        nodes=21,
        thermal_diffusivity=1e-5,
        dt=0.1,
    )

    history = solver.solve(
        20,
        100,
        0,
        500,
    )

    expected = np.linspace(
        100,
        0,
        21,
    )

    assert np.allclose(
        history[-1],
        expected,
        atol=1.0,
    )