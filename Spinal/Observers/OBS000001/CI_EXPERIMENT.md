# Proposed external verifier and parallel bridge experiment

No experiment has been executed on the Observer branch.

## Persistent verifier instance

The first authenticated construction branch should initialize one source-pinned external environment containing:

```text
Lean compiler pin
Mathlib/Methlib dependency pin
compiled dependency cache
branch source checkout
Last-Good compiled objects
structured diagnostic collector
```

### Fast amendment mode

```text
1. synchronize changed source files;
2. invalidate only affected modules and descendants;
3. compile changed modules with one Lean worker;
4. return stdout, stderr, exit status, theorem signatures, and source hashes;
5. do not advance Last-Good;
6. retain the failed candidate for amendment.
```

### Promotion mode

```text
1. compile changed modules;
2. compile the branch root;
3. check exact bridge or endpoint type;
4. run transitive theorem-level axiom audit;
5. record compiler/dependency/source hashes;
6. advance Last-Good only on complete success.
```

The first replay must test source compatibility between the historical Lean 4.33.0 package and SPINAL's Lean 4.33.1 pin. Cache reuse is not assumed.

## Eight-bridge parallel call-up

After all bridges are externally verified, frozen, and assigned callable IDs, the seal manifest requests eight exact revisions:

```text
BR_E000, BR_E001, BR_E002, BR_E003,
BR_E004, BR_E005, BR_E006, BR_E007
```

Execution policy:

```text
MAX_PARALLEL_BRIDGE_WORKERS      = 8
INTERNAL_LEAN_WORKERS_PER_BRIDGE = 1
INTEGRATED_COMPOSITION_WORKERS   = 1
```

Parallel phase:

- resolve each bridge ID and source/compiler/dependency pin;
- load or compile each bridge independently;
- record cache hit/miss and duration;
- fail closed on revision mismatch or audit mismatch.

Deterministic seal phase:

- import the eight exact frozen bridge packages;
- compose `A0 → A1 → ... → A8`;
- check the exact root type;
- audit transitive axioms;
- record wall-clock and CPU-time totals.

## Success criteria

```text
FAST_FAILURE_DIAGNOSTIC_RETURNED
FAST_SUCCESS_CHANGED_MODULE_ONLY
PROMOTION_ROOT_AND_AUDIT_PASS
EIGHT_EXACT_BRIDGE_IDS_RESOLVED
PARALLEL_LOAD_PASS
INTEGRATED_COMPOSITION_PASS
ROOT_TYPE_PASS
TRANSITIVE_AXIOM_AUDIT_PASS
```

Only the last four together can support a successful parallel call-up claim. Eight independent bridge successes alone do not seal the Spine.

## Final report fields

```text
compiler and dependency pins
source revisions
cold/hot status
per-bridge durations
parallel wall time
integrated composition time
root-audit time
cache behavior
all failures and invalidations
whether the experiment worked
```
