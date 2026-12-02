# Validation Methodology

## Purpose

This document defines the validation philosophy adopted throughout VeriTherm.

Validation represents the highest level of technical confidence that can be achieved within an engineering model.

While verification demonstrates that the mathematical problem has been solved correctly, validation seeks to establish that a model adequately represents physical reality.

VeriTherm deliberately treats verification and validation as separate engineering activities.

---

## Engineering Philosophy

VeriTherm adopts the principle:

> Verification builds trust in the mathematics.
>
> Validation builds trust in the engineering application.

The distinction is fundamental.

A model can be:

✅ Verified

while still being:

❌ Invalid

for a specific engineering application.

Engineering decisions require both.

---

## Validation vs Verification

### Verification

Answers:

> Was the governing equation implemented and solved correctly?

Typical activities:

- Analytical comparison
- Error norms
- Convergence studies
- Conservation checks

Verification is addressed in:

```text
verification_methodology.md
```

### Validation

Answers:

> Does the model adequately represent the physical system of interest?

Typical activities:

- Experimental comparison
- Benchmark comparison
- Published literature comparison
- Uncertainty assessment

---

## Validation Hierarchy

VeriTherm adopts a progressive validation framework.

```text
Verification Complete
        ↓
Reference Benchmark Comparison
        ↓
Published Literature Comparison
        ↓
Experimental Data Comparison
        ↓
Engineering Application Confidence
```

Validation confidence increases at each successive level.

---

## Level 1: Reference Benchmark Validation

Where recognised benchmark data exists:

```text
Reference Solution
       ↓
Model Prediction
       ↓
Comparison
```

Examples include:

- Textbook benchmark problems
- Published thermal examples
- Accepted industrial reference cases

---

## Level 2: Literature Validation

Comparison against peer-reviewed publications.

Typical validation metrics:

- Temperature distribution
- Heat flux
- Thermal resistance
- Transient response

Requirements:

- Traceable source
- Documented assumptions
- Comparable boundary conditions

---

## Level 3: Experimental Validation

Experimental comparison provides the highest confidence.

Validation data should include:

- Measurement method
- Uncertainty bounds
- Operating conditions
- Environmental assumptions

Examples:

### Battery Thermal Management Systems

- Cell temperature measurements
- Cooling-effectiveness measurements

### Aerospace Thermal Systems

- Surface temperature measurements
- Thermal-gradient measurements

---

## Validation Metrics

Validation performance should be quantified.

Visual agreement alone is insufficient.

### Maximum Error

e_max = max |T_model − T_reference|

### Root Mean Square Error (RMSE)

RMSE = √( Σ(e_i²) / n )

### Mean Absolute Error (MAE)

MAE = (1/n) Σ |e_i|

### Relative Error

% Error = ((Model − Reference) / Reference) × 100
---

## Applicability Assessment

Validation should always consider:

- Geometry
- Operating range
- Materials
- Environment
- Loading conditions

Agreement outside validated conditions shall not be assumed.

---

## Engineering Assumptions

Validation activities must acknowledge:

- Measurement uncertainty
- Material-property uncertainty
- Model simplifications
- Boundary-condition assumptions

All significant uncertainty sources should be documented.

---

## Validation Evidence Requirements

A VeriTherm validation package should contain:

✅ Validation Objective

✅ Model Definition

✅ Data Source

✅ Assumptions

✅ Error Assessment

✅ Results

✅ Conclusions

---

## Relationship to Governance

Validation evidence supports:

- Engineering Confidence
- Qualification Activities
- Design Reviews
- Application Approval

Validation does not replace engineering judgement.

---

## Future Scope

Future releases may introduce:

- Uncertainty propagation
- Statistical confidence assessment
- Model calibration studies
- Sensitivity analysis
- Probabilistic validation frameworks

---

## Key Takeaway

Verification demonstrates numerical correctness.

Validation demonstrates engineering relevance.

Both are required for credible engineering analysis.

VeriTherm treats validation as the final stage in building confidence within a model.