"""
explicit.py

Explicit finite-difference solver
for one-dimensional transient conduction.

Governing Equation
------------------

dT/dt = α d²T/dx²
"""

import numpy as np


class Explicit1D:
    """
    Explicit transient conduction solver.
    """

    def __init__(
        self,
        length,
        nodes,
        thermal_diffusivity,
        dt,
    ):
        self.length = length

        self.nodes = nodes

        self.alpha = thermal_diffusivity

        self.dt = dt

        self.dx = (
            length /
            (nodes - 1)
        )

        self.fo = (
            thermal_diffusivity
            * dt
            / self.dx**2
        )

        if self.fo > 0.5:
            raise ValueError(
                "Explicit scheme unstable: "
                f"Fo={self.fo:.3f} > 0.5"
            )

        self.x = np.linspace(
            0,
            length,
            nodes,
        )

    def solve(
        self,
        initial_temperature,
        left_temperature,
        right_temperature,
        total_time,
    ):
        """
        Solve transient conduction.
        """

        steps = int(
            total_time / self.dt
        )

        temperature = np.full(
            self.nodes,
            initial_temperature,
            dtype=float,
        )

        temperature[0] = left_temperature
        temperature[-1] = right_temperature

        history = [temperature.copy()]

        for _ in range(steps):

            new_temperature = (
                temperature.copy()
            )

            for i in range(
                1,
                self.nodes - 1,
            ):

                new_temperature[i] = (
                    temperature[i]
                    +
                    self.fo
                    * (
                        temperature[i + 1]
                        -
                        2.0 * temperature[i]
                        +
                        temperature[i - 1]
                    )
                )

            new_temperature[0] = (
                left_temperature
            )

            new_temperature[-1] = (
                right_temperature
            )

            temperature = (
                new_temperature
            )

            history.append(
                temperature.copy()
            )

        return np.array(history)