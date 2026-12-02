"""
Power Electronics Cold Plate Example

Purpose
-------
Demonstrate first-principles thermal
assessment of a power-electronics module
mounted to a liquid-cooled cold plate.

Representative Applications
---------------------------

- EV traction inverters
- SiC power modules
- Aircraft electrical power systems
- Grid converters
- Industrial drives

Repository Philosophy
---------------------

This example demonstrates:

Heat Generation
       ↓
Thermal Resistance Network
       ↓
Temperature Prediction
       ↓
Engineering Assessment

Version 0.1 Scope
-----------------

This is a thermal model only.

The example does NOT include:

- semiconductor physics
- switching losses
- gate-drive behaviour
- control systems
- electrothermal coupling
"""

from veritherm.analytical.thermal_resistance import (
    plane_wall_resistance,
)


def main():

    print("\nveritherm")
    print("Power Electronics Cold Plate Example")
    print("-" * 60)

    # -------------------------------------------------
    # Operating Conditions
    # -------------------------------------------------

    inverter_power = 150_000.0  # W

    efficiency = 0.98

    coolant_temperature = 25.0  # °C

    # -------------------------------------------------
    # Power Loss
    # -------------------------------------------------

    heat_generation = (
        inverter_power
        * (1.0 - efficiency)
    )

    # -------------------------------------------------
    # Cold Plate Model
    # -------------------------------------------------

    cold_plate_thickness = 0.005  # m

    cold_plate_conductivity = 167.0  # W/mK

    cold_plate_area = 0.02  # m²

    thermal_resistance = (
        plane_wall_resistance(
            length=cold_plate_thickness,
            conductivity=(
                cold_plate_conductivity
            ),
            area=cold_plate_area,
        )
    )

    # -------------------------------------------------
    # Junction Approximation
    # -------------------------------------------------

    temperature_rise = (
        heat_generation
        * thermal_resistance
    )

    module_temperature = (
        coolant_temperature
        + temperature_rise
    )

    # -------------------------------------------------
    # Results
    # -------------------------------------------------

    print(
        f"Power Level            : "
        f"{inverter_power/1000:.1f} kW"
    )

    print(
        f"Efficiency             : "
        f"{efficiency:.3f}"
    )

    print(
        f"Heat Generation        : "
        f"{heat_generation:.2f} W"
    )

    print(
        f"Cold Plate Resistance  : "
        f"{thermal_resistance:.6f} K/W"
    )

    print(
        f"Temperature Rise       : "
        f"{temperature_rise:.2f} °C"
    )

    print(
        f"Module Temperature     : "
        f"{module_temperature:.2f} °C"
    )

    print()

    # -------------------------------------------------
    # Engineering Interpretation
    # -------------------------------------------------

    print(
        "Engineering Interpretation"
    )

    print("-" * 60)

    if module_temperature < 60:

        status = "GREEN"

        message = (
            "Thermal performance "
            "within typical operating "
            "targets."
        )

    elif module_temperature < 90:

        status = "AMBER"

        message = (
            "Elevated temperatures. "
            "Cooling optimisation "
            "recommended."
        )

    else:

        status = "RED"

        message = (
            "Thermal limits may be "
            "approached. Cooling "
            "architecture review "
            "recommended."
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
        "- Increase cold-plate area"
    )

    print(
        "- Improve coolant flow"
    )

    print(
        "- Improve thermal interface "
        "materials"
    )

    print(
        "- Reduce semiconductor losses"
    )

    print()

    print(
        "Model Limitations"
    )

    print(
        "- One-dimensional conduction"
    )

    print(
        "- Lumped thermal resistance"
    )

    print(
        "- No semiconductor modelling"
    )

    print(
        "- No switching-loss model"
    )

    print(
        "- No transient operation"
    )

    print(
        "- No coolant flow analysis"
    )


if __name__ == "__main__":

    main()