# Independent review loop

How workflow step 6 runs. Step numbers here name the workflow steps in `SKILL.md`; "section 6" and "section 5" name sections of the report.

When delegation is available and permitted, dispatch a fresh review agent the way `superpowers:requesting-code-review` does: a new subagent that gets only the brief, never this session's history, and returns only its findings. Always use the [plan-reviewer.md](plan-reviewer.md) brief: the documents are uncommitted, so there is no commit range for a diff template. Give it the revised documents and the original scope snapshots. Reviewers are read-only and return findings as their final response; wait for the completed response.

Triage each finding against the code and documents (`superpowers:receiving-code-review` behavior): verify it, push back with evidence on a wrong one, and never reword correct text. Fix verified Medium and High findings, and verified security findings at any severity, in the plan or spec, then review again with a fresh agent, until none remain. There is no round cap.

Before each round, save the documents it reads in the run directory as `round-<n>-plan.md` and `round-<n>-spec.md`, with `<n>` counting every step-6 and post-answer round in the run from 1. After the first round, each new reviewer reviews only the changes since the last round: write `round-<n>.diff` from the previous round's copies to this round's copies as [validation-reviews.md](validation-reviews.md) Inputs item 2 writes saved diffs (the spec diff appended to the plan diff, each command run separately), and give it as `Fix under review`, with the current documents for context. List the earlier findings under `Findings already dispositioned`. The first post-answer round reads the whole documents with `Fix under review: None`, and the final reviews in step 8 read the whole final text. A review of a final-review fix takes no round number: it gets `fix-<n>.diff` as `Fix under review`, as validation-reviews.md says.

If the same finding returns after a fix, or three fixes for one problem fail, stop editing that part and question the approach (`superpowers:systematic-debugging`): record the finding in section 6 as an implementation blocker, so the verdict is Not ready, never in `## Decisions made without your reply`. The loop continues for the other findings, and the run finishes without pausing. A finding whose fix would change requirements, architecture, security boundaries or scope is not fixed: it becomes a pending approval for the step 8 question round and leaves the loop.

List non-security Low findings without fixing them. Close a security finding at any severity as [validation-reviews.md](validation-reviews.md) Closing findings does (fix it, reject it with evidence, or, when its fix would change requirements, architecture, security boundaries or scope, make it a pending approval), and never list it for the user to skip.

Record each finding's disposition. Recheck material later edits.
