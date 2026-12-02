# Numerical Methods

## Purpose

This document defines the numerical methods implemented within VeriTherm.

The objective is not simply to produce numerical solutions.

The objective is to produce numerical solutions whose behaviour, limitations and accuracy are understood.

Numerical methods are therefore treated as engineering tools rather than mathematical black boxes.

---

## Engineering Philosophy

Analytical solutions provide exact answers.

However, most engineering problems cannot be solved analytically.

Numerical methods allow engineers to address:

- Complex geometries
- Transient systems
- Nonlinear problems
- Internal heat generation
- Coupled thermal systems

VeriTherm therefore follows:

```text
Physics
     ↓
Discretisation
     ↓
Numerical Solution
     ↓
Verification
     ↓
Engineering Confidence
```

Numerical implementation without verification has limited engineering value.

---

## Governing Equation

One-dimensional transient conduction:

```text
∂T/∂t = α ∂²T/∂x²
```

where:

```text
α = k / (ρ cp)
```

is thermal diffusivity.

---

## Notation

| Symbol | Description |
|----------|----------|
| x | Spatial position |
| t | Time |
| Δx | Spatial step size |
| Δt | Time step |
| i | Spatial node |
| n | Time level |
| α | Thermal diffusivity |
| Fo | Fourier number |

---

## Spatial Discretisation

VeriTherm v0.1 uses finite-difference methods.

Second spatial derivative:

```text
∂²T/∂x² ≈ (Ti+1 − 2Ti + Ti−1) / Δx²
```

This approximation is second-order accurate in space.

---

## Temporal Discretisation

The transient term:

```text
∂T/∂t
```

may be discretised using different schemes.

Implemented methods:

- Explicit
- Implicit
- Crank-Nicolson

These methods illustrate trade-offs between:

- Stability
- Accuracy
- Computational Cost

---

## Explicit Finite Difference

### Update Equation

```text
Ti(n+1)

=
Ti(n)

+

Fo [Ti+1(n) − 2Ti(n) + Ti−1(n)]
```

where:

```text
Fo = αΔt / Δx²
```

### Advantages

- Simple implementation
- Low computational cost
- Physically intuitive

### Limitations

Conditionally stable.

Requires:

```text
Fo ≤ 0.5
```

for 1D conduction.

### Engineering Interpretation

Useful when:

- Computational resources are limited
- Simulation times are short
- Educational transparency is important

---

## Implicit Finite Difference

### Governing Form

```text
−Fo Ti−1(n+1)

+

(1+2Fo) Ti(n+1)

−

Fo Ti+1(n+1)

=

Ti(n)
```

### Advantages

- Unconditionally stable
- Larger time steps
- Robust behaviour

### Limitations

- Matrix solution required
- Higher computational cost

### Engineering Interpretation

Useful when:

- Long simulations are required
- Stability is critical
- Rapid engineering studies are needed

---

## Crank-Nicolson Method

Crank-Nicolson averages the explicit and implicit formulations.

### Advantages

- Second-order accurate in time
- Excellent stability
- Reduced numerical diffusion

### Limitations

- Matrix solution required
- More complex implementation

### Engineering Interpretation

Often represents the best compromise between:

- Accuracy
- Stability
- Computational effort

---

## Coordinate Systems

Future releases may include:

### Cylindrical Coordinates

```text
(1/r) ∂/∂r ( r ∂T/∂r )
```

### Spherical Coordinates

```text
(1/r²) ∂/∂r ( r² ∂T/∂r )
```

These require additional discretisation considerations.

---

## Stability

Numerical stability determines whether errors grow or decay.

Version 0.1 includes:

- Explicit stability checks
- Time-step monitoring
- Benchmark comparison

to ensure stable numerical behaviour.

---

## Numerical Accuracy

Two primary error sources exist.

### Spatial Error

Controlled through:

```text
Δx
```

selection.

### Temporal Error

Controlled through:

```text
Δt
```

selection.

---

## Relationship to Verification

Numerical solutions should never be accepted solely because they execute successfully.

Agreement should be demonstrated through:

- Analytical comparison
- Convergence studies
- Conservation checks

Verification therefore forms a mandatory companion to all numerical methods.

---

## Supported Applications

Current:

- Plane Wall Conduction
- Transient Conduction
- BTMS Examples
- Aero Thermal Examples

Future:

- Cooling Systems
- Heat Generation Problems
- Multiphysics Applications

---

## Future Scope

Future releases may incorporate:

- Finite Volume Methods
- Adaptive Meshing
- Nonlinear Materials
- Multidimensional Conduction
- Coupled Thermal-Fluid Systems

All future methods will remain subject to VeriTherm verification requirements.

---

## Key Takeaway

Numerical methods approximate physical reality.

The purpose of VeriTherm is not merely to perform approximation.

The purpose is to quantify, understand and verify approximation error so that engineering decisions can be made with confidence.