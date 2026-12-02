"""
convergence.py

Mesh convergence assessment utilities.
"""

from dataclasses import dataclass

import numpy as np

from .norms import l2_error


@dataclass
class ConvergenceResult:
    """
    Convergence study result.
    """

    nodes: int
    error: float


class ConvergenceStudy:
    """
    Store and analyse convergence results.
    """

    def __init__(self):
        self.results = []

    def add_result(
        self,
        nodes,
        numerical,
        analytical,
    ):
        error = l2_error(
            numerical,
            analytical,
        )

        self.results.append(
            ConvergenceResult(
                nodes=nodes,
                error=error,
            )
        )

    def errors(self):
        return np.array(
            [
                result.error
                for result in self.results
            ]
        )

    def mesh_sizes(self):
        return np.array(
            [
                result.nodes
                for result in self.results
            ]
        )

    def is_converging(self):

        errors = self.errors()

        if len(errors) < 2:
            return False

        return np.all(
            np.diff(errors) < 0
        )

    def observed_order(self):

        if len(self.results) < 3:
            return None

        e1 = self.results[-3].error
        e2 = self.results[-2].error

        n1 = self.results[-3].nodes
        n2 = self.results[-2].nodes

        h1 = 1.0 / n1
        h2 = 1.0 / n2

        return np.log(
            e1 / e2
        ) / np.log(
            h1 / h2
        )

    def summary(self):

        return {
            "converging":
                self.is_converging(),

            "latest_error":
                self.results[-1].error
                if self.results
                else None,

            "observed_order":
                self.observed_order(),
        }