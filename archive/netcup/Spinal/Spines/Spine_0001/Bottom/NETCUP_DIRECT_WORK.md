# Direct Netcup work lane

SPINAL uses Netcup as the persistent Lean work machine. GitHub Actions is no
longer the compiler for this Spine. It is only the final notary and artifact
publisher.

## Separation of roles

```text
direct authoring / candidate submission
                │
                ▼
persistent Netcup workspace
  - warm Lake and Mathlib state
  - rapid changed-module builds
  - diagnostics returned directly
  - failed candidates discarded
                │
                ▼
exact-source finalization on Netcup
  - clean checkout of one SPINAL Git commit
  - exact target build
  - exact theorem type audit
  - transitive axiom audit
  - project binary package
  - immutable authenticated receipt
                │
                ▼
GitHub publication workflow
  - checks out the receipt's exact source commit
  - authenticates the receipt
  - checks source and bundle hashes
  - does not execute Lean or Lake
  - uploads the unchanged Netcup bundle as a GitHub Actions artifact
  - points the source commit status to that artifact
```

## Work pass versus final pass

A normal direct-work result is a `NETCUP_WORK_PASS`. It may use a mutable warm
workspace and is useful for construction, diagnostics, and iteration. It does
not close a Bridge, certify a clicked chain, or permit a green signal.

A `NETCUP_FINAL_PASS` is produced only by a finalization operation with all of
the following fixed:

- repository and branch;
- exact Git commit and Git tree;
- Lean toolchain and Mathlib revision;
- exact target module;
- exact theorem name and theorem type;
- exact transitive axiom surface;
- every relevant source-file SHA-256;
- every binary-bundle member SHA-256;
- final bundle SHA-256 and byte size.

The final pass consists of:

```text
receipt.json
receipt.hmac
bundle.tar.gz
```

`receipt.hmac` authenticates the exact bytes of `receipt.json` with
HMAC-SHA256. The GitHub publication job verifies it with the repository secret
`NETCUP_RECEIPT_HMAC_KEY`.


## Netcup finalization command

The repository provides a finalizer intended to run inside the authorized
Netcup workspace:

```text
ops/netcup-finalize-pass.py
```

Example shape:

```bash
NETCUP_RECEIPT_HMAC_KEY='<configured-secret>' \
python3 ops/netcup-finalize-pass.py \
  --workspace /srv/spinal/workspaces/Spine_0001-bottom \
  --source-commit <exact-40-hex-commit> \
  --receipt-id <immutable-id> \
  --workspace-id Spine_0001-bottom \
  --output-root /srv/spinal/artifacts
```

The script refuses tracked source modifications, runs `lake update`, builds the
exact target, runs the audit file, packages project-owned `.olean`/`.ilean`
objects, writes the receipt and HMAC, and refuses to overwrite an existing
receipt ID.

## Netcup artifact endpoint

The finalizer publishes immutable pass objects below the configured HTTPS base
URL:

```text
GET /v1/passes/<receipt-id>/receipt.json
GET /v1/passes/<receipt-id>/receipt.hmac
GET /v1/passes/<receipt-id>/bundle.tar.gz
```

GitHub stores the base URL in the repository variable
`NETCUP_ARTIFACT_BASE_URL` and authenticates downloads with the repository
secret `NETCUP_ARTIFACT_TOKEN`.

The immediate branch-local publication trigger is a lightweight Git tag:

```text
spinal-netcup-pass-<receipt-id>
```

The tag must point to the exact source commit named by the receipt. Pushing the
tag causes GitHub to use the tagged commit as `source_commit`, derive the
receipt ID from the tag name, verify the Netcup pass, and publish its binary.
No ordinary source push starts CI.

After this publication workflow also exists on the repository default branch,
a successful finalizer may alternatively use the `repository_dispatch` event:

```json
{
  "event_type": "spinal-netcup-pass",
  "client_payload": {
    "receipt_id": "<immutable-receipt-id>",
    "source_commit": "<40-hex-SPINAL-commit>"
  }
}
```

The same coordinates can be supplied manually through `workflow_dispatch`.

## Binary bundle contract

The bundle is a gzip-compressed tar archive. It contains regular files only;
links, absolute paths, and `..` path traversal are forbidden. At minimum it
contains:

```text
metadata/source-commit.txt
metadata/source-tree.txt
metadata/lean-toolchain
metadata/lake-manifest.json
logs/build.log
logs/audit.log
binary/Spinal/Spines/Spine_0001/Bottom/ClickedChain.olean
```

The bundle should also include the other project-owned `.olean` and `.ilean`
files needed to consume the endpoint. Mathlib's complete binary cache need not
be included; its exact revision and Lake manifest are pinned in the receipt
and metadata.

The GitHub workflow uploads the Netcup tarball unchanged. GitHub's artifact
wrapper may add outer storage compression, but the certified
`bundle.tar.gz` bytes and SHA-256 remain unchanged.

## GitHub publication semantics

`.github/workflows/spine-0001-bottom-ci.yml` performs no Lean or Lake command.
It:

1. checks out the exact source commit named by the Netcup pass;
2. verifies the Git tree and source-file hashes;
3. verifies the receipt HMAC;
4. verifies the exact theorem, exact type, and axiom receipt;
5. verifies every member of the binary bundle;
6. publishes the bundle, receipt, and publication verdict as a GitHub Actions
   artifact;
7. posts the `spinal/netcup-pass-package` commit status pointing to the
   published artifact.

Therefore:

```text
NETCUP_WORK_PASS
  != NETCUP_FINAL_PASS
  != CI_CERTIFIED
```

and:

```text
CI_CERTIFIED
  = authenticated NETCUP_FINAL_PASS
  + exact source match
  + exact binary match
  + GitHub artifact publication
```

GitHub CI is not an independent recompilation lane under this architecture.
The external Lean compilation and audits occur on Netcup. GitHub records and
publishes that exact result.

## Required repository configuration

```text
Variable:
  NETCUP_ARTIFACT_BASE_URL

Secrets:
  NETCUP_ARTIFACT_TOKEN
  NETCUP_RECEIPT_HMAC_KEY
```

No local Lean/Lake fallback is authorized.
