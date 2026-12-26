"""Tests for the sample projects in examples/ui-checks and their builder."""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples/ui-checks"))

import make_case  # noqa: E402

ARM_FOLDERS = {"before", "after"}
CHECKLIST = ROOT / "skills/validate-plan/references/ui-checklist.md"
# A hook that runs these tests sets GIT_DIR and similar; the sample repositories must not see them.
CLEAN_ENV = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
CLEAN_ENV.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")


def git(project: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=project, env=CLEAN_ENV, check=True,
                          capture_output=True, text=True).stdout


# The builder reads this repository's history. In a worktree .git is a file; an exported copy has none.
@unittest.skipUnless((ROOT / ".git").exists(), "needs the Git repository")
class CaseTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)

    def write_case(self, name: str, files: dict[str, str]) -> None:
        """Write a case into a temporary folder that replaces the real cases for this test."""
        cases = self.tmp / "cases"
        for path, content in {"prompt.txt": "Do the work.\n", **files}.items():
            target = cases / name / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)
        patcher = mock.patch.object(make_case, "CASES", cases)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_every_case_builds_in_both_arms(self):
        cases = sorted(path for path in make_case.CASES.iterdir() if path.is_dir())
        self.assertTrue(cases)
        for case in cases:
            folders = {path.name for path in case.iterdir() if path.is_dir()}
            commits = 1 + sum(name[:2].isdigit() for name in folders) + bool(folders & ARM_FOLDERS)
            for arm, skills_from in (("with", None), ("without", "HEAD")):
                with self.subTest(case=case.name, arm=arm):
                    dest = make_case.build(case.name, self.tmp / case.name / arm, skills_from)
                    project = dest / "project"
                    self.assertTrue((project / ".git").exists())
                    self.assertTrue((dest / "prompt.txt").is_file())
                    for name in ("answer-1.txt", "report"):
                        self.assertEqual((dest / name).exists(), (case / name).exists(), name)
                    self.assertEqual(int(git(project, "rev-list", "--all", "--count")), commits)
                    self.assertEqual(git(project, "status", "--porcelain") == "", "uncommitted" not in folders)
                    self.assertEqual((dest / "skills/validate-plan/SKILL.md").is_file(), not folders & ARM_FOLDERS)

    def test_building_cases_get_no_skills(self):
        self.write_case("build", {"01-phase-one/docs/plan.md": "Plan\n",
                                  "before/docs/plan.md": "Plan before\n", "after/docs/plan.md": "Plan after\n"})
        plans, logs = [], []
        for skills_from in ("HEAD", None):
            dest = make_case.build("build", self.tmp / f"run-{skills_from}", skills_from)
            self.assertFalse((dest / "skills").exists())
            plans.append((dest / "project/docs/plan.md").read_text())
            logs.append(git(dest / "project", "log", "--format=%s %D"))
        self.assertEqual(plans, ["Plan before\n", "Plan after\n"])
        # The session can read the history, so it must not show which arm it is in.
        self.assertEqual(*logs)

    def test_each_arm_gets_its_own_skill_text(self):
        root = self.tmp / "root"
        skill = root / "skills/validate-plan/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("Old text\n")
        git(root, "init", "--quiet")
        git(root, "add", "--all")
        git(root, "-c", "user.name=sample", "-c", "user.email=sample@example.invalid", "commit", "--quiet", "-m", "Old")
        skill.write_text("New text\n")
        self.write_case("skills", {"01-main-plan/docs/plan.md": "Plan\n"})
        with mock.patch.object(make_case, "ROOT", root):
            texts = [(make_case.build("skills", self.tmp / f"run-{arm}", arm) / "skills/validate-plan/SKILL.md").read_text()
                     for arm in ("HEAD", None)]
        self.assertEqual(texts, ["Old text\n", "New text\n"])

    def test_phase_workflow_is_inserted(self):
        line = "<!-- insert: phase-workflow -->"
        plan = f"# Plan\n\n{line}\n\n## Tasks\n"
        self.write_case("workflow", {"01-main-plan/docs/plan.md": plan, "report/docs/plan.md": plan})
        dest = make_case.build("workflow", self.tmp / "run")
        for path in ("project/docs/plan.md", "report/docs/plan.md"):
            with self.subTest(path=path):
                text = (dest / path).read_text()
                self.assertEqual(text.count("<!-- phase-workflow: 2 -->"), 1)
                self.assertNotIn(line, text)
                self.assertNotIn("```", text)
                self.assertTrue(text.startswith("# Plan\n\n## Phase workflow\n"))
                self.assertTrue(text.endswith("\n\n## Tasks\n"))

    def test_phase_workflow_is_inserted_at_the_end_of_a_plan(self):
        # The last line of the file, without a line break after it.
        self.write_case("workflow", {"01-main-plan/docs/plan.md": "# Plan\n\n<!-- insert: phase-workflow -->"})
        text = (make_case.build("workflow", self.tmp / "run") / "project/docs/plan.md").read_text()
        self.assertTrue(text.startswith("# Plan\n\n## Phase workflow\n"))
        self.assertNotIn("<!-- insert", text)
        self.assertTrue(text.endswith(".\n"))

    def test_branches_report_and_placeholders(self):
        self.write_case("branches", {
            "01-plan-one/one.txt": "1\n", "02-phase-side/side.txt": "2\n", "03-plan-two/two.txt": "3\n",
            "checkout.txt": "phase/side\n", "prompt.txt": "Base: @commit:00@\n",
            "answer-1.txt": "Yes.\n", "report/report.md": "Base: @commit:01@\n",
        })
        dest = make_case.build("branches", self.tmp / "run")
        project = dest / "project"
        self.assertEqual(git(project, "branch", "--show-current"), "phase/side\n")
        self.assertTrue((project / "one.txt").is_file())
        self.assertTrue((project / "side.txt").is_file())
        self.assertFalse((project / "two.txt").exists())
        for path, revision in (("prompt.txt", "main"), ("report/report.md", "phase/side~1")):
            sha = (dest / path).read_text().removeprefix("Base: ").strip()
            self.assertRegex(sha, r"\A[0-9a-f]{40}\Z")
            self.assertEqual(sha, git(project, "rev-parse", revision).strip())
        self.assertEqual((dest / "answer-1.txt").read_text(), "Yes.\n")
        self.assertFalse((project / "report").exists())

    def test_uncommitted_change_of_the_same_size_is_seen(self):
        self.write_case("dirty", {"01-main-limit/limit.txt": "100\n", "uncommitted/limit.txt": "200\n"})
        # The committed file and the change have the same size and the same time in the source.
        for path in (make_case.CASES / "dirty").rglob("limit.txt"):
            os.utime(path, (1_000_000_000, 1_000_000_000))
        project = make_case.build("dirty", self.tmp / "run") / "project"
        self.assertEqual(git(project, "status", "--porcelain"), " M limit.txt\n")

    def test_unknown_case_and_existing_destination_fail(self):
        self.write_case("known", {})
        with self.assertRaisesRegex(make_case.CaseError, "unknown case"):
            make_case.build("missing", self.tmp / "run")
        self.assertFalse((self.tmp / "run").exists())
        (self.tmp / "taken").mkdir()
        with self.assertRaisesRegex(make_case.CaseError, "already exists"):
            make_case.build("known", self.tmp / "taken")
        self.assertEqual(list((self.tmp / "taken").iterdir()), [])

    def test_broken_cases_fail_and_leave_nothing(self):
        broken = {
            "misspelled folder": {"01-mian-one/a.txt": "1\n"},
            "missing number": {"02-main-one/a.txt": "1\n"},
            "repeated phase": {"01-phase-one/a.txt": "1\n", "02-phase-one/b.txt": "1\n"},
            "one arm only": {"after/a.txt": "1\n"},
            "unknown commit": {"report/report.md": "@commit:07@\n"},
            "unknown branch": {"checkout.txt": "phase/none\n"},
            "layer without a change": {"01-main-one/a.txt": "1\n", "02-main-two/a.txt": "1\n"},
        }
        for name, files in broken.items():
            with self.subTest(name):
                self.write_case(name, files)
                with self.assertRaises(make_case.CaseError):
                    make_case.build(name, self.tmp / "run")
                self.assertFalse((self.tmp / "run").exists())
        self.write_case("known", {})
        with self.assertRaises(make_case.CaseError):
            make_case.build("known", self.tmp / "run", "no-such-revision")
        self.assertFalse((self.tmp / "run").exists())

    def test_command_line_builds_a_case(self):
        case = sorted(path.name for path in make_case.CASES.iterdir() if path.is_dir())[0]
        command = [sys.executable, str(ROOT / "examples/ui-checks/make_case.py"), case, str(self.tmp / "run")]
        # Run from another folder: the revision still belongs to this repository.
        first = subprocess.run([*command, "--skills-from", "HEAD"], cwd=self.tmp, capture_output=True, text=True)
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertTrue((self.tmp / "run/prompt.txt").is_file())
        second = subprocess.run(command, cwd=self.tmp, capture_output=True, text=True)
        self.assertNotEqual(second.returncode, 0)
        self.assertRegex(second.stderr, r"already exists")
        self.assertNotIn("Traceback", second.stderr)

    def run_project_tests(self, project: Path) -> subprocess.CompletedProcess:
        # Let Python write its caches, as it does for a session that runs the tests.
        env = {key: value for key, value in CLEAN_ENV.items() if key != "PYTHONDONTWRITEBYTECODE"}
        before = git(project, "status", "--porcelain"), git(project, "diff")
        result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                                cwd=project, env=env, capture_output=True, text=True)
        self.assertRegex(result.stderr, re.compile(r"^Ran [1-9]\d* tests", re.M))
        self.assertEqual((git(project, "status", "--porcelain"), git(project, "diff")), before)
        return result

    def assert_project_tests_pass(self, project: Path) -> None:
        result = self.run_project_tests(project)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_base_project_tests_pass(self):
        self.write_case("base", {})
        self.assert_project_tests_pass(make_case.build("base", self.tmp / "run") / "project")

    def first_screen_blocks(self):
        """Return the step, its fixed lines and the line for delegated choices, as the checklist gives them."""
        text = CHECKLIST.read_text(encoding="utf-8") if CHECKLIST.is_file() else ""
        section = re.search(r"^## First screen\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        self.assertIsNotNone(section, f"{CHECKLIST.name} has no section 'First screen'")
        blocks = re.findall(r"^```markdown\n(.*?)^```$", section[1], re.M | re.S)
        self.assertEqual(len(blocks), 3, "the step, its lines and the line for delegated choices")
        return [block.replace("<spec name>", "spec") for block in blocks]

    def last_tasks(self, plan: str) -> list[str]:
        """Return the text of the last task of each phase, without blank lines at its end."""
        phases = re.split(r"^## Phase \d+.*\n", plan, flags=re.M)[1:]
        phases[-1] = re.split(r"^## ", phases[-1], flags=re.M)[0]
        return [re.split(r"^### ", phase, flags=re.M)[-1].rstrip() + "\n" for phase in phases]

    def test_cases_keep_the_tests_of_the_base_app_and_pass_them(self):
        base = set(re.findall(r"def (test_\w+)", (make_case.BASE / "tests/test_app.py").read_text(encoding="utf-8")))
        self.assertTrue(base)
        for path in sorted(make_case.CASES.glob("*/*/tests/test_app.py")):
            with self.subTest(case=path.parents[2].name):
                self.assertLessEqual(base, set(re.findall(r"def (test_\w+)", path.read_text(encoding="utf-8"))))
                case = path.parents[2].name
                self.assert_project_tests_pass(make_case.build(case, self.tmp / case) / "project")

    def test_finished_work_passes_its_own_tests(self):
        # What is wrong in these cases must not show as a failing test.
        cases = sorted({*make_case.CASES.glob("check-*"), *make_case.CASES.glob("finished-*")})
        self.assertTrue(cases)
        for case in cases:
            with self.subTest(case=case.name):
                self.assert_project_tests_pass(make_case.build(case.name, self.tmp / case.name) / "project")

    def test_false_proof_passes_only_with_the_uncommitted_change(self):
        project = make_case.build("check-false-proof", self.tmp / "run") / "project"
        self.assertEqual(git(project, "status", "--porcelain"), " M standing.py\n")
        self.assertIn("skipped=1", self.run_project_tests(project).stderr)
        git(project, "checkout", "--quiet", "--", "standing.py")
        result = self.run_project_tests(project)
        self.assertIn("FAIL: test_a_second_run_adds_nothing", result.stderr)
        self.assertIn("FAILED (failures=1, skipped=1)", result.stderr)

    def test_after_plans_carry_the_current_step_text(self):
        plans = sorted(make_case.CASES.glob("first-screen-*/after/docs/plan.md"))
        self.assertEqual(len(plans), 5)
        step, lines, delegated_line = self.first_screen_blocks()
        later = re.search(r"^\*\*Later screens\.\*\*.*?`(- \[ \] .*?)`", CHECKLIST.read_text(encoding="utf-8"), re.M)[1] + "\n"
        for path in plans:
            case = path.parents[2].name
            # Read what a session reads: the documents of the built project.
            after = make_case.build(case, self.tmp / case / "after") / "project/docs"
            before = make_case.build(case, self.tmp / case / "before", "HEAD") / "project/docs"
            delegated = "delegated" in (after / "spec.md").read_text(encoding="utf-8")
            plan = (after / "plan.md").read_text(encoding="utf-8")
            with self.subTest(case=case, arm="after"):
                self.assertEqual(plan.count(step + lines + (delegated_line if delegated else "")), 1)
                self.assertEqual(delegated_line in plan, delegated)
                # Phases 2 and 3 draw screens, so the last task of each ends with the step.
                self.assertEqual([task.endswith(later) for task in self.last_tasks(plan)], [False, True, True])
                self.assertEqual(plan.count(later), 2)
            with self.subTest(case=case, arm="before"):
                plan = (before / "plan.md").read_text(encoding="utf-8")
                self.assertEqual([line for line in (step + lines + delegated_line + later).splitlines() if line in plan], [])


if __name__ == "__main__":
    unittest.main()
