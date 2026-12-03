# ADR-002: Solver Selection Strategy

## Status

Accepted

---

## Context

VeriTherm requires transient heat-transfer solvers.

Several numerical approaches were considered:

- Finite Difference Method (FDM)
- Finite Volume Method (FVM)
- Finite Element Method (FEM)
- Spectral Methods

Version 0.1 requires a solver framework that:

- Is transparent
- Supports analytical verification
- Minimises implementation complexity
- Provides educational value

---

## Decision

Version 0.1 adopts:

```text
Finite Difference Method (FDM)
```

as the primary numerical methodology.

Implemented solvers:

- Explicit
- Implicit
- Crank-Nicolson

---

## Rationale

Finite Difference provides:

✅ Direct connection to governing equations

✅ Transparent discretisation

✅ Strong educational value

✅ Straightforward verification

✅ Minimal dependencies

This aligns with the VeriTherm philosophy of engineering transparency.

---

## Consequences

### Positive

✅ Simple implementation

✅ Easy analytical comparison

✅ Strong teaching value

✅ Rapid development

### Negative

❌ Less flexible for complex geometries

❌ Limited suitability for future multidimensional problems

---

## Alternatives Considered

### Finite Volume Method

Advantages:

- Strong conservation properties
- Widely used in industry

Rejected because:

- Increased implementation complexity
- Unnecessary for Version 0.1 objectives

### Finite Element Method

Advantages:

- Excellent geometric flexibility

Rejected because:

- Reduced educational transparency
- Higher implementation complexity

---

## Future Extensions

Future releases may introduce:

- Finite Volume Methods
- Finite Element Methods

where appropriate.

---

## Alignment with Vision

Finite Difference supports the VeriTherm principle:

> Derive it. Solve it. Verify it. Explain it.

through direct mathematical traceability.