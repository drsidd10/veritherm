VeriTherm
Derive it. Solve it. Verify it. Explain it.

PythonTestsLicenseEngineeringStatus

[INSERT IMAGE 1 – VERITHERM V-MODEL]

VeriTherm is an engineering-first thermal analysis framework that combines analytical heat transfer, numerical methods, verification methodology and systems-engineering governance within a single traceable workflow.

Unlike typical thermal-analysis repositories that stop at producing results, VeriTherm focuses on producing results that engineers can verify, reproduce and trust.

Table of Contents
Why VeriTherm?
Core Capabilities
Verification Philosophy
Engineering Applications
Interactive Notebooks
Installation
Quick Start
Current Status
Roadmap
Author
Why VeriTherm?
Most educational repositories follow:

Equation
   ↓
Code
   ↓
Result
Real engineering organisations operate differently:

Requirements
      ↓
Implementation
      ↓
Verification
      ↓
Evidence
      ↓
Qualification
VeriTherm demonstrates this engineering workflow while remaining grounded in classical heat-transfer theory.

Core Capabilities
Analytical Models
Plane Wall Conduction
Cylindrical Conduction
Spherical Conduction
Numerical Solvers
Explicit Finite Difference
Implicit Finite Difference
Crank-Nicolson
Verification Framework
L2 Error Assessment
Maximum Error Assessment
Convergence Studies
Energy Conservation
Benchmark Comparison
Engineering Governance
System Requirements
Derived Requirements
Verification Matrix
Architecture Decision Records
Technical Risk Register
Design Reviews
Qualification Review
Verification Philosophy
[INSERT IMAGE 2 – VERIFICATION FRAMEWORK]

Analytical Solution
        ↓
Error Assessment
        ↓
Convergence Study
        ↓
Benchmark Verification
        ↓
Qualification Evidence
Benchmark Suite
benchmark_plane_wall.py
benchmark_cylinder.py
benchmark_sphere.py
benchmark_transient.py
Automated Testing
59 Passed
covering analytical models, numerical solvers, verification utilities and integration workflows.

Engineering Applications
[INSERT IMAGE 3 – ENGINEERING WORKFLOW FRAMEWORK]

Battery Thermal Management Systems (BTMS)
Joule Heating
Thermal Networks
Temperature Prediction
Sensitivity Analysis
Power Electronics Cooling
Power Loss Assessment
Cold Plate Thermal Design
Thermal Resistance Modelling
Operating Envelope Assessment
Aero Engine Fan Blade Assessment
Thermal Gradient Evaluation
Conductive Heat Transfer
Sensitivity Analysis
Qualification Evidence
Interactive Notebooks
01_plane_wall.ipynb
02_cylinder.ipynb
03_sphere.ipynb
06_btms.ipynb
07_power_electronics.ipynb
08_aero_fan_blade.ipynb
Each notebook includes:

Engineering Context
Governing Relationships
Assumptions
Verification Checks
Sensitivity Studies
Engineering Interpretation
Qualification Statement
Installation
git clone https://github.com/drsidd10/veritherm.git

cd veritherm

pip install -e .

pip install -r requirements.txt
Quick Start
import numpy as np

from veritherm.analytical.plane_wall import (
    plane_wall_temperature,
)

x = np.linspace(
    0.0,
    0.1,
    100,
)

temperature = plane_wall_temperature(
    x=x,
    length=0.1,
    t_left=100.0,
    t_right=20.0,
)
Current Status
Capability	Status
Analytical Models	✅
Numerical Solvers	✅
Verification Framework	✅
Engineering Applications	✅
Governance Framework	✅
Automated Testing	✅
Qualification Evidence	✅
Repository Metrics
Metric	Value
Analytical Models	3
Numerical Solvers	3
Engineering Applications	3
Verification Utilities	4
Benchmarks	4
Automated Tests	59
Engineering Notebooks	6
Roadmap
Potential future capability areas:

Two-Dimensional Conduction
Finite Volume Methods
Experimental Validation
Thermal Resistance Networks
Reduced Order Models
Physics-Informed Machine Learning
Physical AI Integration
All future developments will remain subject to the VeriTherm verification philosophy.

License
MIT License

Author
Siddharth Kulkarni, PhD, MBA, CEng MIMechE

Engineering • Thermal Management • Systems Integration

Warwick, United Kingdom

LinkedIn:

https://www.linkedin.com/in/drsidd10/

Engineering is not the production of results.
Engineering is the production of results that can be explained, verified and trusted.