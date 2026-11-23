# Observer: regular but non-time-analytic periodic NSE shear

Branch: `observer/global/fefferman-b-regular-nontime-analytic`  
Observer: `OBS000001`  
Status: `B_TIER_CLICK_CANDIDATE`  
Verification status: **not Lean-verified on this branch**

This authenticated Observer reconstructs the explicit periodic Fourier heat shear from Methlib as a classical smooth-but-nonanalytic initial-time example and then extends the route to the existing Fefferman-B package obstruction.

## Source pin

```text
randogelist/Methlib
revision 4813604a46179c745b82f51bee51a186e9f4cc2d
NSE_ABCD_UNCONDITIONAL_IMPLICATION/v0_25_0/Fefferman_B_D_ostruct
```

The source root is:

```lean
CondFeffB.COND_FEFF_B_OBSTRUCT :
  ¬ Fefferman.B Fefferman.ConcreteReal.realAnalysis
```

This is periodic case **B**, not whole-space case A.

## Central distinction

The source realization sets its package smoothness field to:

```lean
ContDiffOn ℝ ⊤
```

In the source-compatible Mathlib differentiability-order type, the all-order smooth level is written `∞`, while the top order carries the analytic side condition. The reconstruction target therefore separates:

```text
C∞ on the closed half-space: ContDiffOn ℝ ∞
not analytic at t = 0:       ¬ AnalyticWithinAt ... (Ici 0) 0
```

The explicit velocity is

```text
u₁(x,t) = Σ_{k≥1} exp(-k) exp(-4π²νk²t) cos(2πkx₂)
u₂(x,t) = u₃(x,t) = 0
p(x,t) = 0.
```

Every fixed mixed derivative has an exponentially weighted Fourier majorant. The right time derivatives at the origin are

```text
(4π²ν)^m Σ_{k≥1} k^(2m) exp(-k),
```

and exceed every factorial-geometric analytic bound.

## Proposed Spine_0001

```text
A0  explicit admissible periodic shear datum
 │ E000
A1  source-supported finite regularity, heat equation, and slope control
 │ E001
A2  exact right-time jet/moment identity
 │ E002
A3  nonanalytic initial time trace
 │ E003
A4  C∞ joint closed-half-space regularity
 │ E004
A5  packaged regular non-time-analytic periodic NSE shear
 │ E005
A6  periodic energy comparison / candidate trace uniqueness
 │ E006
A7  no analytic package witness for shearDatum
 │ E007
A8  ¬ Fefferman.B realAnalysis
```

The primary requested example is `A5`. `A6 → A8` is an optional source-root extension, retained so the eventual seal can exercise eight parallel bridge packages.

## B-tier result

Every edge has an explicit derivation and no additional mathematical premise. The only genuinely new substantial formalization is `E003`, which upgrades the existing finite derivative lemmas to `ContDiffOn ℝ ∞` for the full joint space-time Fourier sum. It is classified `A_TIERABLE`, not proved.

The route is therefore a `B_TIER_CLICK_CANDIDATE`, not a Lean `CLICKED_CHAIN`.

## Verification boundary

No local Lean or Lake command was run. No CI workflow was created. The historical Methlib Windows Lean 4.33.0 pass is provenance only; SPINAL currently pins Lean 4.33.1 and requires a fresh source-matched external compilation and axiom audit.

See:

- `Spinal/Observers/OBS000001/OBSERVATION.md`
- `Spinal/Observers/OBS000001/PROPOSED_ENDPOINTS.lean.txt`
- `Spinal/Observers/OBS000001/ROUTE_CANDIDATES.json`
- `Spinal/Observers/OBS000001/CI_EXPERIMENT.md`
