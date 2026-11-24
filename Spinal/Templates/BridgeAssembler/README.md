# Bridge Assembler template

A Bridge Assembler receives only:

```text
pinned source endpoint declaration
pinned destination endpoint declaration
exact required theorem SOURCE → DESTINATION
pinned source revisions
```

It exports exactly one implication edge. It may use Netcup freely while constructing, amending, debugging, or continuing work, but those work passes do not close the bridge.

## Lifecycle

```text
UNDER_CONSTRUCTION
→ NETCUP_WORK_PASS*
→ TRIGGER_READY
→ explicit final GitHub Actions CI call
→ exact compilation and theorem-type audit
→ transitive axiom audit
→ SPINAL_BRIDGE_BINARY_V1 packaging
→ GitHub artifact + immutable GHCR digest
→ CI-generated bridge-index-entry.json
→ CI_CERTIFIED
→ 🟢 BRIDGE-CLOSED
→ merge minimal theorem into Spine layer
→ freeze archive branch as ..._UNCONDITIONAL
→ register BRxxxxxx@version as callable
```

The final binary package preserves the exact endpoint trace:

```text
source endpoint
→ exact bridge theorem
→ destination endpoint
```

It includes the source interfaces, bridge source, audit source, `.olean/.ilean` objects, compiler and dependency pins, transitive-axiom evidence, a deterministic archive, per-file SHA-256 values, and the final CI receipt.

The CI-generated index entry is the only admissible basis for adding the bridge to `Spinal/Registry/BRIDGES.json`.

## Callable status

A bridge is callable only when all of the following are true:

```text
status = FROZEN_UNCONDITIONAL
callable = true
ci_trigger_status = CI_CERTIFIED
package_verification = PASS
archive branch is pinned
source revision is pinned
GitHub artifact digest is pinned
OCI reference is pinned by @sha256 digest
```

Future assemblies may call several such bridges in parallel. The binary packages are verified and installed concurrently; they are not reproved. The resulting integrated theorem still requires its own compilation and final trigger CI certification.

Protocol files:

- `Spinal/Packaging/BRIDGE_BINARY_PROTOCOL_V1.md`
- `Spinal/Packaging/bridge_binary_pack_v1.py`
- `bridge-binary-contract.template.json`
- `bridge-binary-ci.template.yml`
- `BRIDGE_CALLS.template.json`
