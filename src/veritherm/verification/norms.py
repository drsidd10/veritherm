"""
norms.py

Error metrics used throughout VeriTherm.
"""

import numpy as np


def l2_error(
    numerical,
    analytical,
):
    """
    Relative L2 norm.
    """

    numerical = np.asarray(numerical)

    analytical = np.asarray(
        analytical
    )

    numerator = np.linalg.norm(
        numerical - analytical
    )

    denominator = np.linalg.norm(
        analytical
    )

    return numerator / denominator


def max_error(
    numerical,
    analytical,
):
    """
    Maximum absolute error.
    """

    numerical = np.asarray(numerical)

    analytical = np.asarray(
        analytical
    )

    return np.max(
        np.abs(
            numerical - analytical
        )
    )