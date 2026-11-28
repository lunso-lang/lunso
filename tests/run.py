#!/usr/bin/env python3
"""Integration tests for lunso CLI."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
LUNSO_CLI = ROOT / "build" / "lunso"
LUNSOC_BIN = ROOT.parent / "lunsoc" / "build" / "lunsoc"


class TestLunsoCli(unittest.TestCase):
    def test_new_check_build_run_and_path(self) -> None:
        env = os.environ.copy()
        if LUNSOC_BIN.exists():
            env["LUNSO"] = str(LUNSOC_BIN)
        env.pop("LUNSO_STD_DIR", None)
        env.pop("LUNSO_STD_OBJ", None)

        with tempfile.TemporaryDirectory() as tmp:
            workdir = Path(tmp)

            # 1. lunso new
            res = subprocess.run([str(LUNSO_CLI), "new", "demo"], cwd=workdir, env=env, text=True, capture_output=True)
            self.assertEqual(res.returncode, 0, res.stderr)
            proj = workdir / "demo"
            self.assertTrue((proj / "lunso.toml").is_file())
            self.assertTrue((proj / "src" / "main.lunso").is_file())
            self.assertTrue((proj / ".gitignore").is_file())

            # 2. lunso check
            res = subprocess.run([str(LUNSO_CLI), "check"], cwd=proj, env=env, text=True, capture_output=True)
            self.assertEqual(res.returncode, 0, res.stderr)

            # 3. lunso build
            res = subprocess.run([str(LUNSO_CLI), "build"], cwd=proj, env=env, text=True, capture_output=True)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertTrue((proj / "build" / "demo").is_file())

            # 4. lunso run
            res = subprocess.run([str(LUNSO_CLI), "run"], cwd=proj, env=env, text=True, capture_output=True)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertEqual(res.stdout.strip(), "Hello, world!")

            # 5. lunso path (with isolated HOME)
            fake_home = workdir / "home"
            fake_home.mkdir()
            path_env = env.copy()
            path_env["HOME"] = str(fake_home)
            path_env["SHELL"] = "/bin/zsh"
            res = subprocess.run([str(LUNSO_CLI), "path"], cwd=workdir, env=path_env, text=True, capture_output=True)
            self.assertEqual(res.returncode, 0, res.stderr)
            zshrc = (fake_home / ".zshrc").read_text()
            self.assertIn(".local/bin", zshrc)

            # Idempotent second call
            res2 = subprocess.run([str(LUNSO_CLI), "path"], cwd=workdir, env=path_env, text=True, capture_output=True)
            self.assertEqual(res2.returncode, 0, res2.stderr)
            self.assertEqual((fake_home / ".zshrc").read_text(), zshrc)


if __name__ == "__main__":
    unittest.main()
