import csv
import io
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"


def run(script, *args):
    return subprocess.run([sys.executable, str(SKILLS / script), *map(str, args)],
                          capture_output=True, text=True)


class TempCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def file(self, name, text):
        path = self.dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path


class SkillFiles(unittest.TestCase):
    def test_frontmatter_and_references(self):
        folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
        names = {p.name for p in folders}
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for folder in folders:
            with self.subTest(folder.name):
                text = (folder / "SKILL.md").read_text(encoding="utf-8")
                m = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---\n", text)
                self.assertTrue(m)
                self.assertEqual(m[1], folder.name)
                self.assertLessEqual(len(m[2]), 1024)
                self.assertNotIn(": ", m[2])  # would break unquoted YAML
                self.assertIn(f"skills/{folder.name}/SKILL.md", readme)
                for ref in re.findall(r"(?:scripts|references|assets)/[\w./-]+", text):
                    self.assertTrue((folder / ref).exists(), ref)
        for name in re.findall(r"\(skills/([\w-]+)/SKILL\.md\)", readme):
            self.assertIn(name, names)


class IdeaId(TempCase):
    script = "idea-ledger/scripts/idea_id.py"

    def test_names(self):
        r = run(self.script, "names", "DC007", "--slug", "noshows", "--format", "video", "--version", 2,
                "--url", "https://example.com/p?x=1&c=OLD", "--source", "meta", "--medium", "paid")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("DC007_noshows_video_v2", r.stdout)
        self.assertIn("https://example.com/p?x=1&c=DC007\n", r.stdout)
        self.assertIn("utm_campaign=DC007", r.stdout)

    def test_bad_id(self):
        r = run(self.script, "names", "dc7", "--slug", "a", "--format", "b", "--url", "https://e.com",
                "--source", "s", "--medium", "m")
        self.assertNotEqual(r.returncode, 0)

    def test_tag_never_guesses(self):
        ledger = self.file("ledger.csv", "idea\nDC007\nDC008\n")
        ads = self.file("ads.csv", "ad_name\nDC007_a_video_v1\nsummer sale\nDC007 vs DC008\nZZ999_x\nXDC0071\n")
        r = run(self.script, "tag", ads, "--column", "ad_name", "--ledger", ledger)
        got = [row["idea"] for row in csv.DictReader(io.StringIO(r.stdout))]
        self.assertEqual(got, ["DC007"] + ["unknown"] * 4)


class VerifyQuotes(TempCase):
    script = "customer-research/scripts/verify_quotes.py"

    def test_exact_and_invented(self):
        self.file("src/a.txt", "Honestly, I\u2019m chasing\n patients every Monday.")
        self.file("secret.txt", "outside")
        good = self.file("good.csv", "quote,file\nI'm chasing patients every Monday.,a.txt\n")
        self.assertEqual(run(self.script, good, "--sources", self.dir / "src").returncode, 0)
        bad = self.file("bad.csv", "quote,file\nI chase patients on Mondays.,a.txt\noutside,../secret.txt\n,a.txt\n")
        r = run(self.script, bad, "--sources", self.dir / "src")
        self.assertEqual(r.returncode, 1)
        self.assertEqual(r.stdout.count("FAIL"), 3)

    def test_warns_on_one_loud_source(self):
        self.file("src/a.txt", "one two three four five")
        self.file("src/b.txt", "six")
        q = self.file("q.csv", "quote,file\none,a.txt\ntwo,a.txt\nthree,a.txt\nfour,a.txt\nsix,b.txt\n")
        self.assertIn("WARN a.txt", run(self.script, q, "--sources", self.dir / "src").stdout)


class AdRules(TempCase):
    script = "ad-budget-rules/scripts/ad_rules.py"

    def test_every_rule(self):
        cases = {"new": (100, 0, "WAIT"), "dead": (120, 0, "PAUSE"), "dear": (170, 2, "PAUSE"),
                 "twice": (160, 2, "KEEP"), "ok": (200, 4, "KEEP"), "star": (390, 10, "ASK FOR BUDGET"),
                 "level": (400, 10, "KEEP"), "faststar": (100, 12, "ASK FOR BUDGET")}
        ads = self.file("ads.csv", "ad_name,spend,signups\n" +
                        "".join(f"{k},{s},{n}\n" for k, (s, n, _) in cases.items()))
        r = run(self.script, ads, "--target", 40)
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = {line.split()[0]: line for line in r.stdout.splitlines()}
        for name, (_, _, action) in cases.items():
            self.assertIn(f" {action} ", lines[name], name)

    def test_bad_input(self):
        ads = self.file("ads.csv", "ad_name,spend,signups\na,nan,1\n")
        self.assertNotEqual(run(self.script, ads, "--target", 40).returncode, 0)
        self.assertNotEqual(run(self.script, ads, "--target", 0).returncode, 0)


class Visibility(TempCase):
    def test_summary(self):
        log = self.file("a.csv", "date,assistant,question_id,named,named_instead,cited_sites\n"
                        "2026-12-07,Claude,1,1,,reddit.com\n"
                        "2026-12-07,Gemini,1,0,Rival,Reddit.com;g2.com\n")
        r = run("ai-visibility-tracker/scripts/summarise.py", log)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("50%  (1 of 2)", r.stdout)
        self.assertIn("1 / 2    reddit.com", r.stdout)
        self.assertIn("too early", r.stdout)


if __name__ == "__main__":
    unittest.main()
