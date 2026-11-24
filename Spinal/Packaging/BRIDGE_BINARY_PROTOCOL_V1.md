# SPINAL bridge binary protocol v1

Schema: `SPINAL_BRIDGE_BINARY_V1`

This protocol adapts the established PNT three-part gateway packaging rule to a frozen endpoint-to-endpoint bridge.

## Architectural purpose

A successful Bridge Assembler is not merely merged and forgotten. After its unconditional final CI certification it leaves four mutually pinned forms:

```text
1. archived construction branch
2. exact Lean source theorem SOURCE → DESTINATION
3. self-verifying compiled binary package
4. machine-readable callable bridge index entry
```

Together these form a permanent **unconditional Lean endpoint library**. Future theorem programs can reuse the exact compiled bridge instead of reconstructing or recompiling its proof from the beginning.

The archive is therefore active infrastructure:

```text
GitHub archive branch
        +
CI evidence and package artifact
        +
content-addressed GHCR binary
        +
BRxxxxxx@version registry entry
        ↓
callable unconditional Lean piece
```

## Certification boundary

Netcup may compile, debug, and amend a bridge while it is under construction. Those runs may produce `NETCUP_WORK_PASS` or `TRIGGER_READY`, but they do not make the bridge callable.

A bridge becomes callable only after one final GitHub Actions CI run performs, in order:

```text
pin exact Bridge Assembler source revision
→ compile the exact bridge theorem
→ audit exact theorem type SOURCE → DESTINATION
→ audit transitive axioms
→ package source and compiled Lean objects
→ verify every package hash
→ upload run-indexed GitHub artifact
→ publish content-addressed GHCR snapshot
→ emit a machine-readable bridge index entry
→ mark trigger CI_CERTIFIED
```

Only then may the bridge receive:

```text
CLOSED_UNCONDITIONAL
FROZEN_UNCONDITIONAL
CALLABLE
🟢 BRIDGE-CLOSED
```

The construction branch is then frozen under its authenticated archive name, for example:

```text
archive/bridge_assembler/Spine_0001/bottom/A0-to-A1_UNCONDITIONAL
```

The archive branch, package, OCI digest, CI run, and registry entry must all point to the same source revision.

## Three-part endpoint trace

Every package preserves the exact directed trace:

```text
PART1_SOURCE_ENDPOINT
        ↓
PART2_EXACT_BRIDGE
        ↓
PART3_DESTINATION_ENDPOINT
```

The primary package members are:

```text
PART1_SOURCE_ENDPOINT/SourceEndpoint.lean
PART1_SOURCE_ENDPOINT/source-endpoint.json
PART2_EXACT_BRIDGE/Bridge.lean
PART2_EXACT_BRIDGE/ExactAudit.lean
PART3_DESTINATION_ENDPOINT/DestinationEndpoint.lean
PART3_DESTINATION_ENDPOINT/destination-endpoint.json
SUPPORT/...
compiled/**/*.olean
compiled/**/*.ilean
evidence/build.log
evidence/type-and-axiom-audit.log
evidence/compiler.log
evidence/lake-manifest.json
contract.json
trace.json
SHA256SUMS
```

The package output additionally contains:

```text
BRxxxxxx-vN.tar.gz
BRxxxxxx-vN.manifest.json
BRxxxxxx-vN.sha256
BRxxxxxx-vN.index.base.json
```

Bridge-local support modules may appear under `SUPPORT/`, but the exported theorem remains exactly one implication edge and may not carry an unresolved extra premise.

## Required identity

A package is addressed by both a logical call ID and immutable binary identity:

```text
logical call ID:  BR000001@1
archive branch:   archive/bridge_assembler/..._UNCONDITIONAL
binary identity:  OCI reference pinned by sha256 digest
run evidence:     repository + workflow run + job + artifact ID + artifact digest
```

The logical ID identifies the theorem edge. The OCI digest identifies the exact compiled package. The archive branch preserves the complete human and source provenance. None may be substituted silently.

## Required manifest and index fields

```text
schema
bridge_id
version
call_id
archive_branch
source_node_id
source_declaration
source_statement_sha256
destination_node_id
destination_declaration
destination_statement_sha256
bridge_module
bridge_theorem
exact_type
source_repository
source_branch
source_commit
source_tree_sha256
lean_toolchain
lean_binary_sha256
mathlib_revision
lake_manifest_sha256
compiled_modules
transitive_axioms
canonical_lean_delta
ci_repository
ci_workflow
ci_run_id
ci_job_id
github_artifact_id
github_artifact_digest
oci_reference
oci_digest
archive_sha256
files
status
callable
```

## Trust policy

The allowed transitive axiom ceiling is:

```text
propext
Classical.choice
Quot.sound
```

A bridge may use a subset or none of these. `sorryAx`, undeclared project axioms, hidden typeclass premises, unresolved certificates, and extra mathematical hypotheses reject the package.

The package verifier performs filesystem and digest checks only. It never invokes Lean or Lake. Lean compilation and theorem audits belong exclusively to the authorized final CI run.

## Package verification

Verification rejects:

- missing or extra files;
- symlinks or unsafe paths;
- source, endpoint, compiler, dependency, or theorem-type mismatch;
- compiled object mismatch;
- source-tree, archive, or per-member SHA-256 mismatch;
- missing `.olean` or `.ilean` for a declared compiled module;
- unexpected transitive axioms;
- mutable or unpinned OCI references;
- a registry entry whose archive branch, source commit, CI receipt, or binary digest disagree.

## CI-generated index

The final CI job emits `bridge-index-entry.json`. Main ingests that exact CI-generated entry into `Spinal/Registry/BRIDGES.json` after review. The registry is the canonical searchable endpoint-to-endpoint list of unconditional Lean pieces.

A registry entry is callable only when:

```text
status = FROZEN_UNCONDITIONAL
callable = true
binary_protocol = SPINAL_BRIDGE_BINARY_V1
package_verification = PASS
ci_trigger_status = CI_CERTIFIED
archive_branch ends in _UNCONDITIONAL
oci_reference contains @sha256:<digest>
GitHub artifact digest is pinned
```

## Call-time behavior

A caller declares one or more exact call IDs:

```text
BRIDGE_CALLS := [BR000001@1, BR000014@2, BR000031@1]
```

For each call, the loader:

1. resolves the exact registry entry;
2. pulls the OCI package by immutable digest;
3. verifies the archive, manifest, trace, and every member hash;
4. compares Lean, Mathlib, dependency, source endpoint, and destination endpoint identities;
5. installs the compiled objects into an isolated content-addressed bridge cache;
6. exposes only the recorded bridge theorem;
7. returns a structured load receipt.

Any mismatch is an obstruction. There is no silent local fallback, source rebuild, or automatic recompilation under the same bridge version.

## Parallel assembly

Up to eight distinct bridge packages may be pulled, verified, and installed in parallel:

```text
slot 0 → BR000001@1
slot 1 → BR000014@2
slot 2 → BR000031@1
...
slot 7 → BR000088@3
```

Each worker receives one CPU slot and performs no nested multi-core Lean build. Since the binary is already CI-certified, the worker performs package resolution, digest validation, compatibility checks, and installation—not proof reconstruction.

After all requested packages pass, one deterministic integrated step imports or links the bridge modules in sorted call-ID order and constructs the new theorem obligation.

```text
PARALLEL_PACKAGE_LOAD_PASS
⇏ NEW_THEOREM_CLOSED
```

The resulting theorem or Spine still requires its own exact integrated compilation and trigger CI certification. The archive accelerates construction without weakening the final verification boundary.
