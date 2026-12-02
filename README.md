# VeriTherm

<p align="center">
  <strong>Derive it. Solve it. Verify it. Explain it.</strong>
</p>

<p align="center">
  Thermal analysis with engineering verification, qualification and requirements traceability.
</p>

---

<img width="2752" height="1536" alt="veritherm_v-model_gemini_generated_readme" src="https://github.com/user-attachments/assets/07c08348-05cf-4f39-8bfa-c106007d8d93" />

## Overview

VeriTherm is an engineering-first thermal analysis framework that combines:

- Analytical heat transfer
- Numerical methods
- Verification engineering
- Requirements traceability
- Qualification evidence

Unlike most educational thermal repositories that stop at producing results, VeriTherm focuses on producing results that engineers can **verify, reproduce and trust**.

---

## Table of Contents

- [Overview](#overview)
- [Why VeriTherm](#why-veritherm)
- [Core Capabilities](#core-capabilities)
- [Verification Philosophy](#verification-philosophy)
- [Engineering Applications](#engineering-applications)
- [Interactive Notebooks](#interactive-notebooks)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Repository Structure](#repository-structure)
- [Current Status](#current-status)
- [Roadmap](#roadmap)
- [License](#license)
- [Author](#author)

---

## Why VeriTherm

Most educational repositories follow:

```text
Equation
   ↓
Code
   ↓
Result
```

Real engineering organisations follow:

```text
Requirements
      ↓
Implementation
      ↓
Verification
      ↓
Evidence
      ↓
Qualification
```

VeriTherm demonstrates this engineering workflow while remaining grounded in classical heat-transfer theory.

---

## Core Capabilities

### Analytical Models

- Plane Wall Conduction
- Cylindrical Conduction
- Spherical Conduction

### Numerical Solvers

- Explicit Finite Difference
- Implicit Finite Difference
- Crank-Nicolson

### Verification Framework

- L2 Error Assessment
- Maximum Error Assessment
- Convergence Studies
- Energy Conservation Assessment
- Benchmark Comparison

### Engineering Governance

- System Requirements
- Derived Requirements
- Verification Matrix
- Architecture Decision Records (ADRs)
- Technical Risk Register
- Design Reviews
- Qualification Review

---

## Verification Philosophy

<img width="2752" height="1536" alt="veritherm_verification-graphic_gemini_generated_readme" src="https://github.com/user-attachments/assets/1ffa2392-098a-4aaa-b1d5-a3f42692278f" />

```text
Analytical Solution
        ↓
Error Assessment
        ↓
Convergence Study
        ↓
Benchmark Verification
        ↓
Qualification Evidence
```

### Benchmark Suite

```text
benchmark_plane_wall.py
benchmark_cylinder.py
benchmark_sphere.py
benchmark_transient.py
```

### Automated Testing

✅ 59 tests passed

---

## Engineering Applications

<img width="2752" height="1536" alt="veritherm_engineering_workflow_gemini_generated_readme" src="https://github.com/user-attachments/assets/41f34b33-b25c-4c05-910d-ac0d97d15e69" />

### Battery Thermal Management Systems (BTMS)

- Joule Heating
- Thermal Networks
- Temperature Prediction
- Sensitivity Analysis

### Power Electronics Cooling

- Power Loss Assessment
- Cold Plate Thermal Design
- Thermal Resistance Modelling
- Operating Envelope Assessment

### Aero Engine Fan Blade Assessment

- Thermal Gradient Evaluation
- Conductive Heat Transfer
- Sensitivity Analysis
- Qualification Evidence

---

## Interactive Notebooks

```text
01_plane_wall.ipynb
02_cylinder.ipynb
03_sphere.ipynb
06_btms.ipynb
07_power_electronics.ipynb
08_aero_fan_blade.ipynb
```

Each notebook includes:

- Engineering Context
- Governing Relationships
- Assumptions
- Verification Checks
- Sensitivity Studies
- Engineering Interpretation
- Qualification Statement

---

## Installation

Clone the repository:

```bash
git clone https://github.com/drsidd10/veritherm.git
```

Enter the repository:

```bash
cd veritherm
```

Install the package:

```bash
pip install -e .
```

Install development dependencies:

```bash
pip install -r requirements.txt
```

---

## Quick Start

```python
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
```

---

## Repository Structure

```text
VeriTherm
│
├── docs/
├── requirements/
├── architecture/
├── risk/
├── reviews/
│
├── src/
├── tests/
├── benchmarks/
├── notebooks/
└── releases/
```

---

## Current Status

| Capability | Status |
|-----------|----------|
| Analytical Models | ✅ |
| Numerical Solvers | ✅ |
| Verification Framework | ✅ |
| Engineering Applications | ✅ |
| Governance Framework | ✅ |
| Automated Testing | ✅ |
| Qualification Evidence | ✅ |

### Repository Metrics

| Metric | Value |
|----------|----------|
| Analytical Models | 3 |
| Numerical Solvers | 3 |
| Engineering Applications | 3 |
| Verification Utilities | 4 |
| Benchmarks | 4 |
| Automated Tests | 59 |
| Engineering Notebooks | 6 |

---

## Roadmap

Future capability areas may include:

- Two-Dimensional Conduction
- Finite Volume Methods
- Experimental Validation
- Thermal Resistance Networks
- Reduced Order Models
- Physics-Informed Machine Learning
- Physical AI Integration

All future developments remain subject to the VeriTherm verification philosophy.

---

## License

MIT License

See `LICENSE` for details.

---

## Author

**Siddharth Kulkarni, PhD, MBA, CEng MIMechE**

Engineering • Thermal Management • Systems Integration

Warwick, United Kingdom

LinkedIn:

<https://www.linkedin.com/in/drsidd10/>

---

> Engineering is not the production of results.
>
> Engineering is the production of results that can be explained, verified and trusted.
