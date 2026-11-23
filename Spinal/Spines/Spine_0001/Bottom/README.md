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
CONDITIONAL_CLOSURE ≠ CLICKED_CHAIN
CONDITIONAL_CLOSURE ≠ A_TIER_UNCONDITIONAL
CONDITIONAL_CLOSURE ≠ SPINE_SEALED
```

CI initially uses an external GitHub-hosted Linux runner. The repository-scoped persistent Netcup runner is not yet registered for `SPINAL`; attaching it is a separate infrastructure action.
