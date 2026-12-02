"""
benchmark_cylinder.py

veritherm benchmark 002

Cylinder Conduction
"""

import numpy as np

from veritherm.analytical.cylinder import (
    cylinder_temperature,
)

from veritherm.verification.benchmark_runner import (
    BenchmarkRunner,
)


def run():

    radius = np.linspace(
        0.05,
        0.10,
        100,
    )

    reference = cylinder_temperature(
        radius=radius,
        inner_radius=0.05,
        outer_radius=0.10,
        inner_temperature=100,
        outer_temperature=0,
    )

    benchmark_solution = (
        cylinder_temperature(
            radius=radius,
            inner_radius=0.05,
            outer_radius=0.10,
            inner_temperature=100,
            outer_temperature=0,
        )
    )

    runner = BenchmarkRunner()

    runner.run(
        name="Cylinder Conduction",
        reference_solution=reference,
        numerical_solution=benchmark_solution,
    )

    runner.print_report()


if __name__ == "__main__":

    run()