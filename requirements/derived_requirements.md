# Derived Requirements

Repository: VeriTherm

Baseline Version: 0.1

Status: Approved

---

## Purpose

Derived requirements are generated from higher-level system requirements.

They define specific implementation deliverables required to satisfy the system baseline.

---

## Analytical Models

| ID | Derived From | Requirement |
|------|------|------|
| DR-TB-001 | SYS-TB-001 | Implement analytical plane-wall conduction. |
| DR-TB-002 | SYS-TB-001 | Implement analytical cylindrical conduction. |
| DR-TB-003 | SYS-TB-001 | Implement analytical spherical conduction. |

---

## Numerical Solvers

| ID | Derived From | Requirement |
|------|------|------|
| DR-TB-004 | SYS-TB-002 | Implement explicit finite-difference transient solver. |
| DR-TB-005 | SYS-TB-002 | Implement implicit finite-difference transient solver. |
| DR-TB-006 | SYS-TB-002 | Implement Crank-Nicolson transient solver. |

---

## Verification Framework

| ID | Derived From | Requirement |
|------|------|------|
| DR-TB-007 | SYS-TB-003 | Implement L₂ error calculation. |
| DR-TB-008 | SYS-TB-003 | Implement maximum error calculation. |
| DR-TB-009 | SYS-TB-003 | Implement convergence analysis. |
| DR-TB-010 | SYS-TB-003 | Implement energy-balance assessment. |

---

## Engineering Applications

### DR-TB-011

Derived From:

```text
SYS-TB-008
```

Requirement:

Implement a Battery Thermal Management System (BTMS) example demonstrating:

- Heat generation
- Thermal resistance behaviour
- Temperature prediction
- Engineering interpretation

---

### DR-TB-012

Derived From:

```text
SYS-TB-009
```

Requirement:

Implement a power-electronics thermal-management example demonstrating:

- Power-loss heat generation
- Thermal resistance pathways
- Temperature-rise prediction
- Thermal design assessment

Representative applications:

- Traction inverters
- Power converters
- SiC power modules
- Electrified aerospace power systems

---

### DR-TB-013

Derived From:

```text
SYS-TB-010
```

Requirement:

Implement an aero-engine fan-blade thermal example demonstrating:

- Thermal loading
- Temperature gradients
- Thermal resistance effects
- Engineering interpretation

---

## Governance

| ID | Derived From | Requirement |
|------|------|------|
| DR-TB-014 | SYS-TB-004 | Maintain verification matrix. |
| DR-TB-015 | SYS-TB-004 | Maintain architecture decision records. |
| DR-TB-016 | SYS-TB-004 | Maintain technical risk register. |

---

## Traceability

The derived-requirements hierarchy provides traceability between:

```text
System Requirement
        ↓
Derived Requirement
        ↓
Implementation
        ↓
Verification
        ↓
Evidence
```

---

## Approval Status

**Version 0.1 Baseline**

✅ Approved