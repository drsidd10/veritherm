"""
benchmark_transient.py

veritherm Benchmark 004

Transient Conduction

Verification of Explicit Solver
against steady-state analytical
solution.
"""

import numpy as np

from veritherm.finite_difference.explicit import (
    Explicit1D,
)

from veritherm.analytical.plane_wall import (
    plane_wall_temperature,
)

from veritherm.verification.benchmark_runner import (
    BenchmarkRunner,
)


def run():

    length = 0.1

    nodes = 51

    x = np.linspace(
        0,
        length,
        nodes,
    )

    analytical = (
        plane_wall_temperature(
            x=x,
            length=length,
            t_left=100.0,
            t_right=0.0,
        )
    )

    solver = Explicit1D(
        length=length,
        nodes=nodes,
        thermal_diffusivity=1e-5,
        dt=0.01,
    )

    history = solver.solve(
        initial_temperature=20,
        left_temperature=100,
        right_temperature=0,
        total_time=500,
    )

    numerical = history[-1]

    runner = BenchmarkRunner(
        tolerance=0.05
    )

    runner.run(
        name="Transient Explicit",
        reference_solution=analytical,
        numerical_solution=numerical,
    )

    runner.print_report()


if __name__ == "__main__":

    run()