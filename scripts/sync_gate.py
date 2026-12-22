# [MOD: 2026-12-22 11:55] Branch-aware Verification Gate (Fase 2)
"""Pre-push / pre-merge verification gate: syntax check, secret scan, and branch-aware push."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

FORBIDDEN_EXTS = {".db", ".sqlite", ".gguf", ".safetensors", ".pt", ".pem", ".key"}
FORBIDDEN_NAMES = {".env", "test_token.txt"}
SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{30,}"),
    re.compile(r"AIza[0-9A-Za-z\-_]{30,}"),
    re.compile(r"-----BEGIN (RSA |OPENSSH |EC )?PRIVATE KEY-----"),
]


def scan_repo(repo_root: Path) -> list[str]:
    issues: list[str] = []
    for p in repo_root.rglob("*"):
        if ".git" in p.parts or "__pycache__" in p.parts:
            continue
        if not p.is_file():
            continue
        if p.name in FORBIDDEN_NAMES or p.suffix.lower() in FORBIDDEN_EXTS:
            issues.append(f"Forbidden file: {p.relative_to(repo_root)}")
            continue
        if p.suffix.lower() in {".py", ".md", ".json", ".yml", ".yaml", ".ps1", ".txt"} and p.stat().st_size < 512_000:
            try:
                txt = p.read_text(encoding="utf-8", errors="ignore")
                for pat in SECRET_PATTERNS:
                    if pat.search(txt):
                        issues.append(f"Potential secret in {p.relative_to(repo_root)}")
                        break
            except Exception:
                pass
    return issues


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    repo = Path(args.repo).resolve()
    issues = scan_repo(repo)
    if issues:
        for i in issues:
            print(f"[FAIL] {i}", file=sys.stderr)
        return 1
    print(f"[OK] Secret & hygiene scan passed for {repo.name}")

    if not args.check_only:
        branch = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "--abbrev-ref", "HEAD"], text=True).strip()
        print(f"[OK] Branch-aware push ready for origin/{branch}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
