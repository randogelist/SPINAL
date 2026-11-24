#!/usr/bin/env python3
"""Finalize one exact SPINAL commit on the persistent Netcup executor.

This program is intended to run on Netcup, not in GitHub CI.  It performs the
external Lean build and audits, packages the project-owned compiled objects,
and emits an authenticated immutable pass receipt.
"""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import hashlib
import hmac
import io
import json
import os
import shutil
import socket
import subprocess
import sys
import tarfile
from pathlib import Path
from typing import Any


REPOSITORY = "randogelist/SPINAL"
BRANCH = "spine/Spine_0001/bottom"
SCHEMA = "spinal-netcup-pass-v1"
TARGET_MODULE = "Spinal.Spines.Spine_0001.Bottom.ClickedChain"
AUDIT_FILE = "Spinal/Spines/Spine_0001/Bottom/Audit.lean"
THEOREM = "Spinal.Spine_0001.Bottom.conditional_edge_chain_to_goal"
EXACT_TYPE = (
    "UE000101Input -> UE000102Input -> UE000103Input -> "
    "UE000104Input -> UE000105Input -> A0 -> A5"
)
AXIOMS = ["propext", "Classical.choice", "Quot.sound"]
SOURCE_FILES = [
    "lakefile.toml",
    "lean-toolchain",
    "Spinal/Spines/Spine_0001/Bottom/MathlibCutout.lean",
    "Spinal/Spines/Spine_0001/Bottom/MATHLIB_CUTOUT.json",
    "Spinal/Spines/Spine_0001/Bottom/Target.lean",
    "Spinal/Spines/Spine_0001/Bottom/Nodes.lean",
    "Spinal/Spines/Spine_0001/Bottom/BridgeSignatures.lean",
    "Spinal/Spines/Spine_0001/Bottom/ConditionalClosure.lean",
    "Spinal/Spines/Spine_0001/Bottom/ConditionalEdgeInputs.lean",
    "Spinal/Spines/Spine_0001/Bottom/ClickedChain.lean",
    AUDIT_FILE,
]


class FinalizationError(RuntimeError):
    pass


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", *args], cwd=root, text=True, stderr=subprocess.STDOUT
    ).strip()


def run_logged(root: Path, command: list[str], log_path: Path) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("wb") as log:
        process = subprocess.Popen(
            command,
            cwd=root,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            env=os.environ.copy(),
        )
        assert process.stdout is not None
        for chunk in iter(lambda: process.stdout.read(1024 * 64), b""):
            sys.stdout.buffer.write(chunk)
            sys.stdout.buffer.flush()
            log.write(chunk)
        status = process.wait()
    if status != 0:
        raise FinalizationError(
            f"command failed with status {status}: {' '.join(command)}"
        )


def find_mathlib_revision(manifest_path: Path) -> str:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    packages = manifest.get("packages")
    if not isinstance(packages, list):
        raise FinalizationError("lake-manifest.json has no packages list")
    for package in packages:
        if not isinstance(package, dict) or package.get("name") != "mathlib":
            continue
        for key in ("rev", "revision"):
            value = package.get(key)
            if isinstance(value, str) and len(value) == 40:
                return value
        git_info = package.get("git")
        if isinstance(git_info, dict):
            value = git_info.get("rev")
            if isinstance(value, str) and len(value) == 40:
                return value
    raise FinalizationError("cannot determine pinned Mathlib revision")


def deterministic_tar_gz(path: Path, entries: dict[str, bytes]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    if temp.exists():
        temp.unlink()
    with temp.open("wb") as raw:
        with gzip.GzipFile(
            filename="",
            mode="wb",
            fileobj=raw,
            compresslevel=9,
            mtime=0,
        ) as compressed:
            with tarfile.open(fileobj=compressed, mode="w") as archive:
                for name in sorted(entries):
                    data = entries[name]
                    info = tarfile.TarInfo(name=name)
                    info.size = len(data)
                    info.mode = 0o644
                    info.mtime = 0
                    info.uid = 0
                    info.gid = 0
                    info.uname = ""
                    info.gname = ""
                    archive.addfile(info, fileobj=io.BytesIO(data))
    temp.replace(path)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", type=Path, default=Path.cwd())
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--receipt-id", required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--workspace-id", required=True)
    parser.add_argument(
        "--hmac-key-env",
        default="NETCUP_RECEIPT_HMAC_KEY",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.workspace.resolve()
    output = args.output_root.resolve() / "v1" / "passes" / args.receipt_id
    hmac_key = os.environ.get(args.hmac_key_env)
    if hmac_key is None or len(hmac_key.encode("utf-8")) < 32:
        raise FinalizationError(
            f"{args.hmac_key_env} must contain at least 32 bytes"
        )

    if not (root / ".git").exists():
        raise FinalizationError(f"workspace is not a Git checkout: {root}")

    source_commit = git(root, "rev-parse", "HEAD")
    source_tree = git(root, "rev-parse", "HEAD^{tree}")
    if source_commit != args.source_commit:
        raise FinalizationError(
            f"HEAD {source_commit} does not match requested commit {args.source_commit}"
        )

    tracked_status = git(root, "status", "--porcelain", "--untracked-files=no")
    if tracked_status:
        raise FinalizationError(
            "Netcup finalization requires no tracked source modifications"
        )
    untracked = git(root, "ls-files", "--others", "--exclude-standard").splitlines()
    forbidden_untracked = [
        path for path in untracked
        if path != "lake-manifest.json" and not path.startswith(".lake/")
    ]
    if forbidden_untracked:
        raise FinalizationError(
            f"unexpected untracked source files: {forbidden_untracked}"
        )

    branch = git(root, "branch", "--show-current")
    if branch and branch != BRANCH:
        raise FinalizationError(f"unexpected branch: {branch}")

    for relative in SOURCE_FILES:
        if not (root / relative).is_file():
            raise FinalizationError(f"required source file is absent: {relative}")

    toolchain = (root / "lean-toolchain").read_text(encoding="utf-8").strip()

    stage = output.parent / f".stage-{args.receipt_id}-{os.getpid()}"
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)
    logs = stage / "logs"

    run_logged(
        root,
        ["lake", "update"],
        logs / "dependency.log",
    )
    manifest_path = root / "lake-manifest.json"
    if not manifest_path.is_file():
        raise FinalizationError("lake update did not produce lake-manifest.json")
    mathlib_revision = find_mathlib_revision(manifest_path)

    run_logged(
        root,
        ["lake", "build", TARGET_MODULE],
        logs / "build.log",
    )
    run_logged(
        root,
        ["lake", "env", "lean", AUDIT_FILE],
        logs / "audit.log",
    )

    build_log = (logs / "build.log").read_text(encoding="utf-8", errors="replace")
    audit_log = (logs / "audit.log").read_text(encoding="utf-8", errors="replace")
    if "Build completed successfully" not in build_log:
        raise FinalizationError("Lake success marker is missing from build log")
    if THEOREM not in audit_log:
        raise FinalizationError("expected theorem is missing from audit log")
    for fragment in [
        "UE000101Input",
        "UE000102Input",
        "UE000103Input",
        "UE000104Input",
        "UE000105Input",
        "A0 → A5",
    ]:
        if fragment not in audit_log:
            raise FinalizationError(
                f"exact-type audit fragment is missing: {fragment}"
            )
    for axiom in AXIOMS:
        if axiom not in audit_log:
            raise FinalizationError(f"axiom audit fragment is missing: {axiom}")

    binary_root = root / ".lake" / "build" / "lib" / "lean" / "Spinal"
    if not binary_root.is_dir():
        raise FinalizationError(f"compiled Spinal binary tree is absent: {binary_root}")

    entries: dict[str, bytes] = {
        "metadata/source-commit.txt": (source_commit + "\n").encode(),
        "metadata/source-tree.txt": (source_tree + "\n").encode(),
        "metadata/lean-toolchain": (toolchain + "\n").encode(),
        "metadata/lake-manifest.json": manifest_path.read_bytes(),
        "metadata/lakefile.toml": (root / "lakefile.toml").read_bytes(),
        "logs/dependency.log": (logs / "dependency.log").read_bytes(),
        "logs/build.log": (logs / "build.log").read_bytes(),
        "logs/audit.log": (logs / "audit.log").read_bytes(),
    }

    for extension in ("*.olean", "*.ilean"):
        for path in sorted(binary_root.rglob(extension)):
            relative = path.relative_to(binary_root)
            entries[f"binary/Spinal/{relative.as_posix()}"] = path.read_bytes()

    required_olean = (
        "binary/Spinal/Spines/Spine_0001/Bottom/ClickedChain.olean"
    )
    if required_olean not in entries:
        raise FinalizationError(f"required compiled endpoint is absent: {required_olean}")

    bundle_path = stage / "bundle.tar.gz"
    deterministic_tar_gz(bundle_path, entries)
    bundle_files = {name: sha256_bytes(data) for name, data in entries.items()}

    receipt: dict[str, Any] = {
        "schema": SCHEMA,
        "receipt_id": args.receipt_id,
        "repository": REPOSITORY,
        "branch": BRANCH,
        "source_commit": source_commit,
        "source_tree": source_tree,
        "toolchain": toolchain,
        "mathlib_revision": mathlib_revision,
        "target_module": TARGET_MODULE,
        "audit_file": AUDIT_FILE,
        "theorem": THEOREM,
        "exact_type": EXACT_TYPE,
        "axioms": AXIOMS,
        "build_result": "PASS",
        "exact_type_audit": "PASS",
        "axiom_audit": "PASS",
        "source_files": {
            relative: sha256_file(root / relative)
            for relative in SOURCE_FILES
        },
        "bundle_name": "bundle.tar.gz",
        "bundle_sha256": sha256_file(bundle_path),
        "bundle_bytes": bundle_path.stat().st_size,
        "bundle_files": bundle_files,
        "built_at_utc": dt.datetime.now(dt.timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z"),
        "executor": {
            "kind": "NETCUP_DIRECT",
            "host_id": socket.gethostname(),
            "workspace_id": args.workspace_id,
            "runner_version": os.environ.get("SPINAL_NETCUP_RUNNER_VERSION", ""),
            "os": os.uname().sysname + " " + os.uname().release,
            "architecture": os.uname().machine,
        },
    }

    receipt_bytes = (
        json.dumps(receipt, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    ).encode("utf-8")
    receipt_hmac = hmac.new(
        hmac_key.encode("utf-8"), receipt_bytes, hashlib.sha256
    ).hexdigest()

    (stage / "receipt.json").write_bytes(receipt_bytes)
    (stage / "receipt.hmac").write_text(receipt_hmac + "\n", encoding="utf-8")

    if output.exists():
        raise FinalizationError(
            f"immutable receipt ID already exists and will not be overwritten: {output}"
        )
    output.parent.mkdir(parents=True, exist_ok=True)
    stage.replace(output)

    print("NETCUP_FINAL_PASS=PASS")
    print(f"RECEIPT_ID={args.receipt_id}")
    print(f"SOURCE_COMMIT={source_commit}")
    print(f"SOURCE_TREE={source_tree}")
    print(f"BUNDLE_SHA256={receipt['bundle_sha256']}")
    print(f"OUTPUT={output}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FinalizationError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f"NETCUP_FINAL_PASS=FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
