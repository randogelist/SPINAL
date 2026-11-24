#!/usr/bin/env python3
"""Verify an immutable SPINAL Netcup pass receipt and its compiled bundle.

This script never runs Lean.  It authenticates the Netcup receipt, checks that
it names the exact Git source revision selected by the GitHub workflow, checks
source-file digests, and checks every byte in the binary bundle against the
signed receipt.
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import re
import sys
import tarfile
from pathlib import Path, PurePosixPath
from typing import Any, NoReturn


PASS_SCHEMA = "spinal-netcup-pass-v1"
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
RECEIPT_ID = re.compile(r"^[A-Za-z0-9._-]{1,128}$")


class VerificationError(RuntimeError):
    pass


def fail(message: str) -> NoReturn:
    raise VerificationError(message)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require_string(obj: dict[str, Any], key: str) -> str:
    value = obj.get(key)
    if not isinstance(value, str) or not value:
        fail(f"receipt field {key!r} must be a non-empty string")
    return value


def require_pass(obj: dict[str, Any], key: str) -> None:
    if obj.get(key) != "PASS":
        fail(f"receipt field {key!r} is not PASS")


def safe_member_name(name: str) -> str:
    pure = PurePosixPath(name)
    if not name or pure.is_absolute() or ".." in pure.parts:
        fail(f"unsafe bundle member path: {name!r}")
    normalized = str(pure)
    if normalized != name.rstrip("/"):
        fail(f"non-canonical bundle member path: {name!r}")
    return normalized


def read_regular_tar_files(bundle: Path) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    try:
        with tarfile.open(bundle, mode="r:gz") as archive:
            for member in archive.getmembers():
                name = safe_member_name(member.name)
                if member.isdir():
                    continue
                if not member.isfile():
                    fail(f"bundle contains a non-regular entry: {name}")
                extracted = archive.extractfile(member)
                if extracted is None:
                    fail(f"cannot read bundle member: {name}")
                if name in files:
                    fail(f"duplicate bundle member: {name}")
                files[name] = extracted.read()
    except (tarfile.TarError, OSError) as exc:
        fail(f"cannot read bundle: {exc}")
    return files


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", required=True, type=Path)
    parser.add_argument("--hmac", required=True, type=Path)
    parser.add_argument("--bundle", required=True, type=Path)
    parser.add_argument("--expected-receipt-id", required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--branch", required=True)
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--source-tree", required=True)
    parser.add_argument("--toolchain-file", required=True, type=Path)
    parser.add_argument("--expected-theorem", required=True)
    parser.add_argument("--expected-type", required=True)
    parser.add_argument("--expected-axioms-json", required=True)
    parser.add_argument("--required-source", action="append", default=[])
    parser.add_argument(
        "--hmac-key-env",
        default="NETCUP_RECEIPT_HMAC_KEY",
        help="environment variable containing the receipt authentication key",
    )
    return parser.parse_args()


def verify(args: argparse.Namespace) -> dict[str, Any]:
    if not HEX40.fullmatch(args.source_commit):
        fail("source commit is not a lowercase 40-hex Git SHA")
    if not HEX40.fullmatch(args.source_tree):
        fail("source tree is not a lowercase 40-hex Git SHA")

    receipt_bytes = args.receipt.read_bytes()
    supplied_hmac = args.hmac.read_text(encoding="utf-8").strip().lower()
    if not HEX64.fullmatch(supplied_hmac):
        fail("receipt HMAC must be exactly 64 lowercase hexadecimal characters")

    hmac_key = os.environ.get(args.hmac_key_env)
    if hmac_key is None or len(hmac_key.encode("utf-8")) < 32:
        fail(f"{args.hmac_key_env} must contain at least 32 bytes")
    calculated_hmac = hmac.new(
        hmac_key.encode("utf-8"), receipt_bytes, hashlib.sha256
    ).hexdigest()
    if not hmac.compare_digest(supplied_hmac, calculated_hmac):
        fail("receipt HMAC verification failed")

    try:
        receipt = json.loads(receipt_bytes)
    except json.JSONDecodeError as exc:
        fail(f"receipt is not valid JSON: {exc}")
    if not isinstance(receipt, dict):
        fail("receipt root must be a JSON object")

    if receipt.get("schema") != PASS_SCHEMA:
        fail(f"receipt schema must be {PASS_SCHEMA!r}")

    receipt_id = require_string(receipt, "receipt_id")
    if not RECEIPT_ID.fullmatch(receipt_id):
        fail("receipt_id has an invalid format")
    if receipt_id != args.expected_receipt_id:
        fail("receipt_id does not match the requested Netcup pass")
    if receipt.get("repository") != args.repository:
        fail("receipt repository does not match")
    if receipt.get("branch") != args.branch:
        fail("receipt branch does not match")
    if receipt.get("source_commit") != args.source_commit:
        fail("receipt source_commit does not match the checked-out commit")
    if receipt.get("source_tree") != args.source_tree:
        fail("receipt source_tree does not match the checked-out tree")
    if receipt.get("theorem") != args.expected_theorem:
        fail("receipt theorem does not match the expected endpoint")
    if receipt.get("exact_type") != args.expected_type:
        fail("receipt exact_type does not match the expected endpoint type")

    expected_axioms = json.loads(args.expected_axioms_json)
    if receipt.get("axioms") != expected_axioms:
        fail("receipt axiom list does not match the expected transitive surface")

    toolchain = args.toolchain_file.read_text(encoding="utf-8").strip()
    if receipt.get("toolchain") != toolchain:
        fail("receipt toolchain does not match lean-toolchain")

    require_pass(receipt, "build_result")
    require_pass(receipt, "exact_type_audit")
    require_pass(receipt, "axiom_audit")

    source_files = receipt.get("source_files")
    if not isinstance(source_files, dict) or not source_files:
        fail("receipt source_files must be a non-empty object")
    for path_text in args.required_source:
        if path_text not in source_files:
            fail(f"required source file is absent from receipt: {path_text}")
    for path_text, expected_hash in source_files.items():
        if not isinstance(path_text, str) or not isinstance(expected_hash, str):
            fail("source_files must map strings to SHA-256 strings")
        safe_member_name(path_text)
        if not HEX64.fullmatch(expected_hash):
            fail(f"invalid source SHA-256 for {path_text}")
        source_path = Path(path_text)
        if not source_path.is_file():
            fail(f"receipt names a source file absent from checkout: {path_text}")
        actual_hash = sha256_file(source_path)
        if actual_hash != expected_hash:
            fail(f"source digest mismatch for {path_text}")

    expected_bundle_hash = require_string(receipt, "bundle_sha256")
    if not HEX64.fullmatch(expected_bundle_hash):
        fail("bundle_sha256 is not a SHA-256 digest")
    actual_bundle_hash = sha256_file(args.bundle)
    if actual_bundle_hash != expected_bundle_hash:
        fail("compiled bundle SHA-256 does not match receipt")

    bundle_size = receipt.get("bundle_bytes")
    if not isinstance(bundle_size, int) or bundle_size < 1:
        fail("bundle_bytes must be a positive integer")
    if args.bundle.stat().st_size != bundle_size:
        fail("compiled bundle byte size does not match receipt")

    bundle_manifest = receipt.get("bundle_files")
    if not isinstance(bundle_manifest, dict) or not bundle_manifest:
        fail("receipt bundle_files must be a non-empty object")

    bundle_files = read_regular_tar_files(args.bundle)
    if set(bundle_files) != set(bundle_manifest):
        missing = sorted(set(bundle_manifest) - set(bundle_files))
        extra = sorted(set(bundle_files) - set(bundle_manifest))
        fail(f"bundle manifest mismatch; missing={missing}, extra={extra}")

    for name, expected_hash in bundle_manifest.items():
        if not isinstance(name, str) or not isinstance(expected_hash, str):
            fail("bundle_files must map strings to SHA-256 strings")
        safe_member_name(name)
        if not HEX64.fullmatch(expected_hash):
            fail(f"invalid bundle member SHA-256 for {name}")
        if sha256_bytes(bundle_files[name]) != expected_hash:
            fail(f"bundle member digest mismatch for {name}")

    required_bundle_files = {
        "metadata/source-commit.txt",
        "metadata/source-tree.txt",
        "metadata/lean-toolchain",
        "metadata/lake-manifest.json",
        "logs/build.log",
        "logs/audit.log",
        "binary/Spinal/Spines/Spine_0001/Bottom/ClickedChain.olean",
    }
    absent = sorted(required_bundle_files - set(bundle_files))
    if absent:
        fail(f"bundle omits required files: {absent}")

    def bundle_text(name: str) -> str:
        try:
            return bundle_files[name].decode("utf-8")
        except UnicodeDecodeError as exc:
            fail(f"bundle member {name} is not UTF-8 text: {exc}")

    if bundle_text("metadata/source-commit.txt").strip() != args.source_commit:
        fail("bundle source commit marker does not match")
    if bundle_text("metadata/source-tree.txt").strip() != args.source_tree:
        fail("bundle source tree marker does not match")
    if bundle_text("metadata/lean-toolchain").strip() != toolchain:
        fail("bundle toolchain marker does not match")

    build_log = bundle_text("logs/build.log")
    if "Build completed successfully" not in build_log:
        fail("bundle build log lacks a successful Lake completion receipt")

    audit_log = bundle_text("logs/audit.log")
    if args.expected_theorem not in audit_log:
        fail("bundle audit log does not name the expected theorem")
    for axiom in expected_axioms:
        if axiom not in audit_log:
            fail(f"bundle audit log does not contain expected axiom {axiom}")

    olean_files = sorted(name for name in bundle_files if name.endswith(".olean"))
    if not olean_files:
        fail("bundle contains no compiled .olean files")

    return {
        "schema": PASS_SCHEMA,
        "receipt_id": receipt_id,
        "source_commit": args.source_commit,
        "source_tree": args.source_tree,
        "theorem": args.expected_theorem,
        "exact_type": args.expected_type,
        "axioms": expected_axioms,
        "bundle_sha256": actual_bundle_hash,
        "bundle_bytes": bundle_size,
        "bundle_file_count": len(bundle_files),
        "olean_count": len(olean_files),
        "verdict": "PASS",
    }


def main() -> int:
    args = parse_args()
    try:
        verdict = verify(args)
    except (VerificationError, OSError, json.JSONDecodeError) as exc:
        print(f"NETCUP_PASS_VERIFICATION=FAIL: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(verdict, indent=2, sort_keys=True))
    print("NETCUP_PASS_VERIFICATION=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
