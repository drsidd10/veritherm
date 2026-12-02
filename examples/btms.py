"""
Battery Thermal Management System Example

Purpose
-------
Demonstrate a simplified thermal assessment
of a lithium-ion battery cell using
first-principles heat-transfer methods.

The example illustrates:

- heat generation
- thermal resistance network behaviour
- temperature rise prediction
- engineering interpretation

Version 0.1 Scope
-----------------

This is a thermal model only.

The example does NOT include:

- electrochemistry
- ageing
- thermal runaway
- cell balancing
- degradation modelling
"""

from veritherm.analytical.thermal_resistance import (
    plane_wall_resistance,
)


def main():

    print("\nveritherm")
    print("Battery Thermal Management Example")
    print("-" * 50)

    # -----------------------------------------
    # Cell Inputs
    # -----------------------------------------

    current = 100.0  # A

    internal_resistance = 0.002  # ohm

    ambient_temperature = 25.0  # °C

    # -----------------------------------------
    # Heat Generation
    # -----------------------------------------

    heat_generation = (
        current**2
        * internal_resistance
    )

    # -----------------------------------------
    # Cooling Path
    # -----------------------------------------

    thickness = 0.003

    conductivity = 1.5

    area = 0.01

    thermal_resistance = (
        plane_wall_resistance(
            length=thickness,
            conductivity=conductivity,
            area=area,
        )
    )

    # -----------------------------------------
    # Temperature Rise
    # -----------------------------------------

    temperature_rise = (
        heat_generation
        * thermal_resistance
    )

    cell_temperature = (
        ambient_temperature
        + temperature_rise
    )

    # -----------------------------------------
    # Results
    # -----------------------------------------

    print(
        f"Current               : "
        f"{current:.1f} A"
    )

    print(
        f"Internal Resistance   : "
        f"{internal_resistance:.4f} Ω"
    )

    print(
        f"Heat Generation       : "
        f"{heat_generation:.2f} W"
    )

    print(
        f"Thermal Resistance    : "
        f"{thermal_resistance:.4f} K/W"
    )

    print(
        f"Temperature Rise      : "
        f"{temperature_rise:.2f} °C"
    )

    print(
        f"Cell Temperature      : "
        f"{cell_temperature:.2f} °C"
    )

    print()

    print(
        "Engineering Interpretation"
    )

    if cell_temperature < 40:

        print(
            "Temperature within "
            "typical operating range."
        )

    elif cell_temperature < 60:

        print(
            "Elevated temperature. "
            "Additional cooling may "
            "be beneficial."
        )

    else:

        print(
            "Temperature exceeds "
            "typical battery operating "
            "targets. Cooling system "
            "review recommended."
        )

    print()

    print(
        "Model Limitations"
    )

    print(
        "- Lumped thermal resistance"
    )

    print(
        "- Constant properties"
    )

    print(
        "- No electrochemistry"
    )

    print(
        "- No ageing effects"
    )

    print(
        "- No thermal runaway"
    )


if __name__ == "__main__":

    main()
