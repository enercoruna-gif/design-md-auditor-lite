import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import check_skill as c  # noqa: E402

GOOD = "---\nname: demo-skill\ndescription: Una descripción suficientemente larga.\n---\n\n# Demo\ncuerpo\n"


class Tests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(c.check(GOOD, "demo-skill"), [])

    def test_no_frontmatter(self):
        self.assertTrue(c.check("# solo cuerpo"))

    def test_bad_name(self):
        self.assertTrue(c.check(GOOD.replace("demo-skill", "Demo Skill")))

    def test_name_mismatch(self):
        self.assertTrue(any("carpeta" in e for e in c.check(GOOD, "otro")))

    def test_short_description(self):
        self.assertTrue(c.check(GOOD.replace("Una descripción suficientemente larga.", "corta")))

    def test_empty_body(self):
        self.assertTrue(any("vacío" in e for e in c.check("---\nname: demo-skill\ndescription: Una descripción suficientemente larga.\n---\n")))

    def test_real_skill(self):
        root = Path(__file__).resolve().parent.parent
        self.assertEqual(c.check((root / "SKILL.md").read_text(encoding="utf-8"), "design-md-auditor-lite"), [])


if __name__ == "__main__":
    unittest.main()
