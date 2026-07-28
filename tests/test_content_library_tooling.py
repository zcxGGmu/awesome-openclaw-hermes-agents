import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ContentLibraryToolingTests(unittest.TestCase):
    def run_script(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["python", *args],
            cwd=ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )

    def test_build_indexes_generates_source_and_type_indexes(self):
        result = self.run_script("scripts/build_indexes.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

        by_source = ROOT / "docs" / "indexes" / "by-source.md"
        use_cases = ROOT / "docs" / "indexes" / "use-cases.md"
        agent_templates = ROOT / "docs" / "indexes" / "agent-templates.md"
        self.assertTrue(by_source.exists())
        self.assertTrue(use_cases.exists())
        self.assertTrue(agent_templates.exists())

        source_text = by_source.read_text(encoding="utf-8")
        self.assertIn("0xNyk/awesome-hermes-agent", source_text)
        self.assertIn("content/00-ecosystem-guides/hermes-agent/README.md", source_text)
        self.assertIn("mergisi/awesome-openclaw-agents", source_text)
        self.assertIn("content/20-agent-templates/openclaw/", source_text)

    def test_markdown_link_validator_accepts_moved_links(self):
        result = self.run_script("scripts/validate_markdown_links.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        output = result.stdout + result.stderr
        self.assertIn("Markdown links OK", output)
        self.assertIn("moved-but-resolvable", output)

    def test_generated_freshness_check_passes_after_rebuild(self):
        build_indexes = self.run_script("scripts/build_indexes.py")
        self.assertEqual(build_indexes.returncode, 0, build_indexes.stdout + build_indexes.stderr)
        result = self.run_script("scripts/check_generated_fresh.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Generated files fresh", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
