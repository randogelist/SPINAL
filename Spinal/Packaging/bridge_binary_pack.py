#!/usr/bin/env python3
"""SPINAL endpoint-to-endpoint bridge binary packer.

This program performs only filesystem, manifest, archive, and SHA-256 checks.
It never invokes Lean or Lake. Compilation, exact-type checking, and axiom
inspection must already have been performed by the authorized final CI job.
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
BRIDGE_ID_RE = re.compile(r"BR[0-9]{6}")
COMMIT_RE = re.compile(r"[0-9a-f]{40}")


def reject(message: str) -> None:
    raise SystemExit("SPINAL_BRIDGE_BINARY_REJECTED: " + message)


def canonical_json(data: Any) -> str:
    return json.dumps(data, indent=2, sort_keys=True) + "\n"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative(path: str) -> PurePosixPath:
    value = PurePosixPath(path)
    if (
        not path
        or value.is_absolute()
        or value.as_posix() != path
        or any(part in ("", ".", "..") for part in value.parts)
    ):
        reject("unsafe relative path: " + path)
    return value


def normalized_type(value: str) -> str:
    return " ".join(value.replace("→", "->").split())


def module_path(module: str) -> Path:
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*", module):
        reject("invalid Lean module name: " + module)
    return Path(*module.split("."))


def read_contract(path: Path, *, allow_placeholders: bool = False) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != CONTRACT_SCHEMA:
        reject("unsupported contract schema")
    bridge_id = data.get("bridge_id", "")
    version = data.get("version")
    if not BRIDGE_ID_RE.fullmatch(bridge_id):
        reject("invalid bridge ID")
    if not isinstance(version, int) or version < 1:
        reject("invalid bridge version")
    if data.get("call_id") != f"{bridge_id}@{version}":
        reject("call ID does not match bridge ID and version")

    source = data["source"]
    destination = data["destination"]
    bridge = data["bridge"]
    expected_type = f"{source['declaration']} -> {destination['declaration']}"
    if normalized_type(bridge["exact_type"]) != normalized_type(expected_type):
        reject("bridge type is not the exact source-to-destination signature")
    if source["declaration"] == destination["declaration"]:
        reject("source and destination declarations must differ")

    pins = data["pins"]
    if not allow_placeholders:
        serialized = canonical_json(data)
        if "<" in serialized or ">" in serialized:
            reject("unresolved contract placeholder")
        if not COMMIT_RE.fullmatch(pins.get("source_commit", "")):
            reject("source commit is not a 40-hex revision")
    if set(data["trust"]["allowed_axioms"]) != ALLOWED_AXIOMS:
        reject("axiom policy changed")
    for key in ("interface_source",):
        safe_relative(source[key])
        safe_relative(destination[key])
    safe_relative(bridge["source_file"])
    safe_relative(bridge["audit_file"])
    for item in data.get("support_source_files", []):
        safe_relative(item)
    for module in data["compiled_modules"]:
        module_path(module)
    return data


def parse_audit(path: Path, contract: dict[str, Any]) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if "sorryAx" in text or "error:" in text:
        reject("audit log contains sorryAx or Lean errors")
    theorem = contract["bridge"]["theorem"]
    if theorem not in text:
        reject("bridge theorem absent from audit log")
    expected = normalized_type(contract["bridge"]["exact_type"])
    if expected not in normalized_type(text):
        reject("exact bridge type absent from audit log")
    reports = re.findall(r"depends on axioms:\s*\[([^\]]*)\]", text)
    if not reports:
        reject("missing transitive axiom report")
    matched: set[str] | None = None
    for report in reports:
        axioms = {item.strip().strip("'`\"") for item in report.split(",") if item.strip()}
        if axioms == ALLOWED_AXIOMS:
            matched = axioms
            break
    if matched is None:
        reject("no audit report matches the allowed axiom set")
    return sorted(matched)


def copy_file(source: Path, destination: Path) -> None:
    if source.is_symlink() or not source.is_file():
        reject("missing or symlinked input: " + str(source))
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


def collect_compiled(project_root: Path, payload: Path, contract: dict[str, Any]) -> list[str]:
    library = project_root / ".lake" / "build" / "lib" / "lean"
    collected: list[str] = []
    for module in contract["compiled_modules"]:
        relative = module_path(module)
        found_olean = False
        found_ilean = False
        for suffix in (".olean", ".ilean"):
            source = library / (str(relative) + suffix)
            if source.exists():
                destination = payload / "compiled" / (str(relative) + suffix)
                copy_file(source, destination)
                collected.append(destination.relative_to(payload).as_posix())
                found_olean = found_olean or suffix == ".olean"
                found_ilean = found_ilean or suffix == ".ilean"
        if not found_olean or not found_ilean:
            reject("compiled module lacks .olean or .ilean: " + module)
    return sorted(collected)


def deterministic_tar_gz(payload: Path, archive: Path) -> None:
    files = sorted(path for path in payload.rglob("*") if path.is_file())
    with archive.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0, compresslevel=6) as zipped:
            with tarfile.open(fileobj=zipped, mode="w", format=tarfile.PAX_FORMAT) as tar:
                for path in files:
                    relative = path.relative_to(payload).as_posix()
                    info = tar.gettarinfo(str(path), arcname=relative)
                    info.uid = 0
                    info.gid = 0
                    info.uname = ""
                    info.gname = ""
                    info.mtime = 0
                    with path.open("rb") as stream:
                        tar.addfile(info, stream)


def payload_file_map(payload: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for path in sorted(item for item in payload.rglob("*") if item.is_file()):
        relative = path.relative_to(payload).as_posix()
        safe_relative(relative)
        if path.is_symlink():
            reject("payload contains symlink: " + relative)
        result[relative] = {"sha256": sha256(path), "bytes": path.stat().st_size}
    return result


def pack(args: argparse.Namespace) -> None:
    if os.getenv("GITHUB_ACTIONS") != "true":
        reject("packaging is permitted only inside GitHub Actions CI")
    contract_path = args.contract.resolve()
    root = args.project_root.resolve()
    output = args.output.resolve()
    contract = read_contract(contract_path)
    axioms = parse_audit(args.audit_log.resolve(), contract)
    if output.exists() and any(output.iterdir()):
        reject("package destination is not empty")
    output.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="spinal-bridge-payload-") as temp:
        payload = Path(temp) / "payload"
        payload.mkdir()
        source = contract["source"]
        destination = contract["destination"]
        bridge = contract["bridge"]
        copy_file(root / source["interface_source"], payload / "PART1_SOURCE_ENDPOINT" / "SourceEndpoint.lean")
        copy_file(root / bridge["source_file"], payload / "PART2_EXACT_BRIDGE" / "Bridge.lean")
        copy_file(root / bridge["audit_file"], payload / "PART2_EXACT_BRIDGE" / "ExactAudit.lean")
        copy_file(root / destination["interface_source"], payload / "PART3_DESTINATION_ENDPOINT" / "DestinationEndpoint.lean")
        for relative in contract.get("support_source_files", []):
            copy_file(root / relative, payload / "SUPPORT" / safe_relative(relative))
        compiled = collect_compiled(root, payload, contract)

        evidence_inputs = {
            "build.log": args.build_log.resolve(),
            "type-and-axiom-audit.log": args.audit_log.resolve(),
            "compiler.log": args.compiler_log.resolve(),
            "lake-manifest.json": args.lake_manifest.resolve(),
        }
        for name, source_path in evidence_inputs.items():
            copy_file(source_path, payload / "evidence" / name)
        shutil.copyfile(contract_path, payload / "contract.json")

        trace = {
            "schema": PACKAGE_SCHEMA,
            "call_id": contract["call_id"],
            "source": source,
            "bridge": bridge,
            "destination": destination,
            "compiled_objects": compiled,
            "transitive_axioms": axioms,
            "pins": contract["pins"],
        }
        (payload / "trace.json").write_text(canonical_json(trace), encoding="utf-8")
        files = payload_file_map(payload)

        base = f"{contract['bridge_id']}-v{contract['version']}"
        archive = output / f"{base}.tar.gz"
        deterministic_tar_gz(payload, archive)
        archive_hash = sha256(archive)
        manifest = {
            "schema": PACKAGE_SCHEMA,
            "kind": "endpoint-to-endpoint-lean-bridge",
            "bridge_id": contract["bridge_id"],
            "version": contract["version"],
            "call_id": contract["call_id"],
            "exact_type": bridge["exact_type"],
            "bridge_theorem": bridge["theorem"],
            "source": source,
            "destination": destination,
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
    verify_package(output)
    print("SPINAL_BRIDGE_BINARY_PACKAGE=PASS")
    print("CALL_ID=" + contract["call_id"])
    print("ARCHIVE_SHA256=" + archive_hash)


def verify_package(output: Path) -> None:
    output = output.resolve()
    manifests = sorted(output.glob("BR[0-9][0-9][0-9][0-9][0-9][0-9]-v*.manifest.json"))
    if len(manifests) != 1:
        reject("expected exactly one bridge manifest")
    manifest = json.loads(manifests[0].read_text(encoding="utf-8"))
    if manifest.get("schema") != PACKAGE_SCHEMA:
        reject("package schema mismatch")
    archive = output / manifest["archive"]
    if not archive.is_file() or archive.is_symlink():
        reject("archive missing or symlinked")
    if sha256(archive) != manifest["archive_sha256"]:
        reject("archive digest mismatch")
    checksum = output / (archive.name.removesuffix(".tar.gz") + ".sha256")
    if checksum.read_text(encoding="utf-8").strip() != f"{manifest['archive_sha256']}  {archive.name}":
        reject("checksum receipt mismatch")

    with tempfile.TemporaryDirectory(prefix="spinal-bridge-verify-") as temp:
        destination = Path(temp)
        with tarfile.open(archive, "r:gz") as tar:
            members = tar.getmembers()
            for member in members:
                safe_relative(member.name)
                if member.issym() or member.islnk() or not member.isfile():
                    reject("archive contains non-regular member: " + member.name)
                target = (destination / member.name).resolve()
                if destination.resolve() not in target.parents:
                    reject("archive member escapes extraction root")
            tar.extractall(destination, filter="data")
        actual = payload_file_map(destination)
        if actual != manifest["files"]:
            reject("archive members differ from manifest")
        compiled = manifest["files"]
        for module in manifest["pins"].get("compiled_modules", []):
            relative = module_path(module).as_posix()
            if f"compiled/{relative}.olean" not in compiled or f"compiled/{relative}.ilean" not in compiled:
                reject("manifest lacks compiled pair for " + module)
    print("SPINAL_BRIDGE_BINARY_VERIFY=PASS")


def preflight(path: Path) -> None:
    read_contract(path.resolve(), allow_placeholders=True)
    print("SPINAL_BRIDGE_BINARY_STATIC_CONTRACT=PASS")


def main() -> None:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    pre = commands.add_parser("preflight")
    pre.add_argument("contract", type=Path)
    package = commands.add_parser("pack")
    package.add_argument("--contract", required=True, type=Path)
    package.add_argument("--project-root", required=True, type=Path)
    package.add_argument("--audit-log", required=True, type=Path)
    package.add_argument("--build-log", required=True, type=Path)
    package.add_argument("--compiler-log", required=True, type=Path)
    package.add_argument("--lake-manifest", required=True, type=Path)
    package.add_argument("--output", required=True, type=Path)
    verify = commands.add_parser("verify")
    verify.add_argument("package", type=Path)
    args = parser.parse_args()
    if args.command == "preflight":
        preflight(args.contract)
    elif args.command == "pack":
        pack(args)
    else:
        verify_package(args.package)


if __name__ == "__main__":
    main()
