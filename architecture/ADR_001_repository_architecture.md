# ADR-001: Repository Architecture

## Status

Accepted

---

## Context

VeriTherm aims to provide a transparent engineering verification framework rather than a collection of disconnected thermal-analysis scripts.

Many engineering repositories become difficult to maintain due to:

- Duplicated logic
- Unclear structure
- Hidden dependencies
- Mixed responsibilities
- Weak traceability

A structured repository architecture is therefore required from the outset.

---

## Decision

VeriTherm adopts a layered engineering architecture.

```text
Requirements
      ↓
Architecture
      ↓
Implementation
      ↓
Verification
      ↓
Examples
      ↓
Engineering Evidence
```

Repository structure:

```text
requirements/
architecture/
risk/
reviews/
docs/

src/
tests/
benchmarks/
notebooks/
```

---

## Rationale

The structure mirrors a typical engineering programme lifecycle.

The repository should communicate:

- Engineering intent
- Implementation
- Verification
- Governance

rather than only source code.

This improves:

- Maintainability
- Traceability
- Readability
- Onboarding

---

## Consequences

### Positive

✅ Clear separation of responsibilities

✅ Easier future expansion

✅ Strong traceability

✅ Educational value

✅ Portfolio value

### Negative

❌ More documentation required

❌ Greater initial setup effort

---

## Alternatives Considered

### Single-Script Repository

Rejected.

Insufficient scalability.

### Notebook-Only Repository

Rejected.

Poor maintainability and weak traceability.

### Code-First Structure

Rejected.

Does not align with the VeriTherm verification philosophy.

---

## Alignment with Vision

This architecture supports:

```text
Requirements
      ↓
Evidence
```

which forms the foundation of VeriTherm.