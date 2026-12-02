"""
plane_wall.py

Analytical solution for one-dimensional
steady-state plane-wall conduction.

Assumptions
-----------
- steady state
- one-dimensional
- constant thermal conductivity
- no heat generation
"""

import numpy as np


def plane_wall_temperature(
    x,
    length,
    t_left,
    t_right,
):
    """
    Temperature distribution.

    Parameters
    ----------
    x : array_like
        Position [m]

    length : float
        Wall thickness [m]

    t_left : float
        Left surface temperature [°C]

    t_right : float
        Right surface temperature [°C]

    Returns
    -------
    ndarray
    """

    x = np.asarray(x)

    return (
        t_left
        + ((t_right - t_left) / length) * x
    )


def plane_wall_heat_flux(
    conductivity,
    length,
    t_left,
    t_right,
):
    """
    Fourier heat flux.

    Returns
    -------
    float

    Units
    -----
    W/m²
    """

    return (
        conductivity
        * (t_left - t_right)
        / length
    )


def plane_wall_heat_rate(
    conductivity,
    area,
    length,
    t_left,
    t_right,
):
    """
    Heat transfer rate.

    Returns
    -------
    float

    Units
    -----
    W
    """

    q_flux = plane_wall_heat_flux(
        conductivity,
        length,
        t_left,
        t_right,
    )

    return q_flux * area