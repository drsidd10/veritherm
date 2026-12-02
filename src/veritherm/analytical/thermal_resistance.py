"""
thermal_resistance.py

Classical thermal-resistance relationships
used throughout veritherm.
"""

import numpy as np


def plane_wall_resistance(
    length,
    conductivity,
    area,
):
    """
    Plane-wall conduction resistance.

    Units
    -----
    K/W
    """

    return (
        length
        /
        (
            conductivity
            * area
        )
    )


def cylinder_resistance(
    inner_radius,
    outer_radius,
    conductivity,
    length,
):
    """
    Hollow-cylinder resistance.

    Units
    -----
    K/W
    """

    return (
        np.log(
            outer_radius / inner_radius
        )
        /
        (
            2.0
            * np.pi
            * conductivity
            * length
        )
    )


def sphere_resistance(
    inner_radius,
    outer_radius,
    conductivity,
):
    """
    Spherical resistance.

    Units
    -----
    K/W
    """

    return (
        (
            1.0 / inner_radius
            -
            1.0 / outer_radius
        )
        /
        (
            4.0
            * np.pi
            * conductivity
        )
    )