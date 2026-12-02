"""
Plane Wall Example

Demonstrates:

- temperature profile
- heat flux
- thermal resistance
- engineering interpretation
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

    length = 0.10

    conductivity = 15.0

    area = 1.0

    t_hot = 100.0

    t_cold = 20.0

    x = np.linspace(
        0,
        length,
        101,
    )

    temperature = (
        plane_wall_temperature(
            x=x,
            length=length,
            t_left=t_hot,
            t_right=t_cold,
        )
    )

    heat_flux = (
        plane_wall_heat_flux(
            conductivity=conductivity,
            length=length,
            t_left=t_hot,
            t_right=t_cold,
        )
    )

    resistance = (
        plane_wall_resistance(
            length=length,
            conductivity=conductivity,
            area=area,
        )
    )

    print("\nveritherm")
    print("Plane Wall Example")
    print("-" * 40)

    print(
        f"Wall Thickness      : {length:.3f} m"
    )

    print(
        f"Conductivity        : {conductivity:.1f} W/mK"
    )

    print(
        f"Temperature Hot     : {t_hot:.1f} °C"
    )

    print(
        f"Temperature Cold    : {t_cold:.1f} °C"
    )

    print(
        f"Heat Flux           : "
        f"{heat_flux:.2f} W/m²"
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
        "Increasing wall thickness "
        "increases thermal resistance "
        "and reduces heat transfer."
    )

    print(
        "Increasing conductivity "
        "reduces thermal resistance "
        "and improves heat transfer."
    )

    print(
        "\nTemperature Profile Sample"
    )

    for i in [0, 25, 50, 75, 100]:

        print(
            f"x={x.3f} m : "
            f"{temperature.2f} °C"
        )


if __name__ == "__main__":

    main()