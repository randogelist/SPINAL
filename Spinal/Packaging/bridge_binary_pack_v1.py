#!/usr/bin/env python3
"""Package and verify one frozen endpoint-to-endpoint Lean bridge.

This script never invokes Lean or Lake. Authorized final CI must compile and
produce the exact-type/axiom audit before calling `pack`.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import tarfile
import tempfile
from typing import Any

CONTRACT_SCHEMA = "SPINAL_BRIDGE_BINARY_CONTRACT_V1"
PACKAGE_SCHEMA = "SPINAL_BRIDGE_BINARY_V1"
INDEX_SCHEMA = "SPINAL_BRIDGE_INDEX_ENTRY_V1"
ALLOWED_AXIOMS = {"Classical.choice", "Quot.sound", "propext"}
BRIDGE_ID = re.compile(r"BR[0-9]{6}")
COMMIT = re.compile(r"[0-9a-f]{40}")
MODULE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*")


def reject(reason: str) -> None:
    raise SystemExit("SPINAL_BRIDGE_BINARY_REJECTED: " + reason)


def canonical_json(value: Any) -> str:
    return json.dumps(value, indent=2, sort_keys=True) + "\n"


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_path(text: str) -> PurePosixPath:
    value = PurePosixPath(text)
    if (
        not text
        or value.is_absolute()
        or value.as_posix() != text
        or any(part in ("", ".", "..") for part in value.parts)
    ):
        reject("unsafe path: " + text)
    return value


def module_path(name: str) -> Path:
    if not MODULE.fullmatch(name):
        reject("invalid module: " + name)
    return Path(*name.split("."))


def normalized(text: str) -> str:
    return " ".join(text.replace("→", "->").split())


def read_contract(path: Path, placeholders: bool = False) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != CONTRACT_SCHEMA:
        reject("contract schema mismatch")
    bridge_id = data.get("bridge_id", "")
    version = data.get("version")
    if not BRIDGE_ID.fullmatch(bridge_id):
        reject("invalid bridge ID")
    if not isinstance(version, int) or version < 1:
        reject("invalid version")
    if data.get("call_id") != f"{bridge_id}@{version}":
        reject("call ID mismatch")

    source = data["source"]
    destination = data["destination"]
    bridge = data["bridge"]
    expected = f"{source['declaration']} -> {destination['declaration']}"
    if normalized(bridge["exact_type"]) != normalized(expected):
        reject("exact bridge type is not SOURCE -> DESTINATION")
    if source["declaration"] == destination["declaration"]:
        reject("source and destination are identical")
    for item in (
        source["interface_source"],
        destination["interface_source"],
        bridge["source_file"],
        bridge["audit_file"],
        *data.get("support_source_files", []),
    ):
        safe_path(item)
    for name in data["compiled_modules"]:
        module_path(name)
    if set(data["trust"]["allowed_axioms"]) != ALLOWED_AXIOMS:
        reject("axiom policy mismatch")
    if not placeholders:
        serialized = canonical_json(data)
        if "<" in serialized or ">" in serialized:
            reject("unresolved placeholder")
        if not COMMIT.fullmatch(data["pins"].get("source_commit", "")):
            reject("invalid source commit")
    return data


def parse_audit(path: Path, contract: dict[str, Any]) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if "sorryAx" in text or "error:" in text:
        reject("audit contains sorryAx or Lean errors")
    if contract["bridge"]["theorem"] not in text:
        reject("theorem absent from audit")
    if normalized(contract["bridge"]["exact_type"]) not in normalized(text):
        reject("exact type absent from audit")
    reports = re.findall(r"depends on axioms:\s*\[([^\]]*)\]", text)
    for report in reports:
        axioms = {x.strip().strip("'`\"") for x in report.split(",") if x.strip()}
        if axioms == ALLOWED_AXIOMS:
            return sorted(axioms)
    reject("no matching transitive axiom report")


def copy_regular(source: Path, destination: Path) -> None:
    if source.is_symlink() or not source.is_file():
        reject("missing or symlinked input: " + str(source))
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


def file_map(root: Path) -> dict[str, dict[str, Any]]:
    output: dict[str, dict[str, Any]] = {}
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        relative = path.relative_to(root).as_posix()
        safe_path(relative)
        if path.is_symlink():
            reject("symlink in package: " + relative)
        output[relative] = {"sha256": digest(path), "bytes": path.stat().st_size}
    return output


def collect_compiled(project: Path, payload: Path, modules: list[str]) -> list[str]:
    library = project / ".lake" / "build" / "lib" / "lean"
    output: list[str] = []
    for name in modules:
        relative = module_path(name)
        for suffix in (".olean", ".ilean"):
            source = library / (relative.as_posix() + suffix)
            destination = payload / "compiled" / (relative.as_posix() + suffix)
            copy_regular(source, destination)
            output.append(destination.relative_to(payload).as_posix())
    return sorted(output)


def make_archive(payload: Path, archive: Path) -> None:
    with archive.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0, compresslevel=6) as gz:
            with tarfile.open(fileobj=gz, mode="w", format=tarfile.PAX_FORMAT) as tar:
                for path in sorted(item for item in payload.rglob("*") if item.is_file()):
                    relative = path.relative_to(payload).as_posix()
                    info = tar.gettarinfo(str(path), arcname=relative)
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""
                    info.mtime = 0
                    with path.open("rb") as stream:
                        tar.addfile(info, stream)


def pack(args: argparse.Namespace) -> None:
    if os.getenv("GITHUB_ACTIONS") != "true":
        reject("pack is authorized only in GitHub Actions")
    contract_path = args.contract.resolve()
    project = args.project_root.resolve()
    output = args.output.resolve()
    contract = read_contract(contract_path)
    axioms = parse_audit(args.audit_log.resolve(), contract)
    if output.exists() and any(output.iterdir()):
        reject("nonempty output directory")
    output.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="spinal-bridge-") as temp:
        payload = Path(temp) / "payload"
        payload.mkdir()
        source = contract["source"]
        destination = contract["destination"]
        bridge = contract["bridge"]
        copy_regular(project / source["interface_source"], payload / "PART1_SOURCE_ENDPOINT/SourceEndpoint.lean")
        copy_regular(project / bridge["source_file"], payload / "PART2_EXACT_BRIDGE/Bridge.lean")
        copy_regular(project / bridge["audit_file"], payload / "PART2_EXACT_BRIDGE/ExactAudit.lean")
        copy_regular(project / destination["interface_source"], payload / "PART3_DESTINATION_ENDPOINT/DestinationEndpoint.lean")
        for relative in contract.get("support_source_files", []):
            copy_regular(project / relative, payload / "SUPPORT" / safe_path(relative))
        compiled = collect_compiled(project, payload, contract["compiled_modules"])
        for name, path in {
            "build.log": args.build_log,
            "type-and-axiom-audit.log": args.audit_log,
            "compiler.log": args.compiler_log,
            "lake-manifest.json": args.lake_manifest,
        }.items():
            copy_regular(path.resolve(), payload / "evidence" / name)
        shutil.copyfile(contract_path, payload / "contract.json")
        trace = {
            "schema": PACKAGE_SCHEMA,
            "call_id": contract["call_id"],
            "source": source,
            "bridge": bridge,
            "destination": destination,
            "compiled_modules": contract["compiled_modules"],
            "compiled_objects": compiled,
            "transitive_axioms": axioms,
            "pins": contract["pins"],
        }
        (payload / "trace.json").write_text(canonical_json(trace), encoding="utf-8")
        files = file_map(payload)
        base = f"{contract['bridge_id']}-v{contract['version']}"
        archive = output / f"{base}.tar.gz"
        make_archive(payload, archive)
        archive_hash = digest(archive)
        manifest = {
            "schema": PACKAGE_SCHEMA,
            "kind": "endpoint-to-endpoint-lean-bridge",
            "bridge_id": contract["bridge_id"],
            "version": contract["version"],
            "call_id": contract["call_id"],
            "source": source,
            "destination": destination,
            "bridge_theorem": bridge["theorem"],
            "exact_type": bridge["exact_type"],
            "compiled_modules": contract["compiled_modules"],
            "pins": contract["pins"],
            "transitive_axioms": axioms,
            "canonical_lean_delta": contract["line_delta"],
            "archive": archive.name,
            "archive_sha256": archive_hash,
            "files": files,
            "github": {
                "repository": os.environ.get("GITHUB_REPOSITORY"),
                "sha": os.environ.get("GITHUB_SHA"),
                "run_id": os.environ.get("GITHUB_RUN_ID"),
                "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
                "workflow": os.environ.get("GITHUB_WORKFLOW"),
            },
            "status": "PACKAGE_VERIFIED",
        }
        manifest_path = output / f"{base}.manifest.json"
        manifest_path.write_text(canonical_json(manifest), encoding="utf-8")
        (output / f"{base}.sha256").write_text(f"{archive_hash}  {archive.name}\n", encoding="utf-8")
        index = {
            "schema": INDEX_SCHEMA,
            "call_id": contract["call_id"],
            "bridge_id": contract["bridge_id"],
            "version": contract["version"],
            "source_node_id": source["node_id"],
            "source_declaration": source["declaration"],
            "destination_node_id": destination["node_id"],
            "destination_declaration": destination["declaration"],
            "bridge_theorem": bridge["theorem"],
            "exact_type": bridge["exact_type"],
            "source_commit": contract["pins"]["source_commit"],
            "archive_sha256": archive_hash,
            "manifest": manifest_path.name,
            "binary_protocol": PACKAGE_SCHEMA,
            "package_verification": "PASS",
            "ci_trigger_status": "CI_RUNNING_INDEX_PENDING",
            "status": "PACKAGE_VERIFIED_NOT_YET_CALLABLE",
        }
        (output / f"{base}.index.base.json").write_text(canonical_json(index), encoding="utf-8")
    verify(output)
    print("SPINAL_BRIDGE_BINARY_PACKAGE=PASS")
    print("CALL_ID=" + contract["call_id"])
    print("ARCHIVE_SHA256=" + archive_hash)


def verify(output: Path) -> None:
    output = output.resolve()
    manifests = sorted(output.glob("BR??????-v*.manifest.json"))
    if len(manifests) != 1:
        reject("expected one manifest")
    manifest = json.loads(manifests[0].read_text(encoding="utf-8"))
    if manifest.get("schema") != PACKAGE_SCHEMA:
        reject("package schema mismatch")
    archive = output / manifest["archive"]
    if archive.is_symlink() or not archive.is_file() or digest(archive) != manifest["archive_sha256"]:
        reject("archive missing or digest mismatch")
    checksum = output / (archive.name.removesuffix(".tar.gz") + ".sha256")
    if checksum.read_text(encoding="utf-8").strip() != f"{manifest['archive_sha256']}  {archive.name}":
        reject("checksum receipt mismatch")
    with tempfile.TemporaryDirectory(prefix="spinal-bridge-verify-") as temp:
        root = Path(temp).resolve()
        with tarfile.open(archive, "r:gz") as tar:
            for member in tar.getmembers():
                safe_path(member.name)
                if not member.isfile() or member.issym() or member.islnk():
                    reject("non-regular archive member: " + member.name)
                target = (root / member.name).resolve()
                if root not in target.parents:
                    reject("archive member escapes root")
            tar.extractall(root, filter="data")
        if file_map(root) != manifest["files"]:
            reject("archive contents differ from manifest")
        for name in manifest["compiled_modules"]:
            relative = module_path(name).as_posix()
            for suffix in (".olean", ".ilean"):
                if f"compiled/{relative}{suffix}" not in manifest["files"]:
                    reject("missing compiled object: " + name + suffix)
    print("SPINAL_BRIDGE_BINARY_VERIFY=PASS")


def main() -> None:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    preflight = commands.add_parser("preflight")
    preflight.add_argument("contract", type=Path)
    package = commands.add_parser("pack")
    package.add_argument("--contract", required=True, type=Path)
    package.add_argument("--project-root", required=True, type=Path)
    package.add_argument("--audit-log", required=True, type=Path)
    package.add_argument("--build-log", required=True, type=Path)
    package.add_argument("--compiler-log", required=True, type=Path)
    package.add_argument("--lake-manifest", required=True, type=Path)
    package.add_argument("--output", required=True, type=Path)
    verify_command = commands.add_parser("verify")
    verify_command.add_argument("package", type=Path)
    args = parser.parse_args()
    if args.command == "preflight":
        read_contract(args.contract.resolve(), placeholders=True)
        print("SPINAL_BRIDGE_BINARY_STATIC_CONTRACT=PASS")
    elif args.command == "pack":
        pack(args)
    else:
        verify(args.package)


if __name__ == "__main__":
    main()
