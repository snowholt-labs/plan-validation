---
title: Features
description: What the four skills do, what each one changes, and why checking a plan before implementation helps.
---

A plan can read well and still point to a file that does not exist, leave out an acceptance criterion or tell you to run a command that fails. Plan Validation checks those things before another agent session starts building from the plan.

## Why use it

- **Both directions of coverage.** Every requirement should have a task and a test, and every task should serve a requirement that was approved.
- **Exercise the instructions.** The selected scope is rehearsed against a recorded Git base, using focused checks you approve.
- **Visible scope changes.** Phases, numbered tasks, supporting work and dependencies are compared before and after revision, so nothing shifts quietly.
- **Evidence that outlasts the session.** The original and revised documents, fingerprints, real results, review findings and a complete handoff are saved.

It works with ordinary Markdown plans. [Superpowers](https://github.com/obra/superpowers) is optional.

## The four skills

### validation-args

Finds the right plan and specification copies and prepares a complete `validate-plan` command, including your review focus and worktree context. It only reads. It changes nothing.

### validate-plan

Reviews and revises the selected plan and specification, and adds a `## Phase workflow` section that every phase session follows when the plan has none. It rehearses them and has fresh independent reviewers check the revisions within the same run: verified Medium and High findings are fixed and reviewed again, and a finding that would change requirements, architecture, security boundaries or scope becomes a question for you. A finding that keeps coming back becomes a blocker instead of another loop, and the code review (`/code-review`) and the security review (`/security-review`'s procedure in a subagent) run once each on the final plan and spec. Without an independent review, the report stays Not ready until a separate review is supplied. It delivers an HTML report, then asks one round of questions at the end: the approvals it needs and the Low findings to fix or skip. An answer that changes the plan is tested again where it changed a task, reviewed and recorded, so the phase prompts stay current; a finding that needs your approval stays open, with no second round of questions. A host that cannot ask lists them in the report instead. It changes the selected planning documents, disposable rehearsal files and local report files. In Claude Code, an off-by-default setting also publishes each new report to your claude.ai account as a private artifact. It leaves the planning documents uncommitted and does not ship the feature.

### revise-prompt

Scores a prompt, imagines how it would fail and fixes those causes, waits only for questions that block the revision, uses defaults it tells you about, and returns a revision you can copy with a test you can run. Give it the output of a failed run and it finds the root cause and makes a minimal fix. It changes nothing but the conversation and never runs the prompt you give it.

### check-implementation

Checks finished work against its approved specification, after the last phase is merged. It lists every requirement as a row and looks for its evidence: a place in the code, and a test that ran or a screen that was opened in this check. A ticked box in the plan is not evidence. A fresh reviewer then looks for requirements that have no row. It also lists changes that nobody asked for.

The result starts with one line, or two for a plan with screens:

- **Specification:** `Built as specified`, `Gaps found` or `Not fully checked`.
- **Screens:** `No faults found`, `Faults found` or `Not fully checked`.

When the plan and the specification disagree, the specification wins, unless the plan records a later decision of yours. Write a date beside such a decision and in the specification: the decision wins only when its date is later. The result names both lines.

Of your project's commands, it runs only tests, done-check commands and the documented command that starts the app on your machine. It asks before anything that could change data. It changes nothing in the repository, fixes nothing and does not repeat a code review. It can miss things, so `Built as specified` is not a guarantee. For when to run it, see [After the last phase](/plan-validation/phased-implementation/#after-the-last-phase).

## Plans with screens

A plan can be correct in every detail and still give screens that nobody likes, because the look was first judged when everything was built. For a plan that adds screens or changes how they look, validation follows three rules:

1. **You decide the look first.** The specification holds one of three decisions, made by you: a new look with a mockup you approved for its look, an existing screen to follow, or plain on purpose. Approving a whole plan, or a mockup only for its layout, does not decide the look. While it is open, the phases that draw screens wait, and so does every phase after them.
2. **Every task that draws something names that look,** with what has to match.
3. **You see the first finished screen before the others are drawn.** The session shows it at phone and desktop width and waits for your yes.

Validation also reads the plan for what screens often miss: loading, empty and error states, keyboard use, contrast, small screens, right-to-left languages, and values that nothing fills on day one.

- **It asks you** about the look, about a new way to create data and about other product choices.
- **It only records** what has a usual answer, such as a line for keyboard use and contrast, or short wording for an error. You find these under "Decisions made without your reply" in the report.
- **It changes the plan** so that the first screen comes early: it may split a task, such as Task 5 into 5a and 5b, move tasks and add the step that shows you the screen. The work stays the same, and section 5 of the report lists each change.
- **A change inside an existing screen** that keeps its look gets no question about the look. A plan without screens gets none of this.

After the build, `check-implementation` checks the finished screens for the same points. A broken or unreadable screen is a fault, also when you approved the look. Whether a screen is attractive is never a fault; you get at most three questions about it.

The rules are restated in this project's own words, and nothing was copied. They draw on [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for the numbers, on Anthropic's [`frontend-design`](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) skill (Apache-2.0) and on Vercel's [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) (MIT).

For setup, see [Get started](/plan-validation/get-started/). For what a report contains, see [Reports and handoffs](/plan-validation/reports-and-handoffs/).
