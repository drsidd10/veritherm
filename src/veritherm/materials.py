"""
materials.py

Material property definitions used throughout VeriTherm.

Repository Philosophy
---------------------

Material definitions should be:

- transparent
- traceable
- unit-consistent
- reusable

Version 0.1 supports constant thermophysical properties.

Future versions may include:

- temperature dependent properties
- tabulated properties
- battery materials
- composite materials
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Material:
    """
    Thermophysical material definition.

    Parameters
    ----------
    name : str
        Material name

    thermal_conductivity : float
        Thermal conductivity [W/m-K]

    density : float
        Density [kg/m³]

    specific_heat : float
        Specific heat capacity [J/kg-K]
    """

    name: str
    thermal_conductivity: float
    density: float
    specific_heat: float

    @property
    def thermal_diffusivity(self) -> float:
        """
        Calculate thermal diffusivity.

        Returns
        -------
        float

        α = k / (ρcp)

        Units:
            m²/s
        """

        return (
            self.thermal_conductivity
            / (self.density * self.specific_heat)
        )


# -----------------------------------------------------
# Generic Engineering Materials
# -----------------------------------------------------

ALUMINIUM_6061 = Material(
    name="Aluminium 6061",
    thermal_conductivity=167.0,
    density=2700.0,
    specific_heat=896.0,
)

COPPER = Material(
    name="Copper",
    thermal_conductivity=401.0,
    density=8960.0,
    specific_heat=385.0,
)

STAINLESS_STEEL_304 = Material(
    name="Stainless Steel 304",
    thermal_conductivity=16.2,
    density=8000.0,
    specific_heat=500.0,
)

# -----------------------------------------------------
# Future BTMS Materials
# -----------------------------------------------------

BATTERY_CELL_GENERIC = Material(
    name="Generic Lithium-Ion Cell",
    thermal_conductivity=1.5,
    density=2500.0,
    specific_heat=1000.0,
)

# -----------------------------------------------------
# Future Aero Materials
# -----------------------------------------------------

TITANIUM_ALLOY_GENERIC = Material(
    name="Generic Titanium Alloy",
    thermal_conductivity=7.0,
    density=4430.0,
    specific_heat=526.0,
)

# -----------------------------------------------------
# Material Registry
# -----------------------------------------------------

MATERIAL_DATABASE = {
    material.name: material
    for material in [
        ALUMINIUM_6061,
        COPPER,
        STAINLESS_STEEL_304,
        BATTERY_CELL_GENERIC,
        TITANIUM_ALLOY_GENERIC,
    ]
}


def get_material(name: str) -> Material:
    """
    Retrieve material from database.

    Parameters
    ----------
    name : str

    Returns
    -------
    Material
    """

    try:
        return MATERIAL_DATABASE[name]

    except KeyError as exc:
        raise ValueError(
            f"Material '{name}' not found."
        ) from exc