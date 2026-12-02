"""
benchmark_runner.py

Central benchmark execution framework
for VeriTherm.
"""

from dataclasses import dataclass
from typing import Dict
from typing import Any

import numpy as np

from .norms import l2_error
from .norms import max_error


@dataclass
class BenchmarkResult:

    name: str

    l2_error_value: float

    max_error_value: float

    passed: bool

    tolerance: float


class BenchmarkRunner:

    def __init__(
        self,
        tolerance: float = 1e-6,
    ):

        self.tolerance = tolerance

        self.results = []

    def run(
        self,
        name: str,
        reference_solution: np.ndarray,
        numerical_solution: np.ndarray,
    ) -> BenchmarkResult:

        reference_solution = np.asarray(
            reference_solution
        )

        numerical_solution = np.asarray(
            numerical_solution
        )

        l2 = l2_error(
            numerical_solution,
            reference_solution,
        )

        maximum = max_error(
            numerical_solution,
            reference_solution,
        )

        passed = (
            l2 <= self.tolerance
        )

        result = BenchmarkResult(
            name=name,
            l2_error_value=float(l2),
            max_error_value=float(maximum),
            passed=bool(passed),
            tolerance=float(self.tolerance),
        )

        self.results.append(
            result
        )

        return result

    def summary(
        self,
    ) -> Dict[str, Any]:

        total = len(
            self.results
        )

        passed = sum(
            result.passed
            for result in self.results
        )

        failed = total - passed

        return {
            "total": total,
            "passed": passed,
            "failed": failed,
        }

    def print_report(self):

        print(
            "\nVeriTherm Benchmark Report"
        )

        print(
            "-" * 40
        )

        for result in self.results:

            status = (
                "PASS"
                if result.passed
                else "FAIL"
            )

            print(
                f"{result.name:<25}"
                f"{status:<8}"
                f"L2={result.l2_error_value:.4e} "
                f"Max={result.max_error_value:.4e}"
            )

        print(
            "-" * 40
        )

        summary = self.summary()

        print(
            f"Passed: {summary['passed']}"
        )

        print(
            f"Failed: {summary['failed']}"
        )