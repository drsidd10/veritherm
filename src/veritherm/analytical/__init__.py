"""
Analytical heat-transfer solutions.

These solutions provide:

- engineering reference cases
- verification benchmarks
- analytical validation targets

for numerical methods implemented elsewhere
within VeriTherm.
"""

from .plane_wall import (
    plane_wall_temperature,
    plane_wall_heat_flux,
)

from .cylinder import (
    cylinder_temperature,
    cylinder_heat_rate,
)

from .sphere import (
    sphere_temperature,
    sphere_heat_rate,
)