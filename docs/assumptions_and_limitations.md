# Assumptions and Limitations

## Purpose

Every engineering model relies on assumptions.

Assumptions enable simplification.

Simplification enables analysis.

However, every simplification introduces limitations.

VeriTherm documents assumptions explicitly so that model capabilities, boundaries and appropriate use remain transparent.

---

## Engineering Philosophy

A model should never be judged solely by what it includes.

It should also be judged by what it excludes.

Engineering transparency requires:

- Documented assumptions
- Known limitations
- Stated applicability

Users should be able to determine not only when a model is appropriate, but also when it should not be used.

---

## Material Assumptions

The majority of VeriTherm models assume:

### Homogeneous Materials

Material properties are spatially uniform.

\[
k = \text{constant}
\]

### Isotropic Materials

Material properties are independent of direction.

\[
k_x = k_y = k_z
\]

### Constant Properties

Version 0.1 assumes:

- Constant thermal conductivity
- Constant density
- Constant heat capacity

Temperature-dependent properties are currently outside scope.

---

## Geometric Assumptions

Depending on the governing model:

| Model | Assumption |
|---------|---------|
| Plane Wall | One-dimensional conduction |
| Cylinder | Radial conduction only |
| Sphere | Radial conduction only |

Three-dimensional effects are neglected.

---

## Boundary Condition Assumptions

Version 0.1 generally assumes:

- Ideal boundary enforcement
- Constant convection coefficients
- Uniform surface temperatures
- Negligible contact resistance

---

## Heat Transfer Assumptions

### Included

✅ Conduction

✅ Simplified Convection

### Excluded

❌ Radiation

❌ Phase Change

❌ Boiling

❌ Condensation

---

## Numerical Assumptions

Finite-difference implementations assume:

- Structured grids
- Uniform spacing
- Smooth temperature fields

Numerical performance may degrade outside these assumptions.

---

## Verification Assumptions

Verification studies assume:

- Analytical references are correct
- Benchmark definitions are appropriate
- Implementations follow governing equations

Verification cannot compensate for invalid physical assumptions.

---

## Application-Specific Limitations

### Battery Thermal Management Systems

Version 0.1 does not model:

- Cell chemistry
- Electrochemistry
- Ageing mechanisms
- Degradation processes
- Thermal runaway propagation

The examples focus exclusively on thermal behaviour.

### Aero Engine Fan Blade Assessment

Version 0.1 excludes:

- Fluid dynamics
- Rotating reference frames
- Thermomechanical stresses
- Creep
- Fatigue

Thermal assessment should therefore be considered one element of a broader engineering analysis.

---

## Engineering Risk Perspective

Every assumption introduces risk:

```text
Assumption
      ↓
Limitation
      ↓
Potential Error
      ↓
Engineering Risk
```

Understanding this relationship is an essential engineering responsibility.

---

## Future Scope

Potential future enhancements include:

- Temperature-dependent materials
- Anisotropic properties
- Multi-dimensional conduction
- Radiation modelling
- Internal heat generation
- Conjugate heat transfer

These developments will progressively reduce simplifying assumptions.

---

## Relationship to Governance

Assumptions support:

- Risk Register
- Verification Matrix
- Design Reviews
- Qualification Reviews

Assumptions should therefore be treated as controlled engineering artefacts.

---

## Key Takeaway

> Every model is wrong.
>
> Some models are useful.

The objective of VeriTherm is not to eliminate assumptions.

The objective is to ensure assumptions are understood, documented and managed appropriately.