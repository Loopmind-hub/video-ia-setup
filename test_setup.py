import tempfile
import unittest
from pathlib import Path
from setup import preparar


class SetupTest(unittest.TestCase):
    def test_default_and_rerun(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Videos IA"
            self.assertTrue(all(p.is_dir() for p in preparar(root)))
            for name in (".env", "CLAUDE.md", "AGENTS.md"):
                (root / name).write_text("conservar")
            preparar(root)
            for name in (".env", "CLAUDE.md", "AGENTS.md"):
                self.assertEqual((root / name).read_text(), "conservar")

    def test_custom(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            paths = [base / name for name in ("mis referencias", "bruto", "resultados")]
            self.assertEqual(preparar(base / "curso", *paths), paths)
            for p in paths:
                self.assertTrue(p.is_dir())
                self.assertIn(str(p), (base / "curso/AGENTS.md").read_text())

    def test_overlapping(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            with self.assertRaises(ValueError):
                preparar(p, p/"x", p/"x/bruto", p/"final")
