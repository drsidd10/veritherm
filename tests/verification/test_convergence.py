"""
test_convergence.py

Verification tests for convergence framework.
"""

import numpy as np

from veritherm.verification.convergence import (
    ConvergenceStudy,
)


def test_add_result():

    study = ConvergenceStudy()

    study.add_result(
        nodes=10,
        numerical=np.array([1.0, 2.0]),
        analytical=np.array([1.1, 2.1]),
    )

    assert len(study.results) == 1


def test_mesh_sizes():

    study = ConvergenceStudy()

    study.add_result(
        10,
        np.array([1]),
        np.array([1.1]),
    )

    study.add_result(
        20,
        np.array([1]),
        np.array([1.05]),
    )

    mesh_sizes = study.mesh_sizes()

    assert np.allclose(
        mesh_sizes,
        [10, 20],
    )


def test_error_array():

    study = ConvergenceStudy()

    study.add_result(
        10,
        np.array([1.0]),
        np.array([1.2]),
    )

    study.add_result(
        20,
        np.array([1.0]),
        np.array([1.1]),
    )

    errors = study.errors()

    assert len(errors) == 2


def test_detect_convergence():

    study = ConvergenceStudy()

    study.add_result(
        10,
        np.array([1.0]),
        np.array([1.5]),
    )

    study.add_result(
        20,
        np.array([1.0]),
        np.array([1.2]),
    )

    study.add_result(
        40,
        np.array([1.0]),
        np.array([1.1]),
    )

    assert study.is_converging()


def test_summary_structure():

    study = ConvergenceStudy()

    study.add_result(
        10,
        np.array([1]),
        np.array([1.2]),
    )

    study.add_result(
        20,
        np.array([1]),
        np.array([1.1]),
    )

    study.add_result(
        40,
        np.array([1]),
        np.array([1.05]),
    )

    summary = study.summary()

    assert "converging" in summary
    assert "latest_error" in summary
    assert "observed_order" in summary


def test_observed_order_returns_value():

    study = ConvergenceStudy()

    study.add_result(
        10,
        np.array([1.0]),
        np.array([1.5]),
    )

    study.add_result(
        20,
        np.array([1.0]),
        np.array([1.25]),
    )

    study.add_result(
        40,
        np.array([1.0]),
        np.array([1.125]),
    )

    order = study.observed_order()

    assert order is not None


def test_non_converging_case():

    study = ConvergenceStudy()

    study.add_result(
        10,
        np.array([1.0]),
        np.array([1.1]),
    )

    study.add_result(
        20,
        np.array([1.0]),
        np.array([1.3]),
    )

    study.add_result(
        40,
        np.array([1.0]),
        np.array([1.5]),
    )

    assert not study.is_converging()