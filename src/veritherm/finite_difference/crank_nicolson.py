"""
crank_nicolson.py

Crank-Nicolson solver.

Second-order accurate in time.
"""

import numpy as np


class CrankNicolson1D:

    def __init__(
        self,
        length,
        nodes,
        thermal_diffusivity,
        dt,
    ):

        self.length = length

        self.nodes = nodes

        self.alpha = (
            thermal_diffusivity
        )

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

        steps = int(
            total_time / self.dt
        )

        temperature = np.full(
            self.nodes,
            initial_temperature,
            dtype=float,
        )

        temperature[0] = left_temperature

        temperature[-1] = (
            right_temperature
        )

        history = [temperature.copy()]

        n_internal = (
            self.nodes - 2
        )

        A = np.zeros(
            (n_internal, n_internal)
        )

        B = np.zeros(
            (n_internal, n_internal)
        )

        for i in range(
            n_internal
        ):

            A[i, i] = (
                1 + self.fo
            )

            B[i, i] = (
                1 - self.fo
            )

            if i > 0:

                A[i, i - 1] = (
                    -0.5 * self.fo
                )

                B[i, i - 1] = (
                    0.5 * self.fo
                )

            if i < (
                n_internal - 1
            ):

                A[i, i + 1] = (
                    -0.5 * self.fo
                )

                B[i, i + 1] = (
                    0.5 * self.fo
                )

        for _ in range(
            steps
        ):

            b = B @ temperature[
                1:-1
            ]

            b[0] += (
                self.fo
                * left_temperature
            )

            b[-1] += (
                self.fo
                * right_temperature
            )

            temperature[
                1:-1
            ] = np.linalg.solve(
                A,
                b,
            )

            history.append(
                temperature.copy()
            )

        return np.array(history)