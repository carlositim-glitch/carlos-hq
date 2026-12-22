from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_state
import lock_guard


class TestControlPlane(unittest.TestCase):
    def test_build_state_generates_files(self):
        state_md, index_md = build_state.build_state()
        self.assertIn("SK-00", state_md)
        self.assertIn("SK-01", index_md)
        self.assertTrue((ROOT / "STATE.md").exists())
        self.assertTrue((ROOT / ".agents" / "plugins" / "carlos-core" / "skills" / "INDEX.md").exists())

    def test_lock_guard_blocks_stable_skill(self):
        locked_file = str(ROOT / ".agents" / "plugins" / "carlos-core" / "skills" / "orchestrator" / "SKILL.md")
        allowed, msg = lock_guard.check_target_path(locked_file)
        self.assertFalse(allowed)
        self.assertIn("BLOCKED: SK-00", msg)

    def test_lock_guard_allows_with_unlock_env(self):
        locked_file = str(ROOT / ".agents" / "plugins" / "carlos-core" / "skills" / "orchestrator" / "SKILL.md")
        allowed, _ = lock_guard.check_target_path(locked_file, unlock_env="SK-00")
        self.assertTrue(allowed)

    def test_lock_guard_allows_unrelated_file(self):
        allowed, _ = lock_guard.check_target_path(str(ROOT / "ARCHITECTURE.md"))
        self.assertTrue(allowed)


if __name__ == "__main__":
    unittest.main()
