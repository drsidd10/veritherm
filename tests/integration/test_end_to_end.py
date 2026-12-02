"""
test_end_to_end.py

End-to-end workflow verification.

This test validates the complete
veritherm workflow:

Material
    ↓

Solver
    ↓

Verification
    ↓

Evidence
"""

import numpy as np

from veritherm.materials import (
    ALUMINIUM_6061,
)

from veritherm.finite_difference.explicit import (
    Explicit1D,
)

from veritherm.verification.norms import (
    l2_error,
)

from veritherm.verification.energy_balance import (
    check_energy_balance,
)


def test_complete_workflow():

    material = ALUMINIUM_6061

    solver = Explicit1D(
        length=0.1,
        nodes=21,
        thermal_diffusivity=(
            material.thermal_diffusivity
        ),
        dt=0.01,
    )

    history = solver.solve(
        initial_temperature=20.0,
        left_temperature=100.0,
        right_temperature=0.0,
        total_time=100.0,
    )

    final_profile = history[-1]

    analytical = np.linspace(
        100.0,
        0.0,
        21,
    )

    error = l2_error(
        final_profile,
        analytical,
    )

    assert error < 0.15


def test_energy_conservation_workflow():

    result = check_energy_balance(
        energy_in=1000.0,
        energy_out=1000.0,
    )

    assert result.passed


def test_material_integration():

    material = ALUMINIUM_6061

    assert (
        material.thermal_diffusivity
        > 0
    )


def test_solver_output_dimensions():

    material = ALUMINIUM_6061

    solver = Explicit1D(
        length=0.1,
        nodes=31,
        thermal_diffusivity=(
            material.thermal_diffusivity
        ),
        dt=0.001,
    )

    history = solver.solve(
        initial_temperature=20,
        left_temperature=100,
        right_temperature=0,
        total_time=1,
    )

    assert history.shape[1] == 31