from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_state
import lock_guard


def test_build_state_generates_files():
    state_md, index_md = build_state.build_state()
    assert "SK-00" in state_md
    assert "SK-01" in index_md
    assert (ROOT / "STATE.md").exists()
    assert (ROOT / ".agents" / "plugins" / "carlos-core" / "skills" / "INDEX.md").exists()


def test_lock_guard_blocks_stable_skill():
    locked_file = str(ROOT / ".agents" / "plugins" / "carlos-core" / "skills" / "orchestrator" / "SKILL.md")
    allowed, msg = lock_guard.check_target_path(locked_file)
    assert not allowed
    assert "BLOCKED: SK-00" in msg


def test_lock_guard_allows_with_unlock_env():
    locked_file = str(ROOT / ".agents" / "plugins" / "carlos-core" / "skills" / "orchestrator" / "SKILL.md")
    allowed, _ = lock_guard.check_target_path(locked_file, unlock_env="SK-00")
    assert allowed


def test_lock_guard_allows_unrelated_file():
    allowed, _ = lock_guard.check_target_path(str(ROOT / "ARCHITECTURE.md"))
    assert allowed
