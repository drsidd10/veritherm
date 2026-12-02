"""
boundary_conditions.py

Boundary condition framework
for VeriTherm.

Supported Types
---------------

Type I :
    Dirichlet

Type II :
    Neumann

Type III :
    Robin

Future:
    Radiation
    Contact Resistance
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class BoundaryCondition:
    """
    Base boundary-condition class.
    """

    boundary_type: str


# -----------------------------------------------------
# Dirichlet
# -----------------------------------------------------

@dataclass(frozen=True)
class DirichletBC(BoundaryCondition):
    """
    Prescribed temperature.
    """

    temperature: float

    def __init__(self, temperature: float):

        object.__setattr__(
            self,
            "boundary_type",
            "Dirichlet",
        )

        object.__setattr__(
            self,
            "temperature",
            temperature,
        )


# -----------------------------------------------------
# Neumann
# -----------------------------------------------------

@dataclass(frozen=True)
class NeumannBC(BoundaryCondition):
    """
    Prescribed heat flux.

    Units:
        W/m²
    """

    heat_flux: float

    def __init__(self, heat_flux: float):

        object.__setattr__(
            self,
            "boundary_type",
            "Neumann",
        )

        object.__setattr__(
            self,
            "heat_flux",
            heat_flux,
        )


# -----------------------------------------------------
# Robin
# -----------------------------------------------------

@dataclass(frozen=True)
class RobinBC(BoundaryCondition):
    """
    Convective boundary.

    q'' = h(Ts - T∞)
    """

    heat_transfer_coefficient: float
    ambient_temperature: float

    def __init__(
        self,
        heat_transfer_coefficient: float,
        ambient_temperature: float,
    ):

        object.__setattr__(
            self,
            "boundary_type",
            "Robin",
        )

        object.__setattr__(
            self,
            "heat_transfer_coefficient",
            heat_transfer_coefficient,
        )

        object.__setattr__(
            self,
            "ambient_temperature",
            ambient_temperature,
        )