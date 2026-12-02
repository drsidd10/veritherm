"""
test_explicit.py

Verification tests for Explicit1D.
"""

import numpy as np
import pytest

from veritherm.finite_difference.explicit import (
    Explicit1D,
)


def test_explicit_grid_creation():

    solver = Explicit1D(
        length=0.1,
        nodes=11,
        thermal_diffusivity=1e-5,
        dt=0.01,
    )

    assert len(solver.x) == 11


def test_stability_check():

    with pytest.raises(ValueError):

        Explicit1D(
            length=0.1,
            nodes=5,
            thermal_diffusivity=1e-5,
            dt=100,
        )


def test_solution_shape():

    solver = Explicit1D(
        length=0.1,
        nodes=11,
        thermal_diffusivity=1e-5,
        dt=0.01,
    )

    history = solver.solve(
        initial_temperature=20,
        left_temperature=100,
        right_temperature=0,
        total_time=1,
    )

    assert history.ndim == 2


def test_boundary_conditions_preserved():

    solver = Explicit1D(
        length=0.1,
        nodes=21,
        thermal_diffusivity=1e-5,
        dt=0.01,
    )

    history = solver.solve(
        initial_temperature=20,
        left_temperature=100,
        right_temperature=0,
        total_time=1,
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

    solver = Explicit1D(
        length=0.1,
        nodes=21,
        thermal_diffusivity=1e-5,
        dt=0.01,
    )

    history = solver.solve(
        initial_temperature=20,
        left_temperature=100,
        right_temperature=0,
        total_time=1,
    )

    assert history.min() >= 0

    assert history.max() <= 100


def test_approaches_steady_state():

    solver = Explicit1D(
        length=0.1,
        nodes=21,
        thermal_diffusivity=1e-5,
        dt=0.01,
    )

    history = solver.solve(
        initial_temperature=20,
        left_temperature=100,
        right_temperature=0,
        total_time=500,
    )

    final_profile = history[-1]

    expected = np.linspace(
        100,
        0,
        21,
    )

    assert np.allclose(
        final_profile,
        expected,
        atol=1.0,
    )