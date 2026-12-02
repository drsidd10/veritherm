"""
Cross-solver verification.
"""

import numpy as np

from veritherm.finite_difference.explicit import (
    Explicit1D,
)

from veritherm.finite_difference.implicit import (
    Implicit1D,
)

from veritherm.finite_difference.crank_nicolson import (
    CrankNicolson1D,
)


def test_solver_agreement():

    explicit = Explicit1D(
        length=0.1,
        nodes=21,
        thermal_diffusivity=1e-5,
        dt=0.01,
    )

    implicit = Implicit1D(
        length=0.1,
        nodes=21,
        thermal_diffusivity=1e-5,
        dt=0.1,
    )

    crank = CrankNicolson1D(
        length=0.1,
        nodes=21,
        thermal_diffusivity=1e-5,
        dt=0.1,
    )

    explicit_result = explicit.solve(
        20,
        100,
        0,
        500,
    )[-1]

    implicit_result = implicit.solve(
        20,
        100,
        0,
        500,
    )[-1]

    crank_result = crank.solve(
        20,
        100,
        0,
        500,
    )[-1]

    assert np.allclose(
        explicit_result,
        implicit_result,
        atol=1.0,
    )

    assert np.allclose(
        implicit_result,
        crank_result,
        atol=1.0,
    )