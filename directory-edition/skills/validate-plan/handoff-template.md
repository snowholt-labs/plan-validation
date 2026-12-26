# Fresh-session handoff

Write one launch prompt per ready phase, each targeting **50–80 words**, with an 80-word maximum for new reports. Fill paths, phase IDs and task lists from verified evidence; leave no placeholders. A shorter prompt is fine when sufficient. Do not paste hashes, test logs, dependency inventories, decision history or workflow instructions into it: those stay in the linked report, the plan's Phase workflow and repository instructions.

Each prompt names exactly one phase from the Run record's Phases table, in plan order, and stops at the end of that phase. Never expand a phase review to the whole plan. Pasting a prompt requests only the named phase; it grants no additional external-action permissions.

```text
Work in `[repository path]`. Implement Phase [N] (Tasks [first]–[last]) from `[PLAN path]`.

Read `[SPEC path]`, `[report.md path]`, its Run record and repository instructions. Confirm Phase [previous] is merged and the scope is still valid. Follow the plan's Phase workflow and recorded decisions, permissions and reviews; preserve unrelated work.

Do not ask to continue between steps. Pause only for the Phase workflow's stop reasons. Stop at the end of Phase [N] and print the Phase [next] prompt; do not start it. Report results and defaults.
```

Use the actual phase IDs from the Run record's Phases table for `[previous]` and `[next]` (for example `2a` and `2b`), never arithmetic on the ID. Write the tasks as a range in plan order (`Tasks 4–7`, or `Task 5` for one task); listing each task pushes a 4–5-task phase past 80 words. When a moved or split task leaves gaps, name only the phase's own tasks, without spaces (such as Tasks 1,2,5a), so that the prompt stays within 80 words; a range never spans a task of another phase.

Variants, each replacing the stop sentence, the merge check, the Phase workflow sentence or the pause sentence:

- **First phase of the plan:** drop "Phase [previous] is merged and", so it reads "Confirm the scope is still valid." In a phase-only validation, the first selected phase keeps the check and names the plan phase before it.
- **Last phase of the plan:** "Stop at the end of Phase [N]; it is the last phase." In a phase-only validation whose last selected phase is not the plan's last, use "Stop at the end of Phase [N]; it is the last validated phase."
- **Phase before a waiting phase:** "Stop at the end of Phase [N]; Phase [next] waits for [decision IDs]." Name only the decision IDs (for example `D1`, or `D1, D2 and D3`), because a descriptive decision pushes this variant past 80 words. Name the same IDs in the Waits for column of the waiting phases.
- **Plan with no Phase workflow section** (a read-only validation, which adds no block to the plan): "Follow recorded decisions, permissions and reviews; preserve unrelated work." instead of the Phase workflow sentence, and "Pause only for required approvals or unfixable failures." instead of the pause sentence.
- **Plan whose Phase workflow has no `<!-- phase-workflow: 2 -->` marker line under its heading** (an older block): "Pause only for required approvals or unfixable failures." instead of the pause sentence, because the older block has no stop reasons.

The self-check requires each ready-phase prompt to say `Stop at the end of Phase <id>` for its own phase only, never negated. In a new report, each ready-phase prompt after the first must also say `Confirm Phase <previous> is merged` for the ready phase before it, never negated. Keep the continuation, pause, merge-check and stop sentences when shortening; shorten the scope wording instead and point to Open items.

The continuation and pause sentences stop the implementing agent from pausing after each passing step or review to ask whether to continue, while keeping approval gates from repository rules and the report, such as a merge that needs the maintainer: the Phase workflow's stop reasons include any approval or authorization not already given, and the older pause sentence names required approvals directly. The stop sentence keeps the session inside its phase: the maintainer merges the phase and starts the next one in a fresh session.

The agent reads the report and its Run record before implementation to recover document hashes, Git state, approvals, research limits, defaulted choices and required reviews. Missing or changed evidence requires reconciliation first; a short prompt is not permission to skip those checks. Use absolute paths to the saved `report.md` so a fresh session can read it without a browser. Wrap each path in backticks; a backtick-quoted absolute path counts as one word (only a path with no spaces, or the PLAN or SPEC path or this run's `report.md`, quoted exactly; any other quoted span with spaces, such as a slash command, counts every word).

## Expected changes between phases

After the first phase, the plan branch has moved: earlier phases are merged into it and their task checkboxes are ticked. That is expected and is not drift. To check, compare the plan and spec with `revised-plan.md` and `revised-spec.md` in the report's run directory (for example with `diff`) and treat only these as expected: `- [ ]` to `- [x]` changes; a `Replaced on <date>` swap that changes nothing outside the `## Phase workflow` section (which ends with the block's docs-only paragraph, whatever heading follows, so it never holds a task) and leaves that section carrying the `<!-- phase-workflow: 2 -->` marker; and entries added under `## Parked findings` (and its heading, if new), each with an `Accepted:` line, with no other change to that section. Any other change to the plan, spec or approvals needs reconciliation before implementation.

The implementing session reads the report, not this template, so in section 8 put this one-line note before the prompts when there is more than one phase: `Between phases, earlier phases merged into the plan branch, ticked task checkboxes, a Replaced on <date> swap that changes only the Phase workflow section, never a task, and leaves it carrying the phase-workflow: 2 marker, and parked findings added with an Accepted: line, with no other change to the Parked findings section, are expected; compare the plan and spec with revised-plan.md and revised-spec.md in this run directory and reconcile any other change first.`

When an approval is recorded before any phase has merged, apply it and rewrite the report and handoff files as usual. Once earlier phases have merged, do not rewrite the old report: the live plan no longer matches its recorded hash, and its merged phases would get prompts again. Instead, validate the remaining phases as a phase-only validation in a new run directory, so the new report groups and prompts only the phases still to build. Keep the earlier report's phase IDs for those phases, so `Confirm Phase [previous] is merged` names a phase the maintainer knows.

When the user rejects the look itself at the first screen, neither case applies, even when no phase has merged: the phase's branch is kept, and "After a no to the look itself" in [ui-checklist.md](references/ui-checklist.md) says how to validate again and what the new prompt and note name.

## Ready after approvals and Not ready

For **Ready after approvals**, phases run in order, so a waiting phase holds back every later phase. Give prompts only for the ready phases before the first waiting phase, and end the last of them with the waiting variant naming the decision ID. Open items keeps the full approval record. When the first phase waits, no phase can start: section 8 holds one prompt that names what to resolve and says `Do not start dependent implementation.`, with no `implement`, `implements` or `implementing` (also with a `re` or `re-` prefix), except right after `not`, `cannot`, `n't` (straight or curly apostrophe) or `never` on the same line (such as `Do not implement`), or inside a backtick-quoted absolute path with no spaces (a path that starts with `/` needs a first segment without a colon and, without a file extension, a second segment, so a quoted slash command such as `/feature-dev:implement` or `/implement/` is not a path; a quoted span with spaces is text, except a PLAN or SPEC path, or this run's `report.md`, quoted exactly). It starts no phase: no `Stop at the end of Phase`, and no `Start Phase` or `Begin Phase` except right after `not`, `cannot`, `n't` or `never` (such as `Do not start Phase 1`).

For **Not ready**, use one short remediation prompt instead of phase prompts. Name the blocker and point to the same documents/report for its evidence, permissions and required checks. Include `Do not start dependent implementation.` It starts no phase: no `Stop at the end of Phase`, and no `Start Phase` or `Begin Phase` except right after `not`, `cannot`, `n't` or `never` (such as `Do not start Phase 1`). Use no `implement`, `implements` or `implementing` (also with a `re` or `re-` prefix), except right after `not`, `cannot`, `n't` (straight or curly apostrophe) or `never` on the same line (such as `Do not implement`), or inside a backtick-quoted absolute path with no spaces (a path that starts with `/` needs a first segment without a colon and, without a file extension, a second segment, so a quoted slash command such as `/feature-dev:implement` or `/implement/` is not a path; a quoted span with spaces is text, except a PLAN or SPEC path, or this run's `report.md`, quoted exactly). Preserve these rules for historical reports without rewriting their saved prompts.

## The check after the last phase

When the plan's last phase has a prompt in this report, section 8 names the check of the finished work. Write this line once, unfenced, after the done-check lines and before the between-phases note, when there is one, and the prompts:

```text
When the last phase is merged into `<plan branch>`, run `/plan-validation:check-implementation` there: PLAN: "<absolute path>" SPEC: "<absolute path>" REPORT: "<absolute path of report.md>".
```

`<plan branch>` is the branch that the phases are delivered to. Leave the line out of a Not ready report, of a report whose last phase waits, and of a validation that stops before the plan's last phase. It is never part of a prompt.

## Suggested effort

Before the fenced prompts, add one line suggesting a reasoning effort for the next sessions (implementation or remediation), with a short reason; one line covers all phases. For example: `Suggested effort: medium. Two small tasks with focused tests.` Recommend the lowest level that fits: low for documentation-only or mechanical edits, medium for routine tasks with clear tests, and high for migrations, security boundaries, concurrency or several dependent phases. Suggest a higher host-specific level only when the evidence shows high would not be enough. This is advice: the user sets the effort in their host. Do not put it inside the prompt, set it in skill metadata or require it.
