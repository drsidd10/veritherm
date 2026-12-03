# Contributing to VeriTherm

Thank you for your interest in contributing to VeriTherm.

VeriTherm is an engineering-focused repository intended to demonstrate good practice in thermal modelling, numerical methods, verification and systems-engineering governance.

---

## Guiding Principles

All contributions should support the repository philosophy:

**Derive it.**

**Solve it.**

**Verify it.**

**Explain it.**

Changes should improve:

- Technical correctness
- Transparency
- Verification evidence
- Engineering communication

---

## Contribution Areas

### Analytical Models

Examples:

- Heat-transfer solutions
- Thermal-resistance formulations
- Closed-form verification problems

### Numerical Methods

Examples:

- Finite-difference methods
- Stability improvements
- Verification studies

### Verification Framework

Examples:

- Error metrics
- Convergence analysis
- Benchmark development
- Validation workflows

### Engineering Applications

Examples:

- Battery thermal management
- Power electronics cooling
- Aerospace thermal systems
- Industrial thermal problems

### Documentation

Examples:

- Engineering explanations
- Notebooks
- Derivations
- Verification guidance

---

## Development Workflow

### 1. Fork the Repository

Create a personal fork of VeriTherm.

### 2. Create a Feature Branch

```bash
git checkout -b feature/my-feature
```

### 3. Implement Changes

Add or modify functionality.

### 4. Update Documentation

Documentation should be updated where necessary.

### 5. Add Tests

New functionality should include associated automated tests.

### 6. Execute Test Suite

```bash
pytest
```

### 7. Submit a Pull Request

Provide a clear summary of:

- Changes made
- Verification performed
- Documentation updated

---

## Code Standards

Contributions should:

- Follow PEP 8 guidance
- Use clear engineering terminology
- Include docstrings
- Avoid unnecessary complexity

Engineering assumptions should be explicitly documented.

---

## Verification Requirements

New computational capabilities should include:

- Automated tests
- Verification checks
- Supporting documentation

Features without verification evidence may not be accepted.

---

## Scope Control

Version 0.1 intentionally focuses on:

- Analytical Heat Transfer
- One-Dimensional Conduction
- Finite-Difference Methods
- Engineering Verification

Future contributions should align with the approved roadmap.

---

## Questions

For questions, suggestions or collaboration opportunities, please open an issue within the repository.

---

## Thank You

Thank you for helping improve VeriTherm.

Engineering confidence is built through:

```text
Requirements
      ↓
Implementation
      ↓
Verification
      ↓
Evidence
```

and every contribution helps strengthen that objective.