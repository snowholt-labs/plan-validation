#!/usr/bin/env python3
"""Build one sample project for a behavior run. See README.md for the layout of a case."""

import argparse
import io
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = HERE / "base"
CASES = HERE / "cases"
WORKFLOW = ROOT / "skills/validate-plan/references/phase-workflow.md"
WORKFLOW_LINE = re.compile(r"^<!-- insert: phase-workflow -->(?:\n|\Z)", re.M)
PLAN_BRANCH = "plan/orders"
LAYER = re.compile(r"(\d\d)-(main|plan|phase)-([a-z0-9]+(?:-[a-z0-9]+)*)")
OTHER_FOLDERS = {"before", "after", "uncommitted", "report"}
FILES = {"prompt.txt", "answer-1.txt", "checkout.txt"}
# The builder must not depend on the caller's Git settings, hooks or current repository.
GIT_ENV = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
GIT_ENV.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")


class CaseError(Exception):
    """The case cannot be built as asked."""


def git(folder: Path, *args: str) -> bytes:
    command = ["git", "-c", "user.name=sample", "-c", "user.email=sample@example.invalid", *args]
    result = subprocess.run(command, cwd=folder, env=GIT_ENV, capture_output=True)
    if result.returncode:
        output = (result.stderr or result.stdout).decode(errors="replace").strip()
        raise CaseError(f"git {args[0]} failed: {output}")
    return result.stdout


def read_layers(source: Path) -> list[tuple[Path, str, str]]:
    """Check the names in a case folder and return its numbered folders as (folder, kind, slug)."""
    layers = []
    for path in sorted(source.iterdir()):
        match = LAYER.fullmatch(path.name) if path.is_dir() else None
        if match:
            if int(match[1]) != len(layers) + 1:
                raise CaseError(f"{source.name}: folder numbers must run 01, 02, 03 without gaps: {path.name}")
            layers.append((path, match[2], match[3]))
        elif path.name not in (OTHER_FOLDERS if path.is_dir() else FILES):
            raise CaseError(f"{source.name}: unexpected name {path.name}")
    phases = [slug for _, kind, slug in layers if kind == "phase"]
    if len(phases) != len(set(phases)):
        raise CaseError(f"{source.name}: each phase folder needs its own slug")
    if (source / "before").is_dir() != (source / "after").is_dir():
        raise CaseError(f"{source.name}: before/ and after/ belong together")
    if not (source / "prompt.txt").is_file():
        raise CaseError(f"{source.name}: prompt.txt is missing")
    return layers


def workflow_block() -> str:
    """Return the block that validation copies into a plan, without its fence."""
    match = re.search(r"^```markdown\n(## Phase workflow\n.*?)^```$", WORKFLOW.read_text(encoding="utf-8"), re.M | re.S)
    if not match:
        raise CaseError(f"no Phase workflow block in {WORKFLOW.name}")
    return match[1]


def lay_over(source: Path, target: Path) -> None:
    """Copy a folder over another one, and fill in the Phase workflow of its plan."""
    # New times, not the original ones: with those, Git can miss a change that keeps a file's size.
    shutil.copytree(source, target, copy_function=shutil.copyfile, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__"))
    plan = target / "docs/plan.md"
    if plan.is_file():
        text = plan.read_text(encoding="utf-8")
        if WORKFLOW_LINE.search(text):
            plan.write_text(WORKFLOW_LINE.sub(lambda _: workflow_block(), text), encoding="utf-8")


def commit(project: Path, message: str) -> str:
    git(project, "add", "--all")
    git(project, "commit", "--quiet", "--message", message)
    return git(project, "rev-parse", "HEAD").decode().strip()


def name_commits(path: Path, commits: dict[str, str]) -> None:
    """Replace every @commit:NN@ in a file with the full SHA of that commit."""
    def sha(match: re.Match) -> bytes:
        number = match[1].decode()
        if number not in commits:
            raise CaseError(f"{path.name}: there is no commit {number}")
        return commits[number].encode()

    path.write_bytes(re.sub(rb"@commit:(\d\d)@", sha, path.read_bytes()))


def build(case: str, dest: Path, skills_from: str | None = None) -> Path:
    """Build a case into dest, which must not exist. With skills_from, build the arm without the new text."""
    if not CASES.is_dir() or case not in {path.name for path in CASES.iterdir() if path.is_dir()}:
        raise CaseError(f"unknown case: {case}")
    source = CASES / case
    layers = read_layers(source)
    if skills_from is not None:
        skills_from = git(ROOT, "rev-parse", "--verify", "--end-of-options", f"{skills_from}^{{commit}}").decode().strip()
    dest = Path(dest).resolve()
    try:
        dest.mkdir(parents=True)
    except FileExistsError:
        raise CaseError(f"destination already exists: {dest}") from None
    try:
        fill(source, layers, dest, skills_from)
    except BaseException:
        shutil.rmtree(dest)
        raise
    return dest


def fill(source: Path, layers: list[tuple[Path, str, str]], dest: Path, skills_from: str | None) -> None:
    project = dest / "project"
    project.mkdir()
    git(project, "init", "--quiet", "--initial-branch", "main")
    lay_over(BASE, project)
    # A session can read this history, so no message names the case, the arm or what is tested.
    commits = {"00": commit(project, "Add the order book")}

    plan_started = False
    for number, (folder, kind, slug) in enumerate(layers, 1):
        if kind != "main" and not plan_started:
            git(project, "branch", PLAN_BRANCH, "main")
            plan_started = True
        if kind == "phase":
            git(project, "checkout", "--quiet", "-b", f"phase/{slug}", PLAN_BRANCH)
        else:
            git(project, "checkout", "--quiet", "main" if kind == "main" else PLAN_BRANCH)
        lay_over(folder, project)
        commits[f"{number:02}"] = commit(project, slug.replace("-", " ").capitalize())
    if (source / "checkout.txt").is_file():
        git(project, "checkout", "--quiet", (source / "checkout.txt").read_text(encoding="utf-8").strip(), "--")

    has_arms = (source / "before").is_dir()
    if has_arms:
        lay_over(source / ("after" if skills_from is None else "before"), project)
        commit(project, "Update the project")
    if (source / "uncommitted").is_dir():
        lay_over(source / "uncommitted", project)

    for name in ("prompt.txt", "answer-1.txt"):
        if (source / name).is_file():
            shutil.copyfile(source / name, dest / name)
    name_commits(dest / "prompt.txt", commits)
    if (source / "report").is_dir():
        lay_over(source / "report", dest / "report")
        for path in (dest / "report").rglob("*"):
            if path.is_file():
                name_commits(path, commits)

    if has_arms:
        return  # A building session reads only the plan, the spec and the report.
    if skills_from is None:
        lay_over(ROOT / "skills", dest / "skills")
    else:
        archive = git(ROOT, "archive", "--format=zip", skills_from, "skills")
        with zipfile.ZipFile(io.BytesIO(archive)) as files:
            files.extractall(dest)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", help="name of a folder in cases/")
    parser.add_argument("dest", type=Path, help="folder to create; it must not exist")
    parser.add_argument("--skills-from", metavar="REVISION",
                        help='build the "without" arm: the skills of this revision, or the files in before/')
    args = parser.parse_args()
    try:
        print(build(args.case, args.dest, args.skills_from))
    except CaseError as error:
        sys.exit(f"make_case.py: {error}")


if __name__ == "__main__":
    main()
