# Spine_0001 — Bottom layer

This authenticated branch fixes the exact witnessed `T³` theorem target and the Bottom chain

```text
A0 → A1 → A2 → A3 → A4 → A5
```

where `A5` is

```lean
Spinal.Spine_0001.Bottom.T3RegularNonTimeAnalyticUnforcedNSE
```

and produces, for every positive viscosity, a periodic `T³` velocity/pressure witness that is classically `C∞` on the closed time half-space, solves the unforced incompressible NSE for positive time, attains its initial datum, and has a carried scalar trace that is not real analytic at `t = 0`.

The five bridge implementations are intentionally absent. `conditional_bottom_closure` accepts exactly the five adjacent implications and composes them. External compilation of that theorem establishes conditional structural closure only.

```text
CONDITIONAL_CLOSURE ≠ A_TIER_UNCONDITIONAL
CONDITIONAL_CLOSURE ≠ REALIZED_CLICKED_CHAIN
CONDITIONAL_CLOSURE ≠ SPINE_SEALED
```

## Mathlib cutout

The endpoint no longer directly imports the umbrella module `Mathlib`. Its explicit dependency boundary is

```lean
Spinal.Spines.Spine_0001.Bottom.MathlibCutout
```

which presently imports only

```lean
Mathlib.Algebra.BigOperators.Group.Finset.Basic
Mathlib.Analysis.Calculus.ContDiff.Defs
Mathlib.Analysis.Calculus.Deriv.Basic
```

The exact cutout specification is recorded in `MATHLIB_CUTOUT.json`. The cutout is compiled in two external lanes:

1. `.github/workflows/spine-0001-bottom-ci.yml` checks out and compiles the exact SPINAL revision on GitHub-hosted Ubuntu 24.04.
2. The `randogelist/RH-Spine` Netcup relay mirrors the theorem files byte-for-byte and checks every file against its SPINAL Git blob hash before compilation.

Both lanes check the exact conditional root, transitive axiom surface, absence of `import Mathlib`, and the Lake import-closure job count. Local Lean/Lake execution is not part of this workflow.

The previous clicked-chain pass at SPINAL commit `db65a318ab3fb02831a9cf36c26da990511851e2` remains the last-good historical result. Until one of the new exact-source cutout runs succeeds, the current revision remains a `CLICK_CANDIDATE`, not a newly certified `CLICKED_CHAIN`.
