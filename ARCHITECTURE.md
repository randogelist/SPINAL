# SPINAL architecture draft

## Control plane

`main` is the truthful presentation and workflow-definition surface. It stores registries and stable interfaces, but not unfinished construction payloads.

## Spine geometry

A Spine is split into two layers:

```text
B000 → B001 → ... → Bm → Tn → ... → T001 → T000
```

- Bottom-Level nodes are indexed by Lean lines required to acquire the theorem from the declared anchor.
- Top-Level nodes are indexed by Lean lines remaining from the theorem to the target.
- A junction bridge connects the current Bottom frontier to the current Top frontier.

## Bridge assemblers

A Bridge Assembler receives only:

1. source endpoint declaration;
2. destination endpoint declaration;
3. exact required signature `source → destination`;
4. pinned source revisions.

An unconditional assembler is merged into the corresponding Spine layer, assigned a bridge ID, and archived.

## Reusable tools

- `IDNNNNNN@v`: potentially useful identity package.
- `UENNNNNN@v`: endpoint tool, possibly A-Tierable before realization.
- `BRNNNNNN@v`: frozen unconditional bridge package.

## Clicked chain

A chain is clicked when every structural edge exists in Lean and every remaining assumption is an explicit indexed A-Tierable endpoint.

```text
CLICKED_CHAIN
  does not imply
A_TIER_UNCONDITIONAL or SPINE_SEALED
```

## Lean line delta

For active construction:

```text
Δchange = added Lean lines + deleted Lean lines
```

For a frozen edge:

```text
Δedge = canonical project-owned Lean lines uniquely required by that edge
```

## Branch authentication

Every future branch must be proposed with exact name, base revision, role, endpoints, target, and merge destination. New branch creation is authorized by the user signal `BRANCH-AUTHENTICATED`.
