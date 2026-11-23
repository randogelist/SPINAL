# OBS000001 observation

## Question

Can the Methlib periodic Fefferman-B obstruction be decomposed into a Spine whose primary endpoint is an explicit periodic Navier–Stokes shear that is classically regular on the closed time half-space but not real analytic in time at the initial boundary?

## Answer at B-tier

Yes. The source already provides the explicit datum, periodicity, initial trace, spatial derivative formulas, positive-time heat equation, Fourier moment growth, exact right-jet identity, analytic Cauchy bound, comparison argument, fixed-datum exclusion, and final Fefferman-B obstruction.

One substantial theorem is not exposed by name: all-order joint closed-half-space smoothness at the `∞` regularity level. It follows from the same Fourier-mode majorants and is proposed as an A-tierable bridge.

## Exact target now fixed

The primary endpoint is no longer an informal conjunction. It is the witnessed theorem:

```lean
def T3RegularNonTimeAnalyticUnforcedNSE : Prop :=
  ∀ ν : PositiveViscosity realAnalysis,
    Nonempty (T3RegularNonTimeAnalyticNSEWitness ν)
```

The witness carries:

```text
initial datum
velocity
pressure
nonanalytic point
nonanalytic component
periodicity and descent to T³
exact initial trace
joint C∞ velocity and pressure regularity on T³ × [0,∞)
positive-time incompressibility and unforced NSE momentum equation
failure of right-time analyticity at t=0
```

It is pinned to the canonical source data:

```lean
initial              = shearDatum
velocity             = shearVelocity ν.val
pressure             = zeroPressure
nonanalyticPoint     = 0
nonanalyticComponent = 0
```

The source-compatible Lean model of `T³ = ℝ³/ℤ³` is the periodic-cover model on `RSpace = Fin 3 → ℝ`, using `initialPeriodic`, `vectorPeriodic`, and `pressurePeriodic`.

Exact candidate: [`TARGET_THEOREM.lean.txt`](TARGET_THEOREM.lean.txt)  
Human statement: [`TARGET_THEOREM.md`](TARGET_THEOREM.md)

This fixes node `A5` and the exact target of bridge `E004 : A4 → A5`.

## Source facts

The source defines

```text
shearMode ν t y k
  = exp(-(k+1))
    exp(-(4π²ν(k+1)²)t)
    cos(2π(k+1)y)
```

and sums it into `shearProfile`, `shearVelocity`, and `shearDatum`.

Existing named declarations include:

```lean
CondFeffB.shearDatum_admissible
CondFeffB.shearVelocity_periodic
CondFeffB.shearVelocity_initial
CondFeffB.shearVelocity_continuousOn
CondFeffB.shearProfile_contDiff_two
CondFeffB.shearProfile_hasDerivAt_time
CondFeffB.abs_shearSlope_le
CondFeffB.abs_shearTraceJet_eq_moment
PeriodicShear.moment_no_factorial_bound
CondFeffB.shearTrace_not_analytic
CondFeffB.candidate_origin_eq_shear
CondFeffB.shearDatum_no_periodic_witness
CondFeffB.periodic_endpoint_obstruct
CondFeffB.COND_FEFF_B_OBSTRUCT
```

## Smooth versus analytic order

The source package's `smoothClosedHalfSpaceReal` is instantiated as `ContDiffOn ℝ ⊤`. In the relevant Mathlib order, `ContDiffOn ℝ ∞` expresses all finite differentiability orders, while the top order includes analyticity. This explains why a classically smooth heat trajectory can be excluded from the package at `t = 0` without being a singular solution.

The reconstruction does not redefine the historical root. It introduces a corrected classical-regularity endpoint alongside it.

## B-tier derivation of the new C∞ bridge

Fix a viscosity `ν > 0`, a component, and finite mixed derivative orders: time order `m` and spatial order `d` in the active `x₂` coordinate. Differentiating one mode multiplies it by at most

```text
(4π²ν)^m (2π)^d k^(2m+d).
```

On `t ≥ 0`, the heat factor has absolute value at most one. Hence the derivative is bounded by

```text
C(ν,m,d) k^(2m+d) exp(-k).
```

The series of these bounds is summable for every fixed `m,d`. The same bound works uniformly on the closed half-space. Termwise differentiation therefore supplies every finite mixed derivative and continuity of each derived series. Since the velocity has only one nonzero component and depends only on `x₂`, this yields

```lean
∀ i : Fin 3,
  ContDiffOn ℝ ∞
    (fun z : RSpace × ℝ => shearVelocity ν z.1 z.2 i)
    {z | 0 ≤ z.2}.
```

This argument establishes A-tierability but is not itself external compiler evidence.

## Nonanalyticity

At the spatial origin, the absolute order-`m` right derivative is

```text
(4π²ν)^m Σ_{k≥1} k^(2m) exp(-k).
```

Retaining the mode `k=m` gives growth faster than `C m! R^m` for every positive `C,R`. Any analytic right germ would provide such a bound. Hence the trace is not analytic at `t=0`.

## NSE structure

For positive time, the scalar profile satisfies the heat equation. The velocity points in the first coordinate and depends only on the second coordinate, so

```text
(u · ∇)u = 0,
div u = 0,
p = 0.
```

Thus the heat equation is exactly the unforced periodic Navier–Stokes equation for this shear. The initial trace and periodicity are already source-named.

## Route classification

- Ordered nodes: 9
- Proposed bridges: 8
- Primary target: `A5 = T3RegularNonTimeAnalyticUnforcedNSE`
- Hidden mathematical premises: 0
- First B-tier derivation obstruction: none
- New substantial Lean bridge: `E003`, joint `C∞` regularity
- Target-construction bridge: `E004`, canonical witness packaging
- Current status: `B_TIER_CLICK_CANDIDATE`
- A-tier status: none
