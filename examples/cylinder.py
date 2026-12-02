"""
Cylinder Example

Demonstrates:

- radial temperature profile
- thermal resistance
- heat transfer rate

Industrial Context:

Pipes
Cooling channels
Battery cooling sleeves
Insulation systems
"""

import numpy as np

from veritherm.analytical.cylinder import (
    cylinder_temperature,
)

from veritherm.analytical.cylinder import (
    cylinder_heat_rate,
)

from veritherm.analytical.thermal_resistance import (
    cylinder_resistance,
)


def main():

    inner_radius = 0.05

    outer_radius = 0.10

    conductivity = 45.0

    length = 1.0

    inner_temperature = 150.0

    outer_temperature = 30.0

    radius = np.linspace(
        inner_radius,
        outer_radius,
        100,
    )

    temperature = (
        cylinder_temperature(
            radius=radius,
            inner_radius=inner_radius,
            outer_radius=outer_radius,
            inner_temperature=(
                inner_temperature
            ),
            outer_temperature=(
                outer_temperature
            ),
        )
    )

    resistance = (
        cylinder_resistance(
            inner_radius=inner_radius,
            outer_radius=outer_radius,
            conductivity=conductivity,
            length=length,
        )
    )

    heat_rate = (
        cylinder_heat_rate(
            conductivity=conductivity,
            length=length,
            inner_radius=inner_radius,
            outer_radius=outer_radius,
            inner_temperature=(
                inner_temperature
            ),
            outer_temperature=(
                outer_temperature
            ),
        )
    )

    print("\nveritherm")
    print("Cylinder Example")
    print("-" * 40)

    print(
        f"Inner Radius        : "
        f"{inner_radius:.3f} m"
    )

    print(
        f"Outer Radius        : "
        f"{outer_radius:.3f} m"
    )

    print(
        f"Conductivity        : "
        f"{conductivity:.1f} W/mK"
    )

    print(
        f"Heat Rate           : "
        f"{heat_rate:.2f} W"
    )

    print(
        f"Resistance          : "
        f"{resistance:.6f} K/W"
    )

    print()

    print(
        "Engineering Interpretation"
    )

    print(
        "The logarithmic temperature "
        "distribution is characteristic "
        "of radial conduction."
    )

    print(
        "Increasing insulation thickness "
        "increases thermal resistance."
    )

    print()

    print(
        "Temperature Sample"
    )

    for i in [0, 25, 50, 75, 99]:

        print(
            f"r={radius.4f} m : "
            f"{temperature.2f} °C"
        )


if __name__ == "__main__":

    main()