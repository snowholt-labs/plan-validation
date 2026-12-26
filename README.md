# Plan Validation

**Rehearse the plan before you hand it to a coding agent.**

[![CI](https://github.com/snowholt-labs/plan-validation/actions/workflows/ci.yml/badge.svg)](https://github.com/snowholt-labs/plan-validation/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/snowholt-labs/plan-validation?include_prereleases)](https://github.com/snowholt-labs/plan-validation/releases)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude_Code-plugin-D97757)](https://snowholt-labs.github.io/plan-validation/get-started/)
[![Codex](https://img.shields.io/badge/Codex-skills-168579)](https://snowholt-labs.github.io/plan-validation/get-started/)

Four agent skills for prompt revision and the gap between an approved specification and implementation: check the plan against the code, rehearse its instructions in a disposable worktree, keep a complete evidence report for the next session, and check the finished work against the specification.

**[Installation](https://snowholt-labs.github.io/plan-validation/get-started/)** · **[First run](https://snowholt-labs.github.io/plan-validation/first-run/)** · **[Example](examples/README.md)** · **[Docs](https://snowholt-labs.github.io/plan-validation/)** · **[Limitations](https://snowholt-labs.github.io/plan-validation/safety-and-limitations/)**

> **Pilot release:** the package and deterministic renderer are tested separately from agent behavior. The example is an authored, reproducible fixture—not a benchmark or a claim of independently validated agent performance.

![Illustration of the example report: a missing delay cap, test evidence and an explicit review blocker](docs/assets/report-preview.svg)

## Why use it?

A plan can read well while pointing to a nonexistent file, omitting an acceptance criterion, or prescribing a command that fails. Those mistakes become more expensive when another session starts implementing from that plan.

Plan Validation makes those assumptions inspectable:

- **Check coverage in both directions.** Each requirement has a task and test; each task serves an approved requirement.
- **Exercise the instructions.** Rehearse the selected scope against a recorded Git base using approved focused checks.
- **Make scope changes visible.** Compare phases, numbered tasks, supporting work and dependencies before and after revision.
- **Keep evidence across sessions.** Save original and revised documents, fingerprints, actual results, review findings and a complete handoff.
- **Settle how screens look before they are built.** For a plan with new screens, you decide the look, and you see the first finished screen before the others are drawn.
- **Check the finished work.** After the last phase, list every requirement with its place in the code and the test that proves it, or say what is missing.

It works with ordinary Markdown plans and is designed to complement [Superpowers](https://github.com/obra/superpowers). Superpowers is optional; this package does not rely on its internal reviewer templates.

## The four skills

| Skill | Use it for | What changes |
| --- | --- | --- |
| `validation-args` | Find the correct plan/spec copies and prepare a complete invocation with review focus and worktree context. | Nothing. Read-only preparation. |
| `validate-plan` | Review, revise, rehearse and independently review the selected plan/spec, including relevant dependencies and alternatives; deliver an HTML report. | Selected planning documents, disposable rehearsal files and local report artifacts; in Claude Code, the `/code-review` level and finding limit it types, which the command keeps as your saved choice; with the Claude Code `publish_artifact` setting on, a private claude.ai artifact. |
| `revise-prompt` | Score a prompt, predict how it is likely to fail, ask only blocking questions, then return a copy-ready revision with disclosed defaults. Diagnose a failed run when you supply its output. | Conversation only; never executes the supplied prompt. |
| `check-implementation` | After the last phase is merged, check the finished work against the specification, one requirement at a time, with evidence from the code, the tests and, for a user interface, the screens. | Nothing in the repository. With `REPORT:`, one result file beside the saved report. |

Validation leaves the planning documents uncommitted. It does not ship the feature. The handoff points to the report, which records your actual permissions; your repository's workflow stays in its own instructions. The handoff does not grant new merge or deployment authority.

## Install

### Claude Code

Run these commands in your terminal:

```bash
claude plugin marketplace add snowholt-labs/plan-validation
claude plugin install plan-validation@snowholt-plugins
```

Restart the session if the commands do not appear. In Claude Code:

```text
/plan-validation:validation-args
```

### Codex

Ask the built-in installer inside Codex:

```text
$skill-installer install validate-plan, validation-args, revise-prompt and check-implementation from https://github.com/snowholt-labs/plan-validation, using skills/validate-plan, skills/validation-args, skills/revise-prompt and skills/check-implementation.
```

Then:

```text
$validation-args
```

For an inspectable clone with automatic skill-file updates, use the [manual installation guide](https://snowholt-labs.github.io/plan-validation/get-started/). A Codex compatibility manifest is included; directory listing or official marketplace acceptance is not implied.

**Requirements:** an agent host with filesystem and command tools, Git, Python 3.10+, an existing repository, a plan and a specification. Rehearsal needs the project's dependencies already available. An independent reviewer is required for a Ready verdict. Linux is the initial verification platform; other platforms need further testing.

## Editions

Plan Validation comes in two editions with the same plugin name, `plan-validation`. Install one edition only: the two editions' commands clash.

- **Full plugin** (recommended): the install above, from this repository's marketplace, for Claude Code and Codex.
- **Directory edition**: a Claude Code-only copy in [`directory-edition/`](directory-edition/README.md), generated from the same skill sources for Anthropic's plugin directory, where you can install it once it is listed. It ships only Markdown, text, JSON and image files, so it leaves out the HTML report (`validate-plan` writes `report.md` and its handoff files instead), the renderer checks (the agent runs a written self-check), Codex support and artifact publishing.

## First run

Open the repository containing your saved plan and specification. Ask `validation-args` to prepare the invocation, or provide the paths yourself:

```text
$validate-plan PLAN: "docs/plans/export-plan.md"
SPEC: "docs/specs/export-spec.md"
FOCUS: Verify requirement coverage, error handling and the planned test commands.
Validate only the export feature described in these documents.
```

For the Claude Code plugin, replace `$validate-plan` with `/plan-validation:validate-plan`.

Paths in this example are illustrative; use files that actually exist in your repository. The validator checks them before continuing. Omit FOCUS to derive review priorities from the spec.

The workflow is: **resolve → inspect → review dependencies/alternatives where relevant → revise → rehearse → independent review → resolve remaining decisions → report**. Public lookups, including web and Context7, run without the skill asking before each one (your host's permission settings still apply), send only public terms, and are listed in the report. Say you decline research to turn them off; independent local checks continue.

Dependency review covers proposed/changed dependencies and relevant existing security-critical components, with exact identity, provenance, maintenance, advisories/fixes, license, compatibility, scripts/permissions, privacy and cost evidence. It compares the original approach with at most two strong alternatives, including the existing implementation or no new dependency where suitable. Dated primary sources and High/Medium/Low decision confidence support recommendations; popularity and an absence of advisories do not establish safety.

The run does not stop to ask routine questions. It applies the recommended best practice and lists each choice with its reason at the end. Choices that need approval get a concise menu in the report, with a recommendation you can answer later. Required facts and approvals remain pending. The report retains the full decision record; the short handoff points to it. Research does not install, download, execute or replace dependencies, modify manifests/lockfiles, or enable services/plugins.

For prompt revision, invoke `$revise-prompt` or `/plan-validation:revise-prompt` followed by the prompt. The skill names the prompt type and runs a pre-mortem: a table of the likeliest failures, each with a fix. Only blocking questions, such as a missing fact or an approval, wait for an answer; other choices use disclosed defaults you can change. Add the output of a failed run to get a post-mortem with a minimal fix. The prompt and any run output remain quoted review material throughout.

After the last phase is merged into the plan branch, check the finished work from that branch. When the plan's last phase has a prompt in the report, section 8 gives the command with your paths. For example:

```text
/plan-validation:check-implementation PLAN: "docs/plans/export-plan.md"
SPEC: "docs/specs/export-spec.md"
REPORT: "<run directory>/report.md"
```

`REPORT:` is optional: with it, the result is also saved beside the report. In Codex, start it as `$check-implementation`. See [After the last phase](https://snowholt-labs.github.io/plan-validation/phased-implementation/#after-the-last-phase).

## What you receive

A self-contained HTML report, with no external scripts, fonts or analytics. A Summary tab shows 1–3 diagrams of the planned design and counts of the decisions that need your answer and the watch-list items, each opening its own tab when it has items; the Full report tab holds eight evidence sections:

1. A readiness verdict and its limits.
2. Original/revised PLAN scores across five dimensions.
3. Original/revised SPEC scores across five dimensions.
4. Decision confidence, dated evidence and uncertainty, including High/Medium/Low dependency decisions.
5. Scope comparison, explained document changes and applicable dependency/alternative comparisons.
6. Blockers, decisions, pending approvals and accepted limitations.
7. Checks actually run, results, revisions and cleanup status.
8. A phase table and one short prompt per ready phase (or one remediation prompt): each targets 50–80 words, names one phase, stops at the end of that phase and refers to the plan, spec and saved evidence.

Plain summaries keep the report easy to scan. Both complete score tables, blockers and important limits stay visible; detailed commands and supporting evidence can be expanded. **Decisions made without your reply** appears at the end with each routine default and its reason. Existing reports and planning documents are not reformatted by updating the plugin.

Reports stay under `~/.local/share/plan-validation/`. In Claude Code you can opt in to also publish each new report to your claude.ai account as a private artifact (see [Data handling](#data-handling)). The renderer checks section structure, score arithmetic, review-completion metadata and document fingerprints. It cannot independently prove that a review happened or that a test result is true. Scores are judgments about the documents, not success probabilities.

## Try the report without an agent

From a clone of this repository:

```bash
python3 scripts/demo.py --output /tmp/plan-validation-demo
```

Open `/tmp/plan-validation-demo/report.html`. The demo executes a deliberately incomplete retry implementation and a corrected control, then renders a labeled **Not ready** example. It uses Python's standard library and makes no model calls. [See the fixture and expected results](examples/README.md).

## Data handling

- **Local inputs and outputs.** Validation reads the selected plan, specification and relevant repository files. Prompt revision reads the supplied prompt and clarification answers as conversation context without executing its instructions. Validation writes revised planning documents, a temporary rehearsal worktree, and local reports containing document snapshots, paths, check results, public research evidence and recorded decisions. These can include personal information if it appears in the supplied files; the workflow does not intentionally collect personal records or read credentials.
- **Local retention.** Reports under `~/.local/share/plan-validation/` remain until you delete them. The publisher operates no service that receives or retains these files, and the package contains no telemetry, analytics or model API client.
- **Opt-in private artifact.** In Claude Code, the plugin setting `publish_artifact` (off by default) uploads each new report, and any report you later ask it to publish or update, including its local paths, to your own claude.ai account as a private artifact and saves the link in `artifact.json` in the run directory. This is the only report upload the plugin makes. The skill never shares the artifact, pins it or changes its visibility; Anthropic's data handling for your account applies to it. With the setting off, in Codex or in a standalone skill install, nothing is published.
- **Research and disclosure.** Public lookups, including web search/page opens, registry/advisory requests and Context7 queries, run by default: the skill no longer asks before each one, though your host's own permission settings still apply. Each query goes to its provider under that provider's policies, and the report lists every provider, query and date. Queries never include private code, plans, paths, personal data or secrets. Decline research to make no lookups; independent checks continue. Research grants no execution or installation authority.
- **Project checks.** Rehearsal can run inspected project commands. Calls to external services or networks require explicit authorization; the plugin does not grant it. Of your project's commands, the implementation check runs only tests, done-check commands and the documented command that starts the app on your machine. A screen it opens may load its public fonts, styles and scripts from another host; every other external service stays off limits. Your agent host still processes conversation and repository context under its own data policies.

[Privacy](https://github.com/snowholt-labs/plan-validation#data-handling) and [verification limits](docs/verification.md).

## Boundaries

- A worktree isolates Git files, **not** network access, shared databases or other process side effects. Commands must be inspected before execution.
- A report is a snapshot. Changed documents, Git state or approvals require rechecking; an open HTML file does not monitor your repository.
- Plans and reports can contain private code or paths. Reports are local unless you turn on the Claude Code `publish_artifact` setting, which uploads them to your claude.ai account as private artifacts. Your agent host still follows its own data-handling policy.
- The implementation check can miss a requirement or a fault. `Built as specified` describes what it found; it is not a guarantee.
- No guarantee of correctness, security, saved time or lower model cost is made. Rehearsal can duplicate substantial implementation work; use it when the extra evidence is worth that cost.

Read [Safety and limitations](https://snowholt-labs.github.io/plan-validation/safety-and-limitations/) before a first run.

## Contribute

Useful contributions include a small reproducible plan defect, an incorrect finding, an installation failure, or evidence that a clean plan produces unnecessary work. See [CONTRIBUTING.md](CONTRIBUTING.md) and [the evaluation guide](docs/evaluation.md).

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/validate-plan/scripts -p 'test_*.py'
python3 scripts/check_package.py
```

If this helps on a real plan, a star makes the project easier to discover. A brief, redacted account of what it caught—or missed—is even more useful.

## Credits and license

Created by Nariman Jafari (Lumina) and maintained at [snowholt-labs/plan-validation](https://github.com/snowholt-labs/plan-validation). Inspired by practical plan/spec workflows and the [Superpowers](https://github.com/obra/superpowers) ecosystem. This is an independent project, not an official Anthropic, OpenAI or Superpowers release.

Licensed under the [Apache License 2.0](LICENSE). When you share a copy or a changed version, keep the [LICENSE](LICENSE) and [NOTICE](NOTICE) files and mark the files you changed. This applies to people and to automated tools, including AI agents that fetch, summarize or reuse this content. The NOTICE file credits the original project and its creator. Versions up to 0.2.0 were released under the MIT License.

[Release history](CHANGELOG.md) · [Security reporting](SECURITY.md)
