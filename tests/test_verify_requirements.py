"""The skill's script, through its command line, on small projects made for each case."""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/verify-requirements"
REQUIREMENTS = """\
Test command: `true`

## REQ-001: Doubling
`double(x)` returns twice x.

- code: calc.py#double
- test: check.js#doubling
"""
CALC = "import math\n\n\ndef double(x):\n    return 2 * x\n\n\ndef other():\n    return math.pi\n"
CHECK = "// verify:begin doubling\nassert(double(2) === 4)\n// verify:end doubling\nassert(other())\n"


class Project(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.write("verification/requirements.md", REQUIREMENTS)
        self.write("calc.py", CALC)
        self.write("check.js", CHECK)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def run_script(self, *args, code=0):
        result = subprocess.run([sys.executable, str(SKILL / "scripts/verify.py"), *args], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def package(self):
        self.run_script("build")
        return (self.root / "verification/packages/REQ-001.md").read_text(encoding="utf-8")

    def review(self, answer_code="pass", answer_tests="pass", package=None, code=0):
        package = package or self.package().split("\n")[0].removeprefix("package: ")
        self.write("reply.md", f"package: {package}\ncode: {answer_code}\ntests: {answer_tests}\nfindings:\ncode: fine\n")
        return self.run_script("record", "REQ-001", "reply.md", "--reviewer", "a model", code=code)

    def records(self):
        lines = (self.root / "verification/records.jsonl").read_text(encoding="utf-8").split("\n")
        return [json.loads(line) for line in lines if line]


class Build(Project):
    def test_a_package_holds_the_linked_parts_and_nothing_else(self):
        text = self.package()
        self.assertIn("returns twice x", text)
        self.assertIn("def double(x):\n    return 2 * x\n```", text)
        self.assertIn("assert(double(2) === 4)", text)
        self.assertNotIn("other()", text)
        self.assertNotIn("verify:begin", text)

    def test_the_same_files_give_the_same_package_and_its_id_is_the_hash_of_the_rest(self):
        first = self.package()
        self.assertEqual(first, self.package())
        line, body = first.split("\n\n", 1)
        self.assertEqual(line, "package: " + hashlib.sha256(body.encode()).hexdigest()[:16])

    def test_failing_tests_stop_the_build(self):
        self.write("verification/requirements.md", REQUIREMENTS.replace("`true`", "`echo broken; false`"))
        self.assertIn("broken", self.run_script("build", code=1))
        self.assertFalse((self.root / "verification/packages").exists())

    def test_what_cannot_be_used_is_refused_and_named(self):
        for old, new, said in (
                ("calc.py#double", "calc.py#triple", "'triple' not found"),
                ("calc.py#double", "gone.py", "gone.py: no such file"),
                ("calc.py#double", "../secret.txt", "inside the project"),
                ("- test: check.js#doubling", "", "REQ-001 has no test link"),
                ("- test:", "- tests:", "a link is"),
                ("`double(x)` returns twice x.", "", "REQ-001 has no text"),
                ("## REQ-001: Doubling", "## Doubling", "write the heading as"),
                ("Test command: `true`", "", "Test command")):
            with self.subTest(said):
                self.write("verification/requirements.md", REQUIREMENTS.replace(old, new))
                self.assertIn(said, self.run_script("build", code=2))

    def test_every_definition_of_a_name_is_shown(self):
        self.write("calc.py", "class Box:\n    @property\n    def size(self):\n        return 1\n\n    @size.setter\n"
                              "    def size(self, value):\n        self.kept = value\n")
        self.write("verification/requirements.md", REQUIREMENTS.replace("calc.py#double", "calc.py#Box.size"))
        text = self.package()
        self.assertIn("return 1", text)
        self.assertIn("@size.setter", text)
        self.assertIn("self.kept = value", text)

    def test_a_second_definition_in_a_block_is_shown_and_one_in_another_scope_is_not(self):
        self.write("calc.py", "import sys\n\n\ndef double(x):\n    return 2 * x\n\n\nif sys.platform:\n"
                              "    def double(x):\n        return x + x\n\n\ndef other():\n"
                              "    def double(x):\n        return 0\n")
        text = self.package()
        self.assertIn("return 2 * x", text)
        self.assertIn("return x + x", text)
        self.assertNotIn("return 0", text)

    def test_a_damaged_file_is_named(self):
        self.write("verification/records.jsonl", "<<<<<<< HEAD\n")
        self.assertIn("records.jsonl:1: not a record", self.run_script("status", code=2))
        self.write("verification/records.jsonl", "{}\n")
        self.assertIn("records.jsonl:1: not a record", self.run_script("status", code=2))
        (self.root / "verification/requirements.md").write_bytes(b"\xff")
        self.assertIn("requirements.md: not UTF-8", self.run_script("build", code=2))

    def test_an_id_used_twice_is_refused(self):
        self.write("verification/requirements.md", REQUIREMENTS + REQUIREMENTS.split("\n\n", 1)[1])
        self.assertIn("used twice", self.run_script("build", code=2))

    def test_an_ordinary_list_in_a_requirement_is_text(self):
        self.write("verification/requirements.md", REQUIREMENTS.replace("twice x.", "twice x.\n\n- note: also for 0"))
        self.assertIn("- note: also for 0", self.package())

    def test_an_oversized_package_is_refused(self):
        self.write("calc.py", CALC.replace("return 2 * x", "return 2 * x  # " + "x" * 40_000))
        self.assertIn("split the requirement", self.run_script("build", code=2))

    def test_evidence_with_a_fence_of_its_own_stays_inside_its_fence(self):
        self.write("check.js", CHECK.replace("assert(double(2) === 4)", "```\nexample\n```"))
        self.assertIn("\n````\n```\nexample\n```\n````\n", self.package())

    def test_a_method_and_a_decorated_function_are_found_whole(self):
        self.write("calc.py", "class A:\n    @property\n    def double(self):\n        return 2\n\n    x = 1\n")
        self.write("verification/requirements.md", REQUIREMENTS.replace("calc.py#double", "calc.py#A.double"))
        text = self.package()
        self.assertIn("```\n    @property\n    def double(self):\n        return 2\n```", text)


class Record(Project):
    def test_a_record_keeps_the_answers_the_reviewer_and_the_version(self):
        for args in (["init", "-q"], ["add", "."],
                     ["-c", "user.name=t", "-c", "user.email=t@localhost", "commit", "-qm", "start"]):
            subprocess.run(["git", *args], cwd=self.root, check=True)
        self.review()
        entry = self.records()[0]
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.root, capture_output=True, text=True).stdout.strip()
        self.assertEqual((entry["verdict"], entry["reviewer"], entry["commit"]), ("pass", "a model", head))
        self.assertIn("code: fine", entry["reply"])

    def test_either_answer_can_fail_it(self):
        self.assertIn("recorded fail", self.review(answer_tests="fail"))
        self.assertIn("recorded unclear", self.review(answer_code="unclear"))

    def test_a_reply_about_another_version_is_refused(self):
        old = self.package().split("\n")[0].removeprefix("package: ")
        self.write("calc.py", CALC.replace("2 * x", "x + x"))
        self.assertIn("another version", self.review(package=old, code=2))
        self.assertFalse((self.root / "verification/records.jsonl").exists())

    def test_an_indented_reply_is_read(self):
        package = self.package().split("\n")[0]
        self.write("reply.md", f"  {package}\n  code: pass\n  tests: fail\n  findings:\n  tests: pass\n")
        self.assertIn("recorded fail", self.run_script("record", "REQ-001", "reply.md", "--reviewer", "a model"))

    def test_a_reply_without_a_clear_answer_is_refused(self):
        self.assertIn("exactly one line 'code: ...'", self.review(answer_code="pass, fail or unclear", code=2))


class Status(Project):
    def test_unreviewed_then_pass_then_stale_naming_what_changed(self):
        self.assertIn("unreviewed", self.run_script("status", code=1))
        self.review()
        self.assertRegex(self.run_script("status"), r"REQ-001  pass ")
        self.write("calc.py", CALC.replace("2 * x", "x + x"))
        self.assertRegex(self.run_script("status", code=1), r"REQ-001  stale .*changed since its review: code: calc.py#double\)")
        self.write("calc.py", CALC)
        self.assertRegex(self.run_script("status"), r"REQ-001  pass ")

    def test_a_change_outside_the_linked_part_leaves_the_review_standing(self):
        self.review()
        self.write("calc.py", CALC.replace("math.pi", "3"))
        self.assertRegex(self.run_script("status"), r"REQ-001  pass ")

    def test_asking_again_does_not_clear_a_fail(self):
        self.review(answer_code="fail")
        self.review()
        self.assertRegex(self.run_script("status", code=1), r"REQ-001  fail ")

    def test_failing_tests_and_broken_links_are_not_good(self):
        self.review()
        self.write("verification/requirements.md", REQUIREMENTS.replace("`true`", "`false`"))
        self.assertIn("exited 1", self.run_script("status", code=1))
        self.write("verification/requirements.md", REQUIREMENTS)
        (self.root / "calc.py").unlink()
        self.assertIn("broken link", self.run_script("status", code=1))

    def test_a_removed_requirement_is_still_listed(self):
        self.review()
        self.write("verification/requirements.md", REQUIREMENTS.replace("REQ-001", "REQ-002"))
        self.assertIn("REQ-001  removed", self.run_script("status", code=1))


class Shipped(Project):
    def test_the_example_is_finished_and_current(self):
        shutil.copytree(SKILL / "example", self.root, dirs_exist_ok=True)
        before = {p.name: p.read_text() for p in (self.root / "verification/packages").iterdir()}
        out = self.run_script("status")
        self.assertEqual(len(re.findall(r"^REQ-\d+  pass ", out, re.M)), 3, out)
        self.run_script("build")
        self.assertEqual(before, {p.name: p.read_text() for p in (self.root / "verification/packages").iterdir()})

    def test_the_skill_file_keeps_to_the_format(self):
        head, body = (SKILL / "SKILL.md").read_text(encoding="utf-8").removeprefix("---\n").split("\n---\n", 1)
        name, description = (re.search(rf"^{key}: (.+)$", head, re.M)[1] for key in ("name", "description"))
        self.assertEqual(name, SKILL.name)
        self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertLessEqual(len(description), 1024)
        self.assertNotIn(": ", description)
        self.assertLess(len(body.split("\n")), 500)
        for link in re.findall(r"\]\((?!http)([^)#]+)", body):
            self.assertTrue((SKILL / link).exists(), link)


if __name__ == "__main__":
    unittest.main()
