"""
Verification framework
for VeriTherm.
"""

from .norms import (
    l2_error,
    max_error,
)

from .convergence import (
    ConvergenceStudy,
)

from .energy_balance import (
    check_energy_balance,
)

from .benchmark_runner import (
    BenchmarkRunner,
)