"""
sphere.py

Analytical solution for radial conduction
through spherical geometries.

Assumptions
-----------
- steady state
- radial conduction only
- constant thermal conductivity
- no heat generation
"""

import numpy as np


def sphere_temperature(
    radius,
    inner_radius,
    outer_radius,
    inner_temperature,
    outer_temperature,
):
    """
    Spherical temperature distribution.

    Parameters
    ----------
    radius : array_like

    Returns
    -------
    ndarray
    """

    radius = np.asarray(radius)

    a = (
        (
            outer_temperature
            - inner_temperature
        )
        /
        (
            (1.0 / outer_radius)
            -
            (1.0 / inner_radius)
        )
    )

    b = (
        inner_temperature
        -
        a / inner_radius
    )

    return a / radius + b


def sphere_heat_rate(
    conductivity,
    inner_radius,
    outer_radius,
    inner_temperature,
    outer_temperature,
):
    """
    Spherical radial heat-transfer rate.

    Units
    -----
    W
    """

    resistance = (
        (
            1.0 / inner_radius
        )
        -
        (
            1.0 / outer_radius
        )
    ) / (
        4.0
        * np.pi
        * conductivity
    )

    return (
        inner_temperature
        - outer_temperature
    ) / resistance