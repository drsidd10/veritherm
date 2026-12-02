"""
VeriTherm

Derive it.
Solve it.
Verify it.
Explain it.
"""

__version__ = "0.1.0"

from .materials import Material
from .boundary_conditions import (
    DirichletBC,
    NeumannBC,
    RobinBC,
)