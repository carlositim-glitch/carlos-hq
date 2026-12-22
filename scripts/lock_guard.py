# [MOD: 2026-12-22 11:40] Hook PreToolUse: protección mecánica de skills STABLE/LOCKED
"""AGY PreToolUse hook that blocks edits to locked paths of STABLE skills."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / ".agents" / "plugins" / "carlos-core" / "skills"


def check_target_path(target_path: str, unlock_env: str = "") -> tuple[bool, str]:
    if not target_path:
        return True, "no target path"
    try:
        resolved = Path(target_path).resolve()
    except Exception:
        return True, "unresolvable path"

    if not SKILLS_DIR.exists():
        return True, "no skills dir"

    for mf in SKILLS_DIR.glob("*/manifest.json"):
        try:
            data = json.loads(mf.read_text(encoding="utf-8"))
        except Exception:
            continue
        if str(data.get("status", "")).upper() not in {"STABLE", "LOCKED"}:
            continue
        sid = str(data.get("id", ""))
        if unlock_env and sid and unlock_env.strip().upper() == sid.upper():
            continue
        skill_root = mf.parent.resolve()
        for rel in data.get("locked_paths", []):
            locked = (skill_root / rel).resolve()
            if resolved == locked or locked in resolved.parents:
                return (
                    False,
                    f"BLOCKED: {sid} ({data.get('name')} v{data.get('version')}) esta en estado {data.get('status')}. "
                    f"Ruta protegida: {rel}. Reutiliza su contrato o autoriza con AGY_UNLOCK_SKILL={sid}.",
                )
    return True, "allowed"


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        payload = json.loads(raw)
    except Exception:
        return 0
    tool_input = payload.get("tool_input") or payload.get("arguments") or {}
    target = tool_input.get("Path") or tool_input.get("path") or ""
    allowed, msg = check_target_path(str(target), os.environ.get("AGY_UNLOCK_SKILL", ""))
    if not allowed:
        print(msg, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
