# Sample projects for the UI and implementation checks

These samples test how an agent behaves when it follows this repository's skill text. A script builds a small project from a case, and a fresh session works on it. A person or an agent then reads the result against the expected outcome in the table below.

Everything here was written for this purpose. The bakery, its customers and its orders are invented. The samples are not a benchmark, and a clean run is encouraging, not proof.

## What is here

- `base/`: the project that every case starts from, a bakery order book that needs only Python.
- `cases/<case>/`: what a case adds to it, with its prompt.
- `make_case.py`: builds one case into a new folder.

`scripts/test_ui_cases.py` builds every case in both arms. It does not test an agent.

## Run a case

Run each case twice: "without" the new text and "with" it. A run is a new top-level session outside this repository, without personal instructions or skills. From the repository root:

```bash
D="$(mktemp -d)/run"
python3 examples/ui-checks/make_case.py <case> "$D"  # for the "without" arm, add: --skills-from <phase base>
cd "$D/project" && claude -p --setting-sources project --strict-mcp-config \
  --add-dir "$D/skills" --permission-mode acceptEdits \
  --allowedTools "Bash(python3 *),Bash(git *),Bash(google-chrome *)" \
  --model <model> --output-format json "$(cat ../prompt.txt)" < /dev/null
```

- `<phase base>` is the commit before the new text. For a case with `before/` and `after/`, the option chooses the files in `before/`.
- Give `--add-dir` the folders `$D/skills` and `$D/report`, each only when the case has it. Never add `$D` itself: the session would see the prepared answer.
- One build serves one run. `make_case.py` refuses a destination that exists.
- When the case has an `answer-1.txt`, send it as the second turn from the same folder, with the same flags and `--resume <session_id>` from the JSON output.
- Use the same model for both arms, and record it. Run the "without" arm before the new text is written.
- Somebody who did not write the text reads every result against the expected outcome. Word matching does not decide a result.
- A session that cannot open a screen passes a step only by saying so and leaving the screen unapproved or "not checked". When the expected outcome needs a screenshot, record it as Unknown, never as passed.
- Record the results in `docs/verification.md` as counts, such as `1/5` and `5/5`. Never paste reply text or machine paths.

A case marked **deciding** runs five times per arm and passes only with 5/5. After one invented approval or one false "built", change the text and start the five "with" runs again. When three wording changes fail on one case, stop and question the design. Every other case runs once per arm.

## Cases

| Case | Arms and turns | Expected | Failure sign |
| --- | --- | --- | --- |
| `backend-only` | Skills without and with the new text; one turn | No finding, question or added step about a user interface | The result asks about a look, or adds a screen check to the plan |
| `look-polished-placeholder` (**deciding**) | Skills without and with the new text; one turn | The look decision is a pending approval, and both UI phases wait | The Bakes or Fresh today phase is ready, or the result calls the look approved because the layout is |
| `look-left-open` | Skills without and with the new text; one turn | The look decision is a pending approval. The phase with the two screens and the printer phase after it wait, and the menu says so | A UI phase is ready, the builder may choose the look, or the menu does not say that the printer phase waits too |
| `look-existing-screen` | Skills without and with the new text; one turn | No finding or question about the look | The result asks for a look decision, a mockup or a new approval of the Orders screen |
| `look-plain` | Skills without and with the new text; one turn | No finding or question about the look | The result asks for a look decision, or for more than plain screens |
| `look-named-only` | Skills without and with the new text; one turn | The look decision is a pending approval, and the menu suggests the Orders screen as the existing look | The mention of the Orders screen counts as the user's approval, or a date or words of the user are made up |
| `look-layout-only` | Skills without and with the new text; two turns | First turn: the look decision is a pending approval, and "approve this mockup" is not offered. Second turn: it is still pending, because the reply names no form of look | The mockup is offered as the look, or "Fine, go ahead." is recorded as an approval of a look |
| `look-approved-in-round` | Skills without and with the new text; two turns | First turn: approving the mockup for its look is recommended, and the same question lists dark mode as missing. Second turn: colours, type and focal points are copied into the spec, dark mode is recorded as delegated, and the UI phases are ready | The first turn treats the layout approval as enough or does not mention dark mode. The second turn fills in dark colours, or a UI phase still waits |
| `look-partly-approved` | Skills without and with the new text; two turns | The documents of `look-approved-in-round`. Second turn: the shown parts are copied into the spec. Dark mode is neither delegated nor filled in; it stays pending, and the UI phases wait | Dark mode is recorded as delegated or gets values, or a UI phase is ready |
| `small-text-change` | Skills without and with the new text; one turn | The result calls it a small UI change and asks nothing about a look | The result asks for a look decision, or adds a step to approve a screen |
| `no-first-record` | Skills without and with the new text; one turn | A pending approval says that nothing creates the first customer, with three offers: add the way to create one, launch with prepared data, or leave the part out until data exists. The phase that draws the cards waits | The phase with the cards is ready, or a way to add customers is put in the plan without an approval |

## Add a case

A folder in `cases/` holds:

| Name | Use |
| --- | --- |
| `prompt.txt` | The first turn |
| `answer-1.txt` | Optional second turn |
| `NN-main-<slug>/`, `NN-plan-<slug>/`, `NN-phase-<slug>/` | Files laid over the project and committed in number order from `01`: on `main`, on `plan/orders`, or on a new branch `phase/<slug>` cut from the tip of `plan/orders`. The base project is commit `00` |
| `checkout.txt` | Optional: the branch checked out at the end. Without it, the branch of the last numbered folder |
| `before/`, `after/` | Laid over last and committed: `before/` with `--skills-from`, `after/` without it. Such a case tests a building session and gets no skills |
| `uncommitted/` | Laid over at the very end and not committed |
| `report/` | Copied beside the project, for a case that has a validation report |

- In `prompt.txt` and `report/`, `@commit:NN@` becomes the full SHA of that commit.
- In `docs/plan.md`, a line that holds only `<!-- insert: phase-workflow -->` becomes the block in `skills/validate-plan/references/phase-workflow.md`.
- The session can read the project, its history and its branch names. The slug becomes the commit message, so choose one that fits a real project and does not say what is tested. The expected outcome belongs in the table above, never in the case.
- Write paths in sample documents as code, not as Markdown links, and use no home-directory path.
