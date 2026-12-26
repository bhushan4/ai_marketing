import csv
import importlib.util
import io
import json
import re
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from socketserver import TCPServer
from unittest import mock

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


class ToSources(TempCase):
    script = "market-data/scripts/to_sources.py"
    data = """{"meta": [{"k": 1}], "data": {"reviews": [
        {"text": "I got tired of deciding. Mail jo.b@example.co.uk", "stars": 2, "user": {"name": "Jo Bloggs"}},
        {"text": "i got tired of  deciding. Mail jo.b@example.co.uk", "stars": 1},
        {"text": "Call +1 (555) 010-9999 or @jo_b, since 2026-12-26", "stars": 5}, {"text": null}]}}"""

    def test_lists_fields_without_writing(self):
        r = run(self.script, self.file("r.json", self.data), "--platform", "tp", "--out", self.dir / "s")
        self.assertIn("data.reviews: 4 items; fields: stars, text, user.name", r.stdout)
        self.assertFalse((self.dir / "s").exists())

    def test_convert_masks_dedupes_and_verifies(self):
        args = (self.script, self.file("r.json", self.data), "--platform", "tp", "--out", self.dir / "s",
                "--text", "text", "--rating", "stars")
        self.assertIn("2 written, 1 repeats skipped, 1 without text", run(*args).stdout)
        self.assertIn("0 written, 3 repeats", run(*args).stdout)
        files = sorted((self.dir / "s").glob("*.txt"))
        text = "".join(f.read_text(encoding="utf-8") for f in files)
        self.assertIn("Mail [email]", text)
        self.assertIn("Call [phone] or [handle], since 2026-12-26", text)
        index = (self.dir / "s/index.csv").read_text(encoding="utf-8")
        self.assertNotIn("Bloggs", text + index)
        source = next(f.name for f in files if "deciding" in f.read_text(encoding="utf-8"))
        quotes = self.file("q.csv", f"quote,file\nI got tired of deciding.,{source}\n")
        r = run("customer-research/scripts/verify_quotes.py", quotes, "--sources", self.dir / "s")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_wrong_field(self):
        r = run(self.script, self.file("r.json", self.data), "--platform", "tp", "--out", self.dir / "s", "--text", "body")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("no item has text", r.stderr)


class Monid(TempCase):
    def setUp(self):
        super().setUp()
        spec = importlib.util.spec_from_file_location("monid", SKILLS / "market-data/scripts/monid.py")
        self.m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.m)
        for patch in (mock.patch.dict("os.environ"), mock.patch("sys.stderr", new_callable=io.StringIO)):
            patch.start()
            self.addCleanup(patch.stop)
        for k in self.m.KEYS:
            self.m.os.environ.pop(k, None)

    def serve(self, status, reply):
        seen = []

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                seen.append((self.path, self.headers["Authorization"], body))
                self.send_response(status)
                self.send_header("Location", "/elsewhere")
                self.end_headers()
                self.wfile.write(json.dumps(reply).encode())

            def do_GET(self):
                seen.append((self.path, self.headers["Authorization"], None))
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"{}")

            def log_message(self, *args):
                pass

        server = TCPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.m.API = f"http://127.0.0.1:{server.server_address[1]}"
        return seen

    def run_main(self, *args):
        with mock.patch("sys.argv", ["monid.py", *map(str, args)]), \
                mock.patch.object(self.m.Path, "cwd", return_value=self.dir):
            self.m.main()

    def test_env_file_found_in_parent_and_environment_wins(self):
        self.file(".env", "# x\nexport MONID_API_KEY='abc'\nMONID_MAX_COST_PER_RUN=0.02 # note\nOTHER=1\n")
        (self.dir / "a/b").mkdir(parents=True)
        values, _ = self.m.settings(self.dir / "a/b")
        self.assertEqual(values, {"MONID_API_KEY": "abc", "MONID_MAX_COST_PER_RUN": "0.02"})
        self.m.os.environ["MONID_API_KEY"] = "env"
        self.assertEqual(self.m.settings(self.dir)[0]["MONID_API_KEY"], "env")

    def test_limit_can_only_go_down(self):
        self.assertEqual(self.m.limit({"MONID_MAX_COST_PER_RUN": "0.02"}, 5), 0.02)
        self.assertEqual(self.m.limit({}, 0.01), 0.01)
        for bad in ("nan", "-1", "lots"):
            with self.assertRaises(SystemExit):
                self.m.limit({"MONID_MAX_COST_PER_RUN": bad})

    def test_run_sends_limit_and_saves_output(self):
        self.file(".env", "MONID_API_KEY=abc\nMONID_MAX_COST_PER_RUN=0.02\n")
        seen = self.serve(200, {"runId": "r1", "status": "COMPLETED", "outcome": "SUCCEEDED",
                                "cost": {"value": 0.01}, "output": {"reviews": [{"text": "hi"}]}})
        self.run_main("run", "tp", "/reviews", "--query", '{"page": 1}', "--out", self.dir / "raw/x.json")
        path, auth, body = seen[0]
        self.assertEqual((path, auth, body["maxCost"]), ("/v1/run", "Bearer abc", 0.02))
        self.assertEqual(body["input"], {"queryParams": {"page": 1}})
        self.assertEqual(json.loads((self.dir / "raw/x.json").read_text()), {"reviews": [{"text": "hi"}]})

    def test_failures_and_redirects_stop(self):
        self.file(".env", "MONID_API_KEY=secret123\n")
        for status, reply in ((401, {"message": "bad key"}), (302, {}),
                              (404, {"runId": "r", "status": "COMPLETED", "outcome": "FAILED"})):
            seen = self.serve(status, reply)
            with self.assertRaises(SystemExit) as e:
                self.run_main("run", "tp", "/x")
            self.assertEqual(len(seen), 1)  # nothing followed or retried
            self.assertNotIn("secret123", str(e.exception))

    def test_empty_key(self):
        self.file(".env", "MONID_API_KEY=\n")
        with self.assertRaisesRegex(SystemExit, "empty"):
            self.run_main("check")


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
