# SPINAL

Use [CI_ROUTING.json](CI_ROUTING.json) for new provider work on WSL-Leaner. The native cache on E: holds generated binaries. GitHub artifact uploads and Netcup dispatch are disabled.

New provider work targets the private WSL2 distribution Leaner on E:. If the runner is unavailable, the work stays pending. Netcup dispatch and fallback are retired. This routing change does not authorize Lean, Lake or kernel execution.

SPINAL manages Lean theorem programs as presented chains of nodes, conditional or unconditional edges, reusable endpoint tools, observer routes, bridge assemblers, archives, and final seals. The repository is still an architecture-learning project; no CI is configured and no new mathematical claim is asserted here.

## Main commands

| Command | Meaning |
|---|---|
| `Init` | Recover repository, branch, goal, Spines, nodes, edges, observers, tools, evidence, archives, deltas, and verifier state after rereading `README.md`, `GPT.txt`, and `INDEX-WORTHY.txt`. |
| `local target <T>` | Set the branch-local target without changing the project endpoint. |
| `parse` | Collect ordered input without executing repository or proof actions. |
| `Emit` | Remove only the latest uncompiled collected request. |
| `compile` | Process the collected buffer inside the active scope; it never authorizes local Lean execution. |
| `compile branch` | Reconstruct an accessible branch's targets, route, evidence, obstructions, and deltas without Lean execution or Git mutation. |
| `Commit` | Synchronize control files and indices, then commit and push the current authenticated branch. |
| `CHANGE <G>` | Explicitly replace the project goal. No other command changes it. |
| `go on` | Continue current work neutrally; it does not imply branch creation, compilation, or goal change. |
| `Sync Workflow` | Adopt current `main` workflow conventions while preserving branch mathematics and evidence. |
| `Reason Sync-Main` | Produce a non-mutating branch-to-main integration plan. |
| `Sync Main` | Integrate selected branch mathematics into `main`, followed by required re-audits. |
| `strengthen <rule>` | Create a strictly stronger version of a rule while preserving prior provenance. |
| `BRANCH-AUTHENTICATED` | Single-use authorization for one exact proposed branch, base revision, role, scope, endpoints, target, and merge destination. |

Reserved future verifier modes:

```text
[fast]     changed-module diagnostics only; no Last-Good or evidence promotion
promotion  changed modules + branch root + exact-type + transitive-axiom audit
```

Local Lean/Lake execution is not part of the workflow.

## Branch structure

```text
main
│
├── observer/global/<route-name>
├── observer/Spine_NNNN/top/<route-name>
├── observer/Spine_NNNN/bottom/<route-name>
├── observer/Spine_NNNN/junction/<route-name>
│
├── identity_register
├── unconditional_endpoints
│
├── spine/Spine_NNNN/top
├── spine/Spine_NNNN/bottom
│
├── bridge_assembler/Spine_NNNN/top/<source>-to-<destination>
├── bridge_assembler/Spine_NNNN/bottom/<source>-to-<destination>
├── bridge_assembler/Spine_NNNN/junction/<source>-to-<destination>
│
├── identity_recompiler/IDNNNNNN
├── endpoint_recompiler/UENNNNNN
├── seal/Spine_NNNN
└── archive/bridge_assembler/Spine_NNNN/...
```

### `main`

`main` defines the workflow grammar and truthfully presents every registered chain: nodes, closed bridges, conditional bridges, A-Tierable inputs, construction branches, observer proposals, line deltas, callable archive IDs, clicked-chain progress, and seal status. Unfinished proof payloads remain off `main`.

### Observer branches

Observers are B-tier route-discovery branches. They may inspect external sources, define candidate endpoints, order candidate nodes, derive proposed edges, identify useful identities/endpoints/bridges, estimate Lean deltas, and prepare exact construction-branch requests. They cannot mark Lean closure or create further branches without a separate `BRANCH-AUTHENTICATED`.

At the first derivation obstruction, observation stops and records the blocked edge, cause, and unresolved requirement.

### Spine branches

- `spine/Spine_NNNN/top` works backward from the target and indexes nodes by Lean lines remaining to the target.
- `spine/Spine_NNNN/bottom` works forward from an explicit anchor and indexes nodes by Lean lines required to acquire the theorem.

```text
Bottom anchor → Bottom frontier → junction → Top frontier → target
```

### Bridge Assemblers

A Bridge Assembler receives only pinned source and destination endpoints and the exact signature `source → destination`. It constructs exactly one edge.

```text
Δchange = added Lean lines + deleted Lean lines
Δedge   = canonical project-owned Lean lines uniquely required by the frozen edge
```

After an unconditional external audit, the minimal payload is merged into the corresponding Spine layer, assigned a callable `BRxxxxxx@version` ID, and the assembler is archived.

### Reusable tools and seals

- `identity_register` catalogs potentially useful identities, bounds, adapters, equivalences, and theorem references.
- `unconditional_endpoints` catalogs black-box endpoint interfaces, including A-Tierable endpoints whose realization is still pending.
- Recompiler branches reconstruct selected tools into source-matched verified realizations.
- `seal/Spine_NNNN` performs the integrated composition and final endpoint, premise, revision, and transitive-axiom audits.

A `CLICKED_CHAIN` has no unknown structural edge: every edge exists in Lean and every unresolved assumption is an indexed A-Tierable endpoint. It is not yet unconditional or sealed.

## Current Spine states

### Active architecture fixture

| Field | Value |
|---|---|
| Project | `DUMMY-CLICK-0000` |
| Active Spine | `Spine_0000` |
| Target | `∀ n : Nat, (n + 0 = n) ∧ (n = n)` |
| Status | `OPEN_CHAIN` |
| Proposed edges | 3 |
| Clicked | `FALSE` |
| Sealed | `FALSE` |
| CI | Not configured |

```text
B000 --E000[PROPOSED]--> B001
     --E001[PROPOSED; UE000001@1]--> T001
     --E002[PROPOSED]--> T000
```

### Observer proposals

| Observer | Proposed branch | Source | State |
|---|---|---|---|
| `OBS000001` | `observer/global/fefferman-b-regular-nontime-analytic` | Methlib periodic shear obstruction | `BRANCH_REQUEST_READY` |

The source is **Fefferman-B**, not Fefferman-A. It contains the explicit periodic heat shear, its non-analytic initial time trace, the fixed-datum package obstruction, and the final theorem

```lean
CondFeffB.COND_FEFF_B_OBSTRUCT :
  ¬ Fefferman.B Fefferman.ConcreteReal.realAnalysis
```

The observer proposal identifies an eight-edge route, chosen deliberately so a later seal can test eight-way parallel bridge loading. No Observer or construction branch has yet been created. See [`Spinal/Presentation/FEFFERMAN_B_RECONSTRUCTION.md`](Spinal/Presentation/FEFFERMAN_B_RECONSTRUCTION.md).

## Inspection surfaces

- [`ARCHITECTURE.md`](ARCHITECTURE.md)
- [`Spinal/Registry/SPINES.json`](Spinal/Registry/SPINES.json)
- [`Spinal/Registry/NODES.json`](Spinal/Registry/NODES.json)
- [`Spinal/Registry/EDGES.json`](Spinal/Registry/EDGES.json)
- [`Spinal/Registry/OBSERVERS.json`](Spinal/Registry/OBSERVERS.json)
- [`Spinal/Registry/UNCONDITIONAL_ENDPOINTS.json`](Spinal/Registry/UNCONDITIONAL_ENDPOINTS.json)
- [`Spinal/Presentation/OBSERVERS.md`](Spinal/Presentation/OBSERVERS.md)
- [`Spinal/Presentation/FEFFERMAN_B_RECONSTRUCTION.md`](Spinal/Presentation/FEFFERMAN_B_RECONSTRUCTION.md)
