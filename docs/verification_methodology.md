# Verification Methodology

## Purpose

This document defines the verification philosophy and methodology adopted throughout VeriTherm.

Verification is one of the fundamental pillars of the repository.

Every model, solver and engineering example within VeriTherm should provide verification evidence.

No numerical result should be accepted without demonstrating verification.

---

## Engineering Philosophy

Engineering decisions should be supported by evidence rather than assumptions.

A model producing a numerical answer does not guarantee that the answer is correct.

VeriTherm therefore follows a structured verification process.

```text
Physics
     ↓
Implementation
     ↓
Verification
     ↓
Evidence
     ↓
Engineering Confidence
```

Verification is treated as an engineering deliverable.

---

## Verification vs Validation

### Verification

Answers:

> Was the mathematical model solved correctly?

Focus areas:

- Implementation correctness
- Numerical accuracy
- Solver behaviour

### Validation

Answers:

> Are we solving the correct physical problem?

Focus areas:

- Experimental agreement
- Physical realism
- Engineering applicability

Verification should be completed before validation begins.

---

## Verification Hierarchy

VeriTherm implements a layered verification framework.

```text
Analytical Comparison
        ↓
Error Quantification
        ↓
Convergence Assessment
        ↓
Conservation Checks
        ↓
Benchmark Problems
```

Each layer increases confidence in the numerical solution.

---

## Level 1: Analytical Verification

Where an analytical solution exists:

\[
T_{analytical}
\]

the numerical solution:

\[
T_{numerical}
\]

should be compared directly.

Examples:

- Plane Wall Conduction
- Cylindrical Conduction
- Spherical Conduction

These analytical solutions form the primary reference standards within Version 0.1.

---

## Level 2: Error Quantification

Visual agreement alone is insufficient.

Differences between analytical and numerical solutions should be quantified.

### Absolute Error

\[
e_i
=
T_{numerical}
-
T_{analytical}
\]

### Maximum Error

\[
e_{max}
=
\max
|e_i|
\]

Provides the worst-case deviation.

### Relative Error

\[
\frac{
e_i
}{
T_{analytical}
}
\]

Provides a normalised comparison.

---

## Level 3: Convergence Assessment

Reducing mesh size should reduce numerical error.

```text
Mesh Refinement
        ↓
Error Reduction
```

### Spatial Convergence

\[
\Delta x \rightarrow 0
\]

### Temporal Convergence

\[
\Delta t \rightarrow 0
\]

Expected behaviour:

Successive refinements should demonstrate decreasing error trends.

---

## Level 4: Energy Conservation

Heat-transfer models are derived from energy-conservation principles.

Numerical solutions should therefore satisfy:

\[
Energy_{in}
-
Energy_{out}
+
Generation
=
Accumulation
\]

Energy-balance checks form a standard component of VeriTherm verification.

---

## Level 5: Benchmark Suite

Benchmark problems provide confidence beyond direct analytical comparison.

Version 0.1 includes:

- Plane Wall Conduction
- Cylindrical Conduction
- Spherical Conduction
- Transient Conduction

These benchmark cases form the baseline verification library for future releases.

---

## Error Norms

### L₂ Norm

L₂ = √( Σ(Tn − Ta)² ) / √( Σ(Ta²) )

This is the primary repository verification metric.

Advantages:

- Robust
- Reproducible
- Easy to compare

### Maximum Norm

L∞ = max |Tn − Ta|

Provides worst-case solution error.

---

## Verification Evidence Requirements

Every capability should provide:

✅ Governing Equation

✅ Numerical Formulation

✅ Benchmark Definition

✅ Error Quantification

✅ Convergence Assessment

✅ Verification Statement

Without these elements, verification should be considered incomplete.

---

## Verification Workflow

```text
Define Benchmark
       ↓
Generate Numerical Solution
       ↓
Compare Against Reference
       ↓
Calculate Error Metrics
       ↓
Evaluate Convergence
       ↓
Assess Energy Balance
       ↓
Issue Verification Statement
```

---

## Engineering Interpretation

Verification does not prove that a model is useful.

Verification demonstrates that the implemented mathematics behaves as intended.

This distinction is critical in engineering.

Verification increases confidence in the model.

Engineering judgement determines whether a model should be applied.

---

## Relationship to Governance

Verification evidence supports:

- Requirements Compliance
- Verification Matrix
- Design Reviews
- Qualification Activities

and provides the technical evidence supporting engineering decisions.

---

## Future Scope

Future releases may include:

- Order-of-accuracy analysis
- Richardson extrapolation
- Uncertainty quantification
- Regression testing
- Automated qualification reporting

---

## Verification Statement Template

Every VeriTherm model should ultimately provide a statement similar to:

```text
Verification Result

Reference Solution: Available

Maximum Error: Calculated

L2 Error: Calculated

Energy Conservation: Satisfied

Verification Status: PASS
```

---

## Key Takeaway

Verification is not a software activity.

Verification is an engineering activity.

VeriTherm exists to demonstrate that trustworthy engineering models are built through evidence, traceability and verification rather than numerical output alone.