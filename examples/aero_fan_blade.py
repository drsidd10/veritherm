"""
Aero Engine Fan Blade Example

Purpose
-------
Demonstrate a first-principles thermal assessment
of an aero-engine fan blade subjected to thermal
loading.

Representative Applications
---------------------------

- Turbofan engines
- Propulsion systems
- Aerospace structures
- High-temperature rotating systems

Repository Philosophy
---------------------

Thermal Environment
         ↓
Heat Transfer
         ↓
Temperature Gradient
         ↓
Engineering Assessment

Version 0.1 Scope
-----------------

This example demonstrates thermal behaviour only.

The example does NOT include:

- CFD
- aerodynamic heating
- rotating reference frames
- structural stress
- fatigue
- creep
- aeroelastic effects
"""

import numpy as np

from veritherm.analytical.plane_wall import (
    plane_wall_temperature,
)

from veritherm.analytical.plane_wall import (
    plane_wall_heat_flux,
)

from veritherm.analytical.thermal_resistance import (
    plane_wall_resistance,
)


def main():

    print("\nveritherm")
    print("Aero Engine Fan Blade Thermal Example")
    print("-" * 60)

    # -------------------------------------------------
    # Simplified Blade Section
    # -------------------------------------------------

    blade_thickness = 0.008  # m

    blade_area = 0.05  # m²

    conductivity = 7.0  # W/mK
    # Generic titanium alloy

    root_temperature = 120.0  # °C

    tip_temperature = 60.0  # °C

    # -------------------------------------------------
    # Analytical Solution
    # -------------------------------------------------

    x = np.linspace(
        0.0,
        blade_thickness,
        101,
    )

    temperature_profile = (
        plane_wall_temperature(
            x=x,
            length=blade_thickness,
            t_left=root_temperature,
            t_right=tip_temperature,
        )
    )

    heat_flux = (
        plane_wall_heat_flux(
            conductivity=conductivity,
            length=blade_thickness,
            t_left=root_temperature,
            t_right=tip_temperature,
        )
    )

    thermal_resistance = (
        plane_wall_resistance(
            length=blade_thickness,
            conductivity=conductivity,
            area=blade_area,
        )
    )

    heat_rate = (
        abs(
            root_temperature
            - tip_temperature
        )
        / thermal_resistance
    )

    max_gradient = (
        abs(
            root_temperature
            - tip_temperature
        )
        /
        blade_thickness
    )

    # -------------------------------------------------
    # Results
    # -------------------------------------------------

    print(
        f"Blade Thickness        : "
        f"{blade_thickness:.4f} m"
    )

    print(
        f"Blade Area             : "
        f"{blade_area:.3f} m²"
    )

    print(
        f"Material Conductivity  : "
        f"{conductivity:.1f} W/mK"
    )

    print()

    print(
        f"Root Temperature       : "
        f"{root_temperature:.1f} °C"
    )

    print(
        f"Tip Temperature        : "
        f"{tip_temperature:.1f} °C"
    )

    print()

    print(
        f"Heat Flux              : "
        f"{heat_flux:.2f} W/m²"
    )

    print(
        f"Heat Rate              : "
        f"{heat_rate:.2f} W"
    )

    print(
        f"Thermal Resistance     : "
        f"{thermal_resistance:.6f} K/W"
    )

    print(
        f"Temperature Gradient   : "
        f"{max_gradient:.1f} °C/m"
    )

    print()

    # -------------------------------------------------
    # Engineering Interpretation
    # -------------------------------------------------

    print(
        "Engineering Interpretation"
    )

    print("-" * 60)

    if max_gradient < 10000:

        status = "GREEN"

        message = (
            "Modest thermal gradient. "
            "Low thermal-distortion risk."
        )

    elif max_gradient < 20000:

        status = "AMBER"

        message = (
            "Elevated thermal gradient. "
            "Further thermal assessment "
            "recommended."
        )

    else:

        status = "RED"

        message = (
            "Significant thermal gradient. "
            "Potential structural and "
            "durability concerns."
        )

    print(
        f"Assessment Status      : "
        f"{status}"
    )

    print(message)

    print()

    print(
        "Potential Engineering Actions"
    )

    print(
        "- Improve cooling effectiveness"
    )

    print(
        "- Reduce local heat loading"
    )

    print(
        "- Increase thermal conductivity"
    )

    print(
        "- Improve thermal uniformity"
    )

    print()

    print(
        "Representative Engineering Risks"
    )

    print(
        "- Thermal distortion"
    )

    print(
        "- Reduced efficiency"
    )

    print(
        "- Reduced durability margin"
    )

    print(
        "- Increased maintenance burden"
    )

    print()

    print(
        "Model Limitations"
    )

    print(
        "- One-dimensional conduction"
    )

    print(
        "- No aerodynamic modelling"
    )

    print(
        "- No structural analysis"
    )

    print(
        "- No fatigue assessment"
    )

    print(
        "- No CFD simulation"
    )

    print(
        "- No rotating-frame effects"
    )

    print()

    print(
        "Sample Temperature Profile"
    )

    sample_points = [
        0,
        25,
        50,
        75,
        100,
    ]

    for idx in sample_points:

        print(
            f"x={x[idx]:.4f} m : "
            f"{temperature_profile[idx]:.2f} °C"
        )


if __name__ == "__main__":

    main()