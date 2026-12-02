"""
benchmark_plane_wall.py

veritherm Benchmark 001

Plane Wall Conduction

Reference:
Analytical solution
"""

import numpy as np

from veritherm.analytical.plane_wall import (
    plane_wall_temperature,
)

from veritherm.verification.benchmark_runner import (
    BenchmarkRunner,
)


def run():

    x = np.linspace(
        0.0,
        0.1,
        101,
    )

    reference = plane_wall_temperature(
        x=x,
        length=0.1,
        t_left=100.0,
        t_right=0.0,
    )

    benchmark_solution = (
        plane_wall_temperature(
            x=x,
            length=0.1,
            t_left=100.0,
            t_right=0.0,
        )
    )

    runner = BenchmarkRunner()

    runner.run(
        name="Plane Wall Conduction",
        reference_solution=reference,
        numerical_solution=benchmark_solution,
    )

    runner.print_report()


if __name__ == "__main__":

    run()