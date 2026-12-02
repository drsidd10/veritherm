"""
Sphere Example

Demonstrates:

- radial spherical conduction
- heat-transfer rate
- thermal resistance
- engineering interpretation

Example Applications
--------------------

- pressure vessels
- thermal insulation systems
- particle heating
- battery-cell approximations
- thermal storage systems
"""

import numpy as np

from veritherm.analytical.sphere import (
    sphere_temperature,
)

from veritherm.analytical.sphere import (
    sphere_heat_rate,
)

from veritherm.analytical.thermal_resistance import (
    sphere_resistance,
)


def main():

    inner_radius = 0.05

    outer_radius = 0.10

    conductivity = 12.0

    inner_temperature = 150.0

    outer_temperature = 40.0

    radius = np.linspace(
        inner_radius,
        outer_radius,
        100,
    )

    temperature = sphere_temperature(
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

    resistance = sphere_resistance(
        inner_radius=inner_radius,
        outer_radius=outer_radius,
        conductivity=conductivity,
    )

    heat_rate = sphere_heat_rate(
        conductivity=conductivity,
        inner_radius=inner_radius,
        outer_radius=outer_radius,
        inner_temperature=(
            inner_temperature
        ),
        outer_temperature=(
            outer_temperature
        ),
    )

    print("\nveritherm")
    print("Sphere Conduction Example")
    print("-" * 50)

    print(
        f"Inner Radius      : "
        f"{inner_radius:.3f} m"
    )

    print(
        f"Outer Radius      : "
        f"{outer_radius:.3f} m"
    )

    print(
        f"Conductivity      : "
        f"{conductivity:.1f} W/mK"
    )

    print(
        f"Temperature In    : "
        f"{inner_temperature:.1f} °C"
    )

    print(
        f"Temperature Out   : "
        f"{outer_temperature:.1f} °C"
    )

    print(
        f"Heat Rate         : "
        f"{heat_rate:.2f} W"
    )

    print(
        f"Resistance        : "
        f"{resistance:.6f} K/W"
    )

    print("\nEngineering Interpretation")

    print(
        "Spherical resistance decreases "
        "rapidly as radius increases due "
        "to increasing heat-transfer area."
    )

    print(
        "This behaviour differs from "
        "plane-wall and cylindrical "
        "conduction problems."
    )

    print(
        "The example demonstrates why "
        "geometry can strongly influence "
        "thermal performance."
    )

    print("\nSample Temperature Profile")

    sample_indices = [
        0,
        25,
        50,
        75,
        99,
    ]

    for idx in sample_indices:

        print(
            f"r={radius[idx]:.4f} m : "
            f"{temperature[idx]:.2f} °C"
        )


if __name__ == "__main__":

    main()