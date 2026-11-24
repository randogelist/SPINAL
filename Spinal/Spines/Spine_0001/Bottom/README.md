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

The exact cutout specification is recorded in `MATHLIB_CUTOUT.json`.

## Direct Netcup work and final publication

Lean development and compilation now belong to the persistent Netcup work lane.
Candidate edits can be compiled against warm Lake and Mathlib state without
starting a GitHub Actions run for each iteration.

There are two distinct Netcup results:

```text
NETCUP_WORK_PASS
```

is an ordinary iterative pass and cannot finalize a milestone.

```text
NETCUP_FINAL_PASS
```

is an exact-source, exact-type, axiom-audited pass for one immutable SPINAL
commit. It includes a compiled `.olean` bundle, source and binary hash
manifests, and an authenticated receipt.

The GitHub workflow

```text
.github/workflows/spine-0001-bottom-ci.yml
```

does not compile Lean. A lightweight
`spinal-netcup-pass-<receipt-id>` tag points to the exact compiled commit and
starts publication. GitHub verifies the Netcup final-pass receipt against that
commit, verifies the unchanged binary bundle, uploads it as a GitHub Actions
artifact, and attaches the `spinal/netcup-pass-package` status to the source
commit.

The full protocol is specified in
[`NETCUP_DIRECT_WORK.md`](NETCUP_DIRECT_WORK.md), and the receipt schema is
[`../../../Verification/NETCUP_PASS_RECEIPT.schema.json`](../../../Verification/NETCUP_PASS_RECEIPT.schema.json).

The previous clicked-chain pass at SPINAL commit
`db65a318ab3fb02831a9cf36c26da990511851e2` remains the last-good historical
result. The current Mathlib-cutout revision remains a `CLICK_CANDIDATE` until
an exact-source `NETCUP_FINAL_PASS` is authenticated and its binary package is
published by GitHub.
