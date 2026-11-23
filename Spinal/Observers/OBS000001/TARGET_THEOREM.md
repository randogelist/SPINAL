# Exact target theorem — witnessed regular non-time-analytic NSE shear on T³

Status: `TARGET_DEFINED_A_TIERABLE`  
Compilation status: `NOT_RUN`  
A-tier status: `NONE`

## T³ model

The pinned Methlib source represents

```text
T³ = ℝ³ / ℤ³
```

by fields on

```lean
RSpace = Fin 3 → ℝ
```

that are invariant under the three unit coordinate shifts. The target therefore uses:

```lean
initialPeriodic realAnalysis initial
vectorPeriodic realAnalysis velocity
pressurePeriodic realAnalysis pressure
```

rather than introducing a second quotient-space implementation that would need an additional descent bridge.

## Witness type

For each positive viscosity `ν`, the theorem produces a nonempty structure

```lean
T3RegularNonTimeAnalyticNSEWitness ν
```

carrying:

```text
initial datum
velocity
pressure
point witnessing nonanalyticity
component witnessing nonanalyticity
```

and proofs of:

```text
admissibility of the periodic datum
velocity periodicity
pressure periodicity
exact initial trace
joint C∞ velocity regularity on T³ × [0,∞)
joint C∞ pressure regularity on T³ × [0,∞)
incompressibility for every t > 0
unforced NSE momentum equation for every t > 0
failure of right-time analyticity at t = 0
```

The structure additionally pins the data to the canonical source construction:

```lean
initial              = CondFeffB.shearDatum
velocity             = CondFeffB.shearVelocity ν.val
pressure             = zeroPressure
nonanalyticPoint     = 0
nonanalyticComponent = 0
```

## Exact target proposition

```lean
def T3RegularNonTimeAnalyticUnforcedNSE : Prop :=
  ∀ ν : PositiveViscosity realAnalysis,
    Nonempty (T3RegularNonTimeAnalyticNSEWitness ν)
```

The eventual theorem declaration is:

```lean
theorem T3_REGULAR_NON_TIME_ANALYTIC_UNFORCED_NSE :
    T3RegularNonTimeAnalyticUnforcedNSE := by
  ...
```

## Why the PDE is stated only for positive time

The solution is required to be jointly `C∞` on the closed half-space, including `t = 0`, and to attain the initial datum there. The classical PDE is stated for `t > 0`, where the ordinary time derivative is unambiguous. The target does not impose the historical package's analytic top-order condition at the initial boundary.

## Smooth but nonanalytic

The target uses:

```lean
ContDiffOn ℝ ∞
```

for classical all-order smoothness. It separately asserts:

```lean
¬ AnalyticWithinAt ℝ
    (fun t => velocity nonanalyticPoint t nonanalyticComponent)
    (Set.Ici 0) 0
```

Therefore the theorem explicitly separates regularity from real analyticity.

## Source candidate

For every positive viscosity, the expected witness is the Fourier heat shear

```text
u₁(x,t) = Σ_{k≥1} exp(-k) exp(-4π² ν k² t) cos(2π k x₂)
u₂(x,t) = 0
u₃(x,t) = 0
p(x,t)  = 0
```

The exact static Lean candidate is in [`TARGET_THEOREM.lean.txt`](TARGET_THEOREM.lean.txt).
