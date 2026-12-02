"""
cylinder.py

Analytical solution for radial conduction
through hollow cylinders.

Assumptions
-----------
- steady state
- radial conduction only
- constant thermal conductivity
- no heat generation
"""

import numpy as np


def cylinder_temperature(
    radius,
    inner_radius,
    outer_radius,
    inner_temperature,
    outer_temperature,
):
    """
    Cylindrical temperature distribution.

    Parameters
    ----------
    radius : array_like

    Returns
    -------
    ndarray
    """

    radius = np.asarray(radius)

    numerator = np.log(
        radius / inner_radius
    )

    denominator = np.log(
        outer_radius / inner_radius
    )

    return (
        inner_temperature
        +
        (
            outer_temperature
            - inner_temperature
        )
        *
        numerator
        /
        denominator
    )


def cylinder_heat_rate(
    conductivity,
    length,
    inner_radius,
    outer_radius,
    inner_temperature,
    outer_temperature,
):
    """
    Radial heat-transfer rate.

    Units
    -----
    W
    """

    return (
        2.0
        * np.pi
        * conductivity
        * length
        * (
            inner_temperature
            - outer_temperature
        )
        /
        np.log(
            outer_radius / inner_radius
        )
    )