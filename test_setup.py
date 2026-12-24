import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from setup import preparar


class SetupTest(unittest.TestCase):
    def setUp(self):
        fixture = tempfile.TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        self.base = Path(fixture.name).resolve()
        source = self.base / "source"
        (source / "references").mkdir(parents=True)
        (source / "SKILL.md").write_text("curso")
        (source / "references/modelo.md").write_text("modelo")
        mock = patch("setup.SKILL_SOURCE", source)
        mock.start()
        self.addCleanup(mock.stop)
        self.root = self.base / "Videos IA"
        self.targets = [self.root / f"{d}/skills/destilar-estilo" for d in (".agents", ".claude")]

    def check_skill(self):
        for target in self.targets:
            self.assertEqual((target / "SKILL.md").read_text(), "curso")
            self.assertEqual((target / "references/modelo.md").read_text(), "modelo")

    def test_default_skill(self):
        preparar(self.root)
        self.check_skill()
        for name in ("CLAUDE.md", "AGENTS.md"):
            self.assertIn(".agents/skills/destilar-estilo/SKILL.md",
                          (self.root / name).read_text(encoding="utf-8"))
            self.assertIn("~/.claude/skills/editar-video/studio.mjs open",
                          (self.root / name).read_text(encoding="utf-8"))

    def test_only_skill(self):
        self.root.mkdir()
        (self.root / "AGENTS.md").write_text("personal")
        preparar(self.root, solo_estilo=True)
        (self.targets[0] / "references/modelo.md").unlink()
        preparar(self.root, solo_estilo=True)
        self.check_skill()
        self.assertEqual({p.name for p in self.root.iterdir()}, {".agents", ".claude", "AGENTS.md"})
        self.assertEqual((self.root / "AGENTS.md").read_text(), "personal")

    def test_conflict(self):
        self.targets[1].mkdir(parents=True)
        existing = self.targets[1] / "SKILL.md"
        existing.write_text("personal")
        with self.assertRaises(FileExistsError):
            preparar(self.root, solo_estilo=True)
        self.assertEqual(existing.read_text(), "personal")
        self.assertFalse(self.targets[0].exists())

    def test_no_redirect(self):
        self.root.mkdir()
        try:
            (self.root / ".agents").symlink_to(self.base, target_is_directory=True)
        except OSError:
            self.skipTest("No se pueden crear enlaces en este equipo")
        with self.assertRaises(ValueError):
            preparar(self.root, solo_estilo=True)
        self.assertFalse((self.base / "skills").exists())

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
