Governing Equations
Purpose
This document defines the governing conservation equations that form the mathematical foundation of VeriTherm.

All analytical solutions, numerical methods, verification activities and engineering interpretations shall ultimately trace back to these governing equations.

VeriTherm follows a first-principles philosophy:

Physics
    ↓
Mathematics
    ↓
Numerics
    ↓
Verification
    ↓
Engineering Decisions
The governing equations therefore represent the highest level of technical authority within the repository.

Repository Philosophy
VeriTherm is founded on the principle that engineering confidence originates from physical understanding.

Numerical accuracy alone does not guarantee engineering validity.

Every model should answer:

Which conservation law is being applied?
What assumptions have been introduced?
What physical mechanisms have been neglected?
What is the intended range of applicability?
For this reason, every implementation within VeriTherm begins with the governing equations presented in this document.

Conservation of Energy
Heat transfer analysis originates from the First Law of Thermodynamics.

For a control volume:

\frac{dE}{dt}
=
\dot{Q}_{in}
-
\dot{Q}_{out}
+
\dot{Q}_{generation}
where:

Symbol	Description
E	Internal energy
$\dot{Q}$	Heat transfer rate
$\dot{Q}_{generation}$	Internal heat generation
The specific form of the heat equation depends upon:

geometry
material properties
dimensionality
boundary conditions
transient behaviour
General Heat Diffusion Equation
For isotropic conduction:

\rho c_p
\frac{
\partial T}{
\partial t}
=
\nabla 
\cdot
\left(
k
\nabla T
\right)
+
\dot{q}
where:

Symbol	Description	Units
T	Temperature	K
t	Time	s
ρ	Density	kg/m³
cp	Specific heat capacity	J/kgK
k	Thermal conductivity	W/mK
$\dot{q}$	Volumetric heat generation	W/m³
This is the master equation from which all models in VeriTherm are derived.

Coordinate Systems
VeriTherm supports three primary coordinate systems.

Cartesian Coordinates
Used for:

plane walls
slabs
one-dimensional conduction problems
Coordinate:

x
General form:

\rho c_p
\frac{
\partial T}{
\partial t}
=
k
\frac{
\partial^2 T}{
\partial x^2}
+
\dot{q}
Cylindrical Coordinates
Used for:

pipes
cooling channels
insulating layers
thermal sleeves
Coordinate:

r
General form:

\rho c_p
\frac{
\partial T}{
\partial t}
=
\frac{1}{r}
\frac{
\partial}{
\partial r}
\left(
kr
\frac{
\partial T}{
\partial r}
\right)
+
\dot{q}
Spherical Coordinates
Used for:

particle models
spherical vessels
lumped thermal approximations
Coordinate:

r
General form:

\rho c_p
\frac{
\partial T}{
\partial t}
=
\frac{1}{r^2}
\frac{
\partial}{
\partial r}
\left(
kr^2
\frac{
\partial T}{
\partial r}
\right)
+
\dot{q}
Steady-State Conduction
For steady-state systems:

\frac{
\partial T}{
\partial t}
= 0
The governing equation becomes:

\nabla 
\cdot
\left(
k
\nabla T
\right)
+
\dot{q}
=
0
This provides the basis for:

plane wall conduction
cylindrical conduction
spherical conduction
implemented within:

src/VeriTherm/analytical/
One-Dimensional Plane Wall Conduction
For:

constant thermal conductivity
no heat generation
steady-state operation
The equation becomes:

\frac{d^2 T}{dx^2}
=
0
Integrating twice:

T(x)
=
C_1x + C_2
Application of boundary conditions produces the standard linear temperature profile.

This forms the first benchmark solution within VeriTherm.

Fourier's Law
Heat flux is governed by:

q''
=
-k
\frac{dT}{dx}
This relationship is fundamental to all conduction models within the repository.

Thermal Resistance Concept
Combining Fourier's Law with geometric assumptions yields thermal resistance formulations.

Plane wall:

R_{cond}
=
\frac{L}{kA}
Cylinder:

R_{cond}
=
\frac{
\ln(r_o/r_i)}
{2
\pi kL}
Sphere:

R_{cond}
=
\frac{1}
{4
\pi k}
\left(
\frac{1}{r_i}
-
\frac{1}{r_o}
\right)
These equations form the basis of thermal network representations used later within BTMS examples.

Internal Heat Generation
Future repository versions introduce:

\dot{q}
\neq 0
Examples include:

battery heat generation
electrical losses
motor losses
actuator heating
This capability will be introduced in Version 0.2.

Material Property Assumptions
Version 0.1 assumes:

homogeneous materials
isotropic materials
constant thermal conductivity
constant density
constant heat capacity
Temperature-dependent properties are a planned extension.

Engineering Interpretation
The governing equations describe more than temperature.

They support engineering decisions related to:

cooling effectiveness
thermal protection
insulation design
component durability
thermal risk mitigation
Engineering interpretation therefore forms an integral component of VeriTherm.

Relationship to Repository Modules
The governing equations support:

Analytical Models
│
├── Plane Wall
├── Cylinder
└── Sphere
and

Finite Difference Solvers
│
├── Explicit
├── Implicit
└── Crank-Nicolson
along with future:

BTMS Models

Cooling Systems

Aerospace Thermal Systems

Heat Generation Problems
Future Scope
Future versions of VeriTherm may extend to:

temperature-dependent properties
multidimensional conduction
finite volume methods
conjugate heat transfer
coupled thermal-fluid systems
All future developments shall remain traceable to the governing equations defined in this document.

Key Takeaway
The governing equations provide the physical foundation for every capability within VeriTherm.

Every model, test, requirement and verification statement should ultimately trace back to the conservation of energy.