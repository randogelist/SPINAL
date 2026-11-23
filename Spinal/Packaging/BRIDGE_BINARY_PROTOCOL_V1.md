# SPINAL bridge binary protocol v1

Schema: `SPINAL_BRIDGE_BINARY_V1`

This protocol adapts the established PNT three-part gateway packaging rule to a frozen endpoint-to-endpoint bridge.

## Certification boundary

Netcup may compile, debug, and amend a bridge while it is under construction. Those runs may produce `NETCUP_WORK_PASS` or `TRIGGER_READY`, but they do not make the bridge callable.

A bridge becomes callable only after one final GitHub Actions CI run performs, in order:

```text
pin exact source revision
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

## Three-part endpoint trace

Every package preserves the exact directed trace:

```text
PART1_SOURCE_ENDPOINT
        ↓
PART2_EXACT_BRIDGE
        ↓
PART3_DESTINATION_ENDPOINT
```

The primary files are:

```text
PART1/source-endpoint.json
PART1/source-interface.lean
PART2/Bridge.lean
PART2/ExactAudit.lean
PART3/destination-endpoint.json
PART3/destination-interface.lean
compiled/*.olean
compiled/*.ilean
evidence/build.log
evidence/type-audit.log
evidence/axiom-audit.log
evidence/compiler.log
evidence/lake-manifest.json
contract.json
receipt.json
SHA256SUMS
```

Bridge-local support modules may appear under `SUPPORT/`, but the exported theorem remains exactly one implication edge.

## Required identity

A package is addressed by both a logical call ID and immutable binary identity:

```text
logical call ID:  BR000001@1
binary identity:  OCI reference pinned by sha256 digest
run evidence:     repository + workflow run + job + artifact ID + artifact digest
```

The logical ID identifies the theorem edge. The OCI digest identifies the exact compiled package. Neither may be substituted silently.

## Required manifest fields

```text
schema
bridge_id
version
call_id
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
```

## Trust policy

The default allowed transitive axioms are:

```text
propext
Classical.choice
Quot.sound
```

`sorryAx`, undeclared project axioms, hidden typeclass premises, unresolved certificates, and extra mathematical hypotheses reject the package.

The package verifier performs filesystem and digest checks only. It never invokes Lean or Lake. Lean compilation and theorem audits belong exclusively to the authorized final CI run.

## Package verification

Verification rejects:

- missing or extra files;
- symlinks;
- unsafe paths;
- source, compiler, dependency, or theorem-type mismatch;
- compiled object mismatch;
- archive or per-member SHA-256 mismatch;
- missing `.olean` or `.ilean` for a declared compiled module;
- unexpected transitive axioms;
- mutable or unpinned OCI references.

## CI index output

The final CI job emits `bridge-index-entry.json`. Main may ingest that exact entry into `Spinal/Registry/BRIDGES.json` after review.

A registry entry is callable only when:

```text
status = FROZEN_UNCONDITIONAL
binary_protocol = SPINAL_BRIDGE_BINARY_V1
package_verification = PASS
ci_trigger_status = CI_CERTIFIED
oci_reference contains an immutable digest
```

## Call-time behavior

A caller requests `BRxxxxxx@version`. The loader:

1. resolves the exact registry entry;
2. pulls the OCI package by digest;
3. verifies the archive, receipt, and every member hash;
4. compares Lean, Mathlib, dependency, and endpoint identities;
5. installs the compiled objects into an isolated bridge cache;
6. exposes only the recorded bridge theorem;
7. returns a structured load receipt.

Any mismatch is an obstruction. There is no silent local fallback or automatic recompilation under the same version.

Up to eight distinct bridge packages may be resolved and verified in parallel. Integrated Spine composition occurs afterward in deterministic bridge-ID order.
