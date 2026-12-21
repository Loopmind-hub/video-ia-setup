import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from setup import preparar


class PresetTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.data = dict(fuentes="R1, muestra",
                         evidencia="R1 00:02.000 cambio de plano",
                         ritmo="R1 cortar al cambiar de idea",
                         encuadre="R1 conservar ojos", texto="R1 sin texto",
                         imagen="R1 plano limpio", audio="R1 voz",
                         excepciones="provisional", control="probar en otro tema")

    def run_helper(self, name="Púlso claro"):
        script = self.root / ".agents/skills/destilar-estilo/scripts/guardar_preset.py"
        recipe = self.root / "mi receta.json"
        recipe.write_text(json.dumps(self.data), encoding="utf-8")
        return subprocess.run([sys.executable, str(script), "--root", str(self.root),
                               "--nombre", name, "--receta", str(recipe)],
                              capture_output=True, text=True)

    def test_fresh_and_reuse(self):
        preparar(self.root)
        result = self.run_helper()
        self.assertEqual(result.returncode, 0, result.stderr)
        skill = "skills/pulso-claro/SKILL.md"
        first = (self.root / ".agents" / skill).read_text(encoding="utf-8")
        self.assertIn("name: pulso-claro", first)
        self.assertIn(self.data["ritmo"], first)
        self.assertNotIn("00:02", first)
        self.assertEqual(first, (self.root / ".claude" / skill).read_text(encoding="utf-8"))
        report = self.root / "biblioteca/estilos/pulso-claro/estilo.md"
        self.assertIn("00:02", report.read_text(encoding="utf-8"))
        self.assertNotEqual(self.run_helper("pulso claro").returncode, 0)

    def test_upgrade_and_conflict(self):
        preparar(self.root, solo_estilo=True)
        target = self.root / ".claude/skills/pulso-claro"
        target.mkdir()
        self.assertNotEqual(self.run_helper().returncode, 0)
        self.assertFalse((self.root / "biblioteca").exists())
        self.assertFalse((self.root / ".agents/skills/pulso-claro").exists())
        self.assertEqual(self.run_helper("Mi estilo 2").returncode, 0)

    def test_invalid_inputs(self):
        preparar(self.root, solo_estilo=True)
        for name in ("../", "destilar-estilo", "CON", "a" * 65):
            self.assertNotEqual(self.run_helper(name).returncode, 0)
        self.data["evidencia"] = "sin observar"
        self.assertNotEqual(self.run_helper().returncode, 0)
        self.assertFalse((self.root / "biblioteca").exists())
