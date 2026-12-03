# ADR-004: Testing Strategy

## Status

Accepted

---

## Context

Engineering software requires systematic testing.

Testing supports:

- Implementation quality
- Repository stability
- Verification repeatability
- Future maintainability

VeriTherm requires a structured testing framework from the outset.

---

## Decision

VeriTherm adopts a multi-layer testing strategy.

```text
Unit Tests
     ↓
Integration Tests
     ↓
Verification Tests
     ↓
Benchmark Tests
```

Each layer increases engineering confidence.

---

## Testing Layers

### Unit Testing

**Objective**

Verify individual functions.

Typical examples:

- Thermal resistance calculations
- Heat-flux calculations
- Error-metric calculations
- Stability assessments

---

### Integration Testing

**Objective**

Verify interaction between modules.

Typical examples:

```text
Boundary Conditions
        ↓
Numerical Solver
        ↓
Verification Utilities
```

Integration tests confirm that repository components work together correctly.

---

### Verification Testing

**Objective**

Compare numerical solutions against analytical references.

Typical examples:

- Plane Wall Conduction
- Cylindrical Conduction
- Spherical Conduction

Verification tests provide quantitative evidence of implementation correctness.

---

### Benchmark Testing

**Objective**

Assess performance using larger engineering examples.

Typical examples:

- Transient Conduction
- Battery Thermal Management Systems
- Power Electronics Cooling
- Aero Thermal Applications

Benchmark tests provide confidence beyond isolated unit-level behaviour.

---

## Test Coverage Philosophy

VeriTherm prioritises:

```text
Engineering Confidence
```

rather than:

```text
Coverage Percentage
```

Coverage metrics are useful.

Evidence is more useful.

The primary objective is demonstrating trustworthy engineering behaviour rather than achieving arbitrary coverage targets.

---

## Continuous Integration

Every repository update should trigger:

```text
pytest
```

through continuous integration workflows.

All tests should pass before release.

No release should be approved with known test failures.

---

## Consequences

### Positive

✅ Improved maintainability

✅ Higher reliability

✅ Reduced regression risk

✅ Better development discipline

✅ Improved confidence in future releases

### Negative

❌ Additional maintenance effort

❌ Longer development cycles

❌ Increased verification workload

---

## Alternatives Considered

### Manual Testing

Rejected.

Insufficient repeatability.

Dependent upon individual judgement.

---

### Example-Only Validation

Rejected.

Successful examples do not demonstrate implementation correctness.

---

## Release Criteria

Version 0.1 targets approximately:

```text
35–50 automated tests
```

covering:

- Unit Tests
- Integration Tests
- Verification Tests

Future releases may expand coverage as repository capabilities grow.

---

## Alignment with Vision

Testing provides objective evidence that VeriTherm behaves as intended.

Testing therefore supports the repository objective of trustworthy engineering analysis through evidence and verification.