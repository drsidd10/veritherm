# Boundary Conditions

## Purpose

A governing equation alone does not define a unique solution.

Boundary conditions provide the physical constraints required to obtain meaningful engineering solutions.

Within VeriTherm, boundary conditions represent the interface between a mathematical model and a physical system.

---

## Engineering Philosophy

Boundary conditions are frequently one of the largest sources of modelling error.

An accurate governing equation combined with an unrealistic boundary condition will still produce an unrealistic result.

VeriTherm therefore treats boundary-condition selection as an engineering decision requiring justification and documentation.

Every example should clearly state:

- Boundary-condition type
- Physical interpretation
- Assumptions
- Limitations

---

## Mathematical Framework

For a one-dimensional domain:

```text
0 ≤ x ≤ L
```

a second-order governing equation typically requires two boundary conditions.

These conditions define behaviour at:

```text
x = 0
```

and

```text
x = L
```

---

## Boundary Condition Classification

VeriTherm supports three primary classes of boundary conditions.

---

## Type I: Dirichlet Boundary Condition

### Prescribed Temperature

Temperature is specified directly.

```text
T = Tb
```

where:

```text
Tb = known boundary temperature
```

### Physical Interpretation

Examples:

- Controlled hot plate
- Thermostat-controlled surface
- Ideal thermal reservoir

### Engineering Meaning

Boundary temperature remains fixed regardless of heat-transfer rate.

This is the most common analytical benchmark condition.

### Repository Usage

Used extensively in:

- Plane Wall Conduction
- Cylindrical Conduction
- Spherical Conduction
- Verification Benchmarks

---

## Type II: Neumann Boundary Condition

### Prescribed Heat Flux

Heat flux is specified directly.

```text
−k (∂T/∂n) = q''
```

### Physical Interpretation

Examples:

- Electrical heating
- Known thermal loading
- Laser heating
- Aerodynamic heating

### Special Case: Adiabatic Surface

If:

```text
q'' = 0
```

then:

```text
∂T/∂n = 0
```

No heat transfer occurs through the boundary.

### Engineering Meaning

Energy transfer is controlled while temperature is allowed to vary.

---

## Type III: Robin Boundary Condition

### Convective Boundary

Convection links surface temperature to ambient temperature.

Newton's Law of Cooling:

```text
−k (∂T/∂n) = h (Ts − T∞)
```

### Parameters

| Symbol | Description |
|----------|----------|
| h | Convective heat-transfer coefficient |
| Ts | Surface temperature |
| T∞ | Ambient temperature |

### Physical Interpretation

Examples:

- Air cooling
- Liquid cooling
- Battery cold plates
- Electronics cooling
- Fan-assisted thermal management

### Engineering Meaning

Surface temperature is unknown.

Heat transfer depends upon interaction with the surrounding environment.

---

## Coordinate-System Considerations

Boundary-condition implementation depends on geometry.

### Cartesian Coordinates

Plane wall boundaries:

```text
x = 0
x = L
```

### Cylindrical Coordinates

Boundaries:

```text
r = ri
r = ro
```

### Spherical Coordinates

Boundaries:

```text
r = ri
r = ro
```

---

## Common VeriTherm Configurations

### Plane Wall

#### Dirichlet-Dirichlet

```text
T1 ─────────── T2
```

#### Dirichlet-Adiabatic

```text
T1 ─────────── q = 0
```

#### Dirichlet-Convection

```text
T1 ─────────── h, T∞
```

---

## Repository Assumptions

Version 0.1 typically assumes:

- Ideal boundary enforcement
- Uniform boundary conditions
- Constant convection coefficient
- Negligible radiation effects
- No thermal contact resistance

These assumptions simplify analytical verification and benchmark assessment.

---

## Engineering Interpretation

Boundary conditions often dominate model behaviour.

Typical engineering questions include:

| Boundary Type | Engineering Question |
|--------------|---------------------|
| Dirichlet | What temperature is achieved? |
| Neumann | What thermal load is applied? |
| Robin | How effective is cooling? |

Engineers should therefore treat boundary conditions as physical modelling decisions rather than mathematical inputs.

---

## Relationship to Repository Models

Boundary conditions directly support:

- Plane Wall Models
- Cylindrical Models
- Spherical Models
- Transient Conduction Solvers

and future:

- BTMS Cooling Systems
- Thermal Management Networks
- Aero Thermal Applications
- Heat Generation Problems

---

## Future Scope

Future releases may introduce:

- Radiation boundaries
- Mixed boundary conditions
- Temperature-dependent convection
- Thermal-contact resistance
- Conjugate heat-transfer interfaces

These capabilities will build upon the framework established here.

---

## Key Takeaway

Boundary conditions transform governing equations into engineering problems.

Correct boundary-condition selection is often as important as selecting the governing equation itself.

Every VeriTherm example should therefore explicitly document:

- Boundary-condition type
- Physical meaning
- Associated assumptions
- Engineering implications
