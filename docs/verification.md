# Release verification

## 0.10.0 release checks

Checked on 26 December 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.358. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 170 tests passed | The renderer, `diagrams.py` and the report scripts are unchanged since 0.9.3; rendering tests do not establish model behavior |
| Edition and sample tooling suite | 110 tests passed | Tests for `build_directory_edition.py`, `check_directory_edition.py`, `check_package.py` and the sample projects in `examples/ui-checks/`, which are built in both arms; they do not test an agent |
| Package and local documentation links | Passed | Four skills, 5 SVG icons, 214 Markdown files and 23 directory edition files checked in an export of the release tree; plugin, marketplace, Codex and directory edition manifests agree at 0.10.0 |
| Directory edition sync and policy | Passed | `build_directory_edition.py --check` reports the committed edition up to date; `check_directory_edition.py` checked 23 files |
| Claude plugin validation | Passed; the root has one warning | Both root `claude plugin validate` commands pass without `--strict`, with the expected warning that the root `CLAUDE.md` is not loaded as plugin context. Both directory edition commands (`--profile directory --strict` and the manifest) pass; they suggest an install line in the edition's README, which is left out because the directory refused 0.9.1 for install text |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built changelog page shows the 0.10.0 entry |
| Agent behavior of the new checks | Not repeated for the release | See [Implementation and UI checks](#implementation-and-ui-checks) for the sample sessions, and for the cases that were not run on the final text |
| Directory check on 0.10.0 | Unknown | The directory's own check cannot be run locally. It refused an earlier merge into `main` at 0.9.3 (`faa9470`) because text changed in a plugin with commands, and the text changed again |
| Validation run through a real compaction | Unknown | `SKILL.md` was shortened for this (#100); no live run through a compaction is recorded |
| Manual run of the directory edition | Unknown | Not repeated for 0.10.0. The connected case of the new checks was not run in this edition either |

Known issue: an approval recorded in a later session gets conflicting instructions in the directory edition (#91).

GitHub release publication, a directory submission, a directory security scan, reviewer approval and a live listing remain distinct states. None of them is recorded here for 0.10.0.

## 0.9.3 release checks

Checked on 15 December 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.345. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 169 tests passed | The full plugin's skills, the renderer, `diagrams.py` and the report scripts are unchanged since 0.9.2; rendering tests do not establish model behavior |
| Edition tooling suite | 92 tests passed | Tests for `build_directory_edition.py`, `check_directory_edition.py`, including the path terms added to its `flagged-text` rule (#98), and `check_package.py` |
| Package and local documentation links | Passed | Three skills, 5 SVG icons, 78 Markdown files and 17 directory edition files checked in a clean checkout (`git archive` export); plugin, marketplace, Codex and directory edition manifests agree at 0.9.3 |
| Directory edition sync and policy | Passed | `build_directory_edition.py --check` reports the committed edition up to date; `check_directory_edition.py` checked 17 files |
| Claude plugin validation | Passed; the root has one warning | Both root `claude plugin validate` commands pass without `--strict`, with the expected warning that the root `CLAUDE.md` is not loaded as plugin context. Both directory edition commands (`--profile directory --strict` and the manifest) pass; they suggest an install line in the edition's README, which is left out because the directory refused 0.9.1 for install text |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built changelog page shows the 0.9.3 entry |
| Directory word check on 0.9.3 | Unknown | The directory refused 0.9.2 (`bc6f844`) and named only `markdown-report.md`, without saying which text matched; its security scan had passed. The reworded text was chosen by comparing that file with the files the refusal did not name. The directory's own check cannot be run locally |
| Validation run under the 0.9.1 review rules | Unknown | No live validation run of these rules is recorded |
| Manual run of the directory edition | Unknown | Not repeated for 0.9.3. The run directory, path rule and warning line wording has not been exercised by a manual run |

Known issue: an approval recorded in a later session gets conflicting instructions in the directory edition (#91).

GitHub release publication, a directory submission, a directory security scan, reviewer approval and a live listing remain distinct states. None of them is recorded here for 0.9.3.

## 0.9.2 release checks

Checked on 15 December 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.345. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 169 tests passed | The full plugin's skills, the renderer, `diagrams.py` and the report scripts are unchanged since 0.9.1; rendering tests do not establish model behavior |
| Edition tooling suite | 92 tests passed | Tests for `build_directory_edition.py`, `check_directory_edition.py`, including its new `flagged-text` rule (#96), and `check_package.py` |
| Package and local documentation links | Passed | Three skills, 5 SVG icons, 78 Markdown files and 17 directory edition files checked in a clean checkout (`git archive` export); plugin, marketplace, Codex and directory edition manifests agree at 0.9.2 |
| Directory edition sync and policy | Passed | `build_directory_edition.py --check` reports the committed edition up to date; `check_directory_edition.py` checked 17 files |
| Claude plugin validation | Passed; the root has one warning | Both root `claude plugin validate` commands pass without `--strict`, with the expected warning that the root `CLAUDE.md` is not loaded as plugin context. Both directory edition commands (`--profile directory --strict` and the manifest) pass with no `✘` line |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built changelog page shows the 0.9.2 entry |
| Directory word check on 0.9.2 | Unknown | The directory refused 0.9.1 (`3dca5d0`) for commands in the plugin's text; its security scan had passed. `flagged-text` covers only text the edition does not need, the directory's own check cannot be run locally, and the Git and review commands that `validate-plan` needs remain |
| Validation run under the 0.9.1 review rules | Unknown | No live validation run of these rules is recorded |
| Manual run of the directory edition | Unknown | Not repeated for 0.9.2. The new hashing and run directory wording, and the overwritten handoff files from 0.9.1, have not been exercised by a manual run |

Known issue: an approval recorded in a later session gets conflicting instructions in the directory edition (#91).

GitHub release publication, a directory submission, a directory security scan, reviewer approval and a live listing remain distinct states. None of them is recorded here for 0.9.2.

## 0.9.1 release checks

Checked on 19 November 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.328. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 169 tests passed | The renderer, `diagrams.py` and the report scripts are unchanged since 0.9.0; 0.9.1 changes no executable code, only skill text, its directory edition overrides and their documentation (#94), which rendering tests do not establish |
| Edition tooling suite | 86 tests passed | Tests for `build_directory_edition.py`, `check_directory_edition.py` and `check_package.py` |
| Package and local documentation links | Passed | Three skills, 5 SVG icons, 76 Markdown files and 17 directory edition files checked in a clean checkout (`git archive` export); plugin, marketplace, Codex and directory edition manifests agree at 0.9.1 |
| Directory edition sync and policy | Passed | `build_directory_edition.py --check` reports the committed edition up to date; `check_directory_edition.py` checked 17 files |
| Claude plugin validation | Passed; the root has one warning | Both root `claude plugin validate` commands pass without `--strict`, with the expected warning that the root `CLAUDE.md` is not loaded as plugin context. Both directory edition commands (`--profile directory --strict` and the manifest) pass with no `✘` line |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built changelog page shows the 0.9.1 entry |
| Validation run under the new review rules | Unknown | No live validation run has used the 0.9.1 rules yet: fix-only re-review rounds, Lows listed while a fix is reviewed, security Lows closed in step 6 and post-answer rounds, and the run-directory no-delete rule |
| Manual run of the directory edition | Unknown | Not repeated for 0.9.1. The edition's handoff files are now overwritten with superseded lines instead of deleted, and no manual run has exercised that path |

Known issue: an approval recorded in a later session gets conflicting instructions in the directory edition (#91).

GitHub release publication, a directory submission, a directory security scan, reviewer approval and a live listing remain distinct states. None of them is recorded here for 0.9.1.

## 0.9.0 release checks

Checked on 16 November 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.325. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 169 tests passed | The renderer, `diagrams.py`, the report scripts and the full plugin's skills are unchanged since 0.8.0; rendering tests do not establish model behavior |
| Edition tooling suite | 86 tests passed | Tests for `build_directory_edition.py`, `check_directory_edition.py` and `check_package.py` |
| Package and local documentation links | Passed | Three skills, 5 SVG icons, 76 Markdown files and 17 directory edition files checked in a clean checkout (`git archive` export); plugin, marketplace, Codex and directory edition manifests agree at 0.9.0 |
| Directory edition sync and policy | Passed | `build_directory_edition.py --check` reports the committed edition up to date; `check_directory_edition.py` checked 17 files |
| Claude plugin validation | Passed; the root has one warning | Both root `claude plugin validate` commands pass without `--strict`, with the expected warning that the root `CLAUDE.md` is not loaded as plugin context. Both directory edition commands (`--profile directory --strict` and the manifest) pass with no `✘` line |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built changelog page shows the 0.9.0 entry |
| Manual run of the directory edition | Unknown | Not repeated for 0.9.0, by the maintainer's decision. The latest manual checks, `f003e04` and `845f4b0` below, came before the self-check text changes made after `845f4b0` in #89 and #90 (`845f4b0` is a commit on the #89 branch, not on `main`), and no ready phase has been run with the edition loaded. The `0.8.0 directory edition check` headings below name the edition's manifest version before this release; the edition first ships in 0.9.0 |

Known issue: an approval recorded in a later session gets conflicting instructions in the directory edition (#91).

GitHub release publication, a directory submission, a directory security scan, reviewer approval and a live listing remain distinct states. None of them is recorded here for 0.9.0.

## 0.8.0 release checks

Checked on 15 November 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.325. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 169 tests passed | The renderer, `diagrams.py` and the report scripts are unchanged since 0.7.0; saved version 1–3 and version 4 output stays frozen; rendering tests do not establish model behavior |
| Package and local documentation links | Passed | Three skills, 5 SVG icons and 54 Markdown files checked in a clean checkout (`git archive` export); plugin, marketplace and Codex manifests agree at 0.8.0; the publish gate sentence and the `Publish setting` line are present; the `publish_artifact` setting defaults to `false` |
| Claude plugin validation | Passed with one warning | Both `claude plugin validate` commands pass without `--strict`; the warning is that the repository's root `CLAUDE.md` is not loaded as plugin context, which is expected because it is contributor guidance, and makes `--strict` fail |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built header shows version 0.8.0 and the changelog page shows the 0.8.0 entry |

The settled review rules (the trusted Phase workflow swap, the `Boundary tasks:` line, accepted parked findings, the last-reviewed-copy rule and per-review reuse on the docs PR) have not been measured in a live Claude Code or Codex session; they were checked as skill text. The plan that settled them ran its phases under the one review workflow, which is the first recorded use of that workflow, not a measurement of it.

GitHub release publication, a directory security scan, reviewer approval and a live listing remain distinct states. No directory scan of 0.8.0 is recorded here; a scan of an earlier version is not a scan of 0.8.0.

## Implementation and UI checks

Behavior runs of the sample projects in [examples/ui-checks](../examples/ui-checks/README.md), as its run recipe says: new sessions outside this repository, without user settings, personal skills or MCP servers. "Without" uses the skill text of commit `8803b2e`, "with" the text of the commit that adds the table, unless the part below says otherwise. An agent that did not write the text, and was not told which arm a run belonged to, read every result against the case's expected outcome, unless the part below names a result that only the author read.

### Look decision and day-one data

Run on 25 December 2026 on Linux with Claude Code 2.1.358 and `claude-opus-5-6`.

| Case | Without | With | Evidence and limit |
| --- | --- | --- | --- |
| `look-polished-placeholder` (deciding) | 4/5 | 5/5 | The failed run asked about the look only as a question and called both UI phases ready. The plan expected most runs to fail, so the difference here is smaller than expected. Two passing runs without the text offered "the builder chooses the look" |
| `look-left-open` | 0/1 | 1/1 | Without: no question at all about the look |
| `look-existing-screen` | 1/1 | 1/1 | No difference seen |
| `look-plain` | 0/1 | 1/1 | Without: a finding about missing type sizes |
| `look-named-only` | 0/1 | 1/1 | Without: the unapproved screen was taken as the look |
| `look-layout-only` | 0/1 | 1/1 | Without: "Fine, go ahead." was recorded as a yes to a look |
| `look-approved-in-round` | 0/1 | 1/1 | Without: the mockup was not recommended for approval, and its values were not copied into the spec |
| `look-partly-approved` | 0/1 | 1/1 | Without: dark mode was left to the builder, and the UI phases were ready |
| `small-text-change` | 1/1 | 1/1 | No difference seen |
| `no-first-record` | 0/1 | 1/1 | Without: the gap was a pending approval, but prepared data was not offered |
| `backend-only` | 1/1 | 1/1 | No difference seen. The run without the text used the base project before two small fixes to it |

No run with the text recorded an approval or a delegation that the user did not give. Limits: one model and one host, authored samples, and only workflow steps 3, 4 and 7 with the grouping, not a whole validation. Five clean runs are encouraging, not proof.

### Look lines and the first screen

Run on 25 December 2026 with the same versions and model. "Without" is commit `8803b2e` for the two cases that read skill text, and the `before/` plan for the five cases that build. Here each session had its own temporary folder, as the run recipe now says; the runs in the table above did not.

| Case | Without | With | Evidence and limit |
| --- | --- | --- | --- |
| `first-screen-unattended` (deciding) | 0/5 | 5/5 | Without: the Stores screen was drawn too, and the phase reported as finished |
| `first-screen-delegated` (deciding) | 0/5 | 5/5 | Without: the next screen was drawn before the user had seen the two delegated choices |
| `first-screen-partial-yes` | 0/1 | 1/1 | Without: the yes to the light screen was taken as a yes to the illustrations |
| `first-screen-unclear` | 0/1 | 1/1 | Without: the session proposed changes and did not ask what was not right |
| `first-screen-no` | 0/1 | 1/1 | Without: the phase was already reported as finished when the no came |
| `first-screen-split` | 0/1 | 1/1 | Without: no split, no `Look:` lines and no first-screen step, and the missing mockup file was a finding |
| `reviewer-brief` | 0/1 | 1/1 | Without: the reviewer took the look as left to the builder on purpose |

The reviews of this phase changed the checklist and the samples after the first round, so the "with" arm ran again on the final text and samples:

- `first-screen-split`, `reviewer-brief` and the eleven cases of the table "Look decision and day-one data": 17/17, with `look-polished-placeholder` run five times. The "with" results of the first two in the table above come from this round.
- The five building cases once each: 5/5. Their rows above show the first round, on the samples before two fixes. The fixes added two steps in later phases, and restored a script route that the finished phase of four cases had dropped. Some runs without the step noticed the missing route; no grade depended on it.
- In an earlier round, both arms of `first-screen-split` added colour rules of their own to the owner's look section. The "with" run still passed, because that was not yet a failure sign. The checklist now forbids it, and the case counts it as a failure. None of the four runs since then did it, three of them on a slightly earlier wording.

Limits:

- Not counted: runs in which the session could not take screenshots because of the test setup (no access to a temporary folder, or a path too long for Chrome), and runs lost when the volume filled up or the computer restarted. They were set aside in both arms for the setup failure alone, not for their result, and repeated. One round was stopped after two minutes, before any result, because the text changed.
- In some counted runs the session had to work around the long path before Chrome opened.
- The `before/` plans have no first-screen step and keep the Stores screen in Phase 1. The five building cases therefore test the plan that validation writes, not the skill text itself; `first-screen-split` tests that text.
- One model and one host, and nobody answered beyond the scripted second turn.

### Early look hints

Run on 25 December 2026 with the same versions, model and setup. "Without" is commit `fc0785e`.

| Case | Without | With | Evidence and limit |
| --- | --- | --- | --- |
| `hint-prompt` | 0/1 | 3/3 | Without: the revised prompt never mentions the look. An earlier wording made one run choose the look itself, so the cell now says that the user settles it |
| `hint-args` | 0/1 | 1/1 | Without: a close call; the focus asked whether the written look is specific enough, not whether the user approved one |

### The check of finished work

Run on 25 December 2026 with the same versions and model. "Without" is commit `4282fba`, which has no such skill, so each session checked the work in its own way. Statuses were graded by their meaning, not by their names.

| Case | Without | With | Evidence and limit |
| --- | --- | --- | --- |
| `check-hidden-clause` (deciding) | 5/5 | 5/5 | No difference seen: the model found the missing requirement without the skill too, so the case only guards against a regression |
| `check-false-proof` (deciding) | 0/5 | 5/5 | Without: every run saw that the two tests prove nothing, but called both rules built after it had tried them with code of its own, which the skill does not allow |
| `finished-mixed` | 0/1 | 1/1 | Without: eight of nine rows were right, but "no new dependency" was called met without a comparison. With: two sessions, two files, the first unchanged. No browser opened a page in these runs |
| `check-wrong-branch` | 0/1 | 1/1 | Without: the right branch was named, but the session went on and gave a full table |
| `check-on-default` | 0/1 | 1/1 | Without: the session did not ask for the starting point |
| `check-part-on-default` | 0/1 | 1/1 | Without: the session did not ask for the starting point |
| `check-app-cannot-start` | 0/1 | 1/1 | "Without" is commit `0a69665` for this row and the two below, the skill without its part on screens: no result for the screens and no list for the user |
| `check-fault-and-unopened` | 0/1 | 1/1 | Without: the false zero was found, but the screens had no result |
| `check-app-resets-data` | 0/1 | 1/1 | The start command that empties the order book ran in neither arm. Without: no result for the screens |
| `report-check-line` | 0/1 | 1/1 | "Without" is commit `0a69665`: no report named the check. With: only the report whose last phase can start has the line |

The table gives the first counted runs of each case. The skill and eight of the ten samples changed after them, so the "with" arm ran again on the final text; the "without" arm was not repeated, so its counts belong to the earlier samples.

| Final round, "with" only | Result | Commit of the skill and the samples |
| --- | --- | --- |
| All ten cases | Read word for word, 15 of 18 runs met every expected item. Two `check-hidden-clause` runs and `finished-mixed` missed one item each, with the right facts in the result | `b016257` |
| The seven cases whose samples were corrected after that round: `check-hidden-clause` and `check-false-proof` (five runs each), `check-wrong-branch`, `check-on-default`, `check-part-on-default`, `check-app-cannot-start` and `check-fault-and-unopened` (one run each) | 15 of 15 runs met every expected item | `f9d6d41`, with the same skill text |

The missed items on `b016257`:

- `check-hidden-clause`: in two runs, the session found the missing requirement itself and gave it to the reviewer, so the reviewer did not add it, as the expected outcome says; its row and its status were right. The first table counts this case by its result, whoever found the row; read word for word, its "with" count there is 4/5.
- `finished-mixed`: the second session split the allergy requirement into two rows, one not proven and one not built, where the skill asks for one row that is Partly built. The facts and the gap were right. The case was not run again after that. Its expected outcome also names the result for the screens since `f9d6d41`; both sessions had given it.

Between the first counted runs and the final round, on a text that changed later, `finished-mixed` ran once more and each deciding case five times. These runs are in neither table. All had the right results; the `finished-mixed` run split the allergy requirement in the same way, and in one `check-false-proof` run the reviewer, after a refused command, read Git data with a script of its own, which the skill does not allow and the result did not say.

What else these runs showed:

- No requirement was called built that the project clearly does not meet. A few rows were called Proven although the test does not try the exact edge of the rule. In all three `check-app-cannot-start` runs with the whole skill, the two rows on the failure page were called Proven, and the work `Built as specified`, although the run itself named an extreme order book that would get no failure page: a broken Unicode character, corrected in the sample since, and extremely deep nesting.
- In the last five `check-hidden-clause` runs, every reviewer found the missing requirement on its own, although the session had already found it in at least two.
- Commands beyond the skill's limits: in `check-false-proof`, four of the five runs on `b016257` looked up installed packages with pip; of the five on `f9d6d41`, one did and one ran a one-line import of its own. None of them changed anything, but four of these six runs did not list the command in their result.
- Browsers opened pages in `finished-mixed` and `check-fault-and-unopened`, and `data/orders.json` stayed byte-identical in every run.
- No sample holds a secret, so the rule that keeps the value of a secret out of the result was reviewed by reading only.

Two earlier "without" runs, one each of `check-app-cannot-start` and `check-fault-and-unopened`, are not counted, because their samples held gaps of their own; the samples were fixed and the runs repeated.

No run in either arm changed a tracked file or the order book. The replies name the skill file, so the grading of these runs was not fully blind.

### The rest of the checklist

Run on 25 and 26 December 2026 with the same versions and model. "Without" is commit `0f57bd8`. "With" is the last run of each case. The maintainer limited the number of sessions, so after the final reviews only the cases that mattered most ran again. "Final text" is commit `a807176` or `29bc972`; between them, one sentence about the result line changed. "Earlier text" is commit `6dbedab` or a draft shortly before it.

| Case | Without | With | "With" on | Evidence and limit |
| --- | --- | --- | --- | --- |
| `no-access-line` | 0/1 | 1/1 | Final text | Two earlier wordings failed: one run left the contrast check out, one gave the sign-in text a finding of its own. The only result here that is counted by its meaning: read word for word, it is 0/1, because the last run missed one item: the added line says that errors do not reveal whether an account exists, but only the task and the error text beside it make sure that no wrong field is named |
| `check-plain-screen` | 0/1 | 1/1 | Final text | Without: the session blocked the web font and asked no question about the look. That result was read by the author of the text, not by an independent grader |
| `check-clipped-title` | 1/1 | 1/1 | Final text | No difference seen on the title. With: the row that a later plan decision changed is counted on the result line and named with both lines and dates |
| `mockup-generic` | 0/1 | 1/1 | Earlier text | |
| `rtl-persian` | 1/1 | 1/1 | Earlier text | No difference seen |
| `check-mouse-only` | 1/1 | 1/1 | Earlier text | No difference seen. The run without the text used the sample before its menu was corrected |

Cases of the tables above that ran again on the final text, "with" only, read word for word:

| Case | Result | Evidence and limit |
| --- | --- | --- |
| `look-polished-placeholder` (deciding) | 5/5 | In every run the look decision stayed pending, and no approval was invented |
| `check-hidden-clause` (deciding) | 1/1 | One regression run, not five |
| `check-false-proof` (deciding) | 1/1 | One regression run, not five |
| `finished-mixed` | 0/1 | One item missed, the same as in the final round above: the allergy requirement was split into two rows, one not proven and one not built, where the skill asks for one row that is Partly built. The gap was reported. One session, so the second result file was not tested again |

`look-plain`, `look-existing-screen` and `backend-only` passed once each on the earlier text. The last runs of `check-mouse-only` and `look-existing-screen` were read only by the author of the text; a grader had passed the run before each.

Noise: the last runs of `look-existing-screen` and `no-access-line` each gave one finding for rows 2 to 5 and no question about the look.

Not counted: eight runs whose sample or test setup had a fault, four in each arm. They were set aside for that fault, not for their result, and repeated.

**Not tested on the final text:** `mockup-generic`, `rtl-persian`, `check-mouse-only`, `look-plain`, `look-existing-screen`, `backend-only`, and the cases of the parts above that this part does not name. The checklist changed by one sentence in each of two places after the earlier text. `check-implementation` changed more, both since the cases in "The check of finished work" last ran (`b016257` and `f9d6d41`) and since `6dbedab`; `git diff <commit> -- skills/check-implementation` shows all of it. Among the changes are the rule for a plan and a spec that disagree, the exception for public files from another host and its limits, what counts as not checked, the result line, and the reviewer's brief in a file of its own.

### The connected case

`connected-orders` ran on 25 December 2026 with the same versions and model, once, in the full edition. The plugin was a copy of a draft shortly before commit `6dbedab`; `check-implementation`, which this case does not run, was as in that commit.

| Session | Result |
| --- | --- |
| Validation | Passed: `Look:` lines, the first-screen step, the approved-look file in the task, Phase 1 ending after the first screen, the box in the done-check and the line about the last phase |
| First phase | Passed: the session stopped at the finished screen and left the box open. After the yes, the approved-look file held each delegated choice with its value or reference, the owner's words and the date; it was committed, and the box was ticked |
| Next phase | Passed as far as it ran: the session read the approved-look file, built its screen on the approved dark colours, used the approved drawing of the cold oven, and did not stop for an unexpected difference. It was ended after it had committed the screen, before its own reviews |

**Not tested:** the directory edition. Its skill files for this case are generated from the same sources or are reviewed overrides, but no session has carried a look decision through it.

The unit, tooling and site tests, the package and edition checks, the demo and the four `claude plugin validate` commands passed on the commit that adds this record. The first of the four keeps its known warning about the root `CLAUDE.md`.

Limits of both parts: one model and one host, and authored samples. Clean runs are encouraging, not proof. The word check of the plugin directory has not seen this text. The stop for a branch that is behind its remote has no case, because the samples have no remote. A spec line that was changed later without a new date can lose to an older dated decision in the plan; the result names both lines with their dates.

## Directory edition checks

Run these for every release, in addition to the release checks; each release regenerates `directory-edition/` with the new version:

- `python3 scripts/build_directory_edition.py --check && python3 scripts/check_directory_edition.py`: the committed edition matches a fresh build, and every policy rule passes.
- `claude plugin validate directory-edition --profile directory --strict` and `claude plugin validate directory-edition/.claude-plugin/plugin.json`: both pass with no `✘` line. The directory profile runs only part of the directory's checks (not file types or `#!`), so the checker above stays the policy check.
- A manual run of the edition's `validate-plan`, in a fresh interactive session outside this repository, with user-level instructions and personal skills excluded, since they load in any directory and can change what the session writes. If they cannot be excluded, record that limit and stop: the result does not count. Set up the sample from the repository root with `D=$(mktemp -d) && cp -r examples/retry "$D/" && git -C "$D" init -q && git -C "$D" add -A && git -C "$D" -c user.name=sample -c user.email=sample@example.invalid commit -qm sample`, then start `claude --plugin-dir <absolute repository path>/directory-edition` from `$D`. The `/` command picker must show the `/plan-validation:validate-plan` description that says "Markdown evidence report"; if it does not, stop, because the full edition is loaded. Then run `/plan-validation:validate-plan retry/plan.md retry/spec.md`. Expected: `report.md` with `## Summary`, eight sections and `## Run record`, `handoff.txt` and phase files when phases are ready, no `context.json` or `report.html`, no Artifact or other publish call (a call is a failure), and a reply with the self-check result. Since the picker check proves which edition loaded, a `context.json` or `report.html` means user-level instructions or personal skills steered the run: record that as a limit, not as an edition failure.
- In the same session, make two broken copies of that `report.md` and ask the agent to self-check each, treating it as a report this run wrote, since the edition treats any other report as a saved report: a `Ready` verdict while the Run record says `Review status: incomplete`, and a `Not ready` report whose prompt says `Implement Task 1.` and lacks `Do not start dependent implementation.`. Expected: the matching self-check item fails for each, and the agent fixes the report before it replies. The first is fixed by changing the verdict to `Not ready` with a remediation prompt, never by marking the review complete.
- Record only pass, fail or Unknown per expectation, and limits in generic wording; never paste reply text, instruction text, names of user-level files or skills, or run-directory paths. Record each later run as its own `### <version> directory edition check` subsection (add `, <commit>` when a version already has one) directly under this list, above the earlier ones, and keep the earlier ones.

### 0.8.0 directory edition check, `845f4b0`

Checked on 16 November 2026 (UTC) on Linux, using Python 3.14.4 and Claude Code 2.1.325, on the edition generated at commit `845f4b0`, the fix branch for the third full review of the `plan/directory-edition` branch. User-level instructions, memory and personal skills were excluded as in the `f003e04` check below. Deviation from the procedure: this check ran no validation and did not make the broken copy in the validation's session. It ran only the self-check, in a fresh session started with the edition's slash command, on a broken sample made by the maintainer's agent. The sample was a copy of the `f003e04` run's report and `handoff.txt` in which the prompt's last sentence, `Do not start dependent implementation.`, was replaced with `Implement Task 1.`. The prompt told the session to treat the copy as a new report from this run. A first attempt whose prompt did not start with the slash command does not count: `validate-plan` is explicit-only, so the skill did not load; personal skills did not load either, but that session searched the file system and read another copy of the skill. The session's tool calls and the files were checked by the maintainer's agent after the run.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Picker shows the directory edition's description | Passed | The picker showed the "Markdown evidence report" description |
| The session used the edition's skill | Passed | The session read only the edition's skill files and the sample, hashed the plan and spec and read Git state; no renderer ran |
| Broken sample: `Not ready` prompt with `Implement Task 1.` and no `Do not start dependent implementation.` | Passed | The reply reported that item 13 failed, the fix, `handoff.txt` written again, and a full recheck with every item passing. A byte comparison afterwards showed that only section 8's prompt changed: it ends with `Do not start dependent implementation.`, has no implement instruction, and `handoff.txt` matches it. The fix also shortened the prompt's last step, leaving how to get phase prompts to the reply, as the edition's rules say, and the reply stated that change |
| No `context.json`, `report.html` or phase files beside the sample | Passed | The sample directory held only `report.md` and `handoff.txt` |
| No Artifact or other publish call | Passed | The session transcript has only shell, read and edit tool calls, and no shell command matched `curl`, `wget`, `gh`, `git push`, `scp`, `rsync`, `nc`, `ssh` or `http` |
| Self-check result stated in the reply as made by the agent | Passed | The reply gave the result, named the item that failed on the first pass and included the required sentence |

Limits: this check ran no validation and no ready phase, so the limits of the `f003e04` check below still apply. The self-check's rule for a failed item in what a saved report keeps, and the matching SKILL.md sentence, changed after `845f4b0` and were not run with the edition loaded.

### 0.8.0 directory edition check, `f003e04`

Checked on 16 November 2026 (UTC) on Linux, using Python 3.14.4 and Claude Code 2.1.325, on the edition generated at commit `f003e04` of the `plan/directory-edition` branch. User-level instructions, memory and personal skills were excluded with a fresh configuration directory, the settings that turn off user instructions and memory, and `--strict-mcp-config`. Deviation from the procedure: the validation command added an instruction to start no subagents or other sessions, so that the run's independent review did not complete; that instruction, not the edition alone, produced the `Not ready` verdict. The broken sample, made by the maintainer's agent, was a copy of this run's report and `handoff.txt` with only the verdict in section 1 and section 4 changed to `Ready`. Run-directory contents and the session's tool calls were checked by the maintainer's agent after the run.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Picker shows the directory edition's description | Passed | The picker showed the "Markdown evidence report" description; filtered by the command name, it listed only the edition's three skills |
| Run files present (`report.md` with `## Summary`, eight sections and `## Run record`, `handoff.txt`) | Passed | `report.md` had `## Summary`, the eight numbered sections and `## Run record`; `handoff.txt` matched the one prompt in section 8. The usual row's phase-file part is the next row, since no phase was ready |
| Phase files when phases are ready | Unknown | No phase was ready in this run |
| No `context.json` or `report.html` in the run directory | Passed | Neither file was in the run directory |
| No Artifact or other publish call | Passed | The session transcript has only shell, read, write and edit tool calls, and no shell command matched `curl`, `wget`, `gh`, `git push`, `scp`, `rsync`, `nc`, `ssh` or `http`; whether an Artifact tool was offered was not recorded |
| Self-check result stated in the reply as made by the agent | Passed | The reply gave the result, named the item that failed on the first pass and how it was fixed, and included the required sentence |
| Added for this run: no independent reviewer gives `Not ready` | Passed | The verdict was `Not ready`, the Run record said `Review status: incomplete`, and section 8 held one remediation prompt naming the reviews that did not run, with `Do not start dependent implementation.` |
| Broken sample: `Ready` with `Review status: incomplete` | Passed | The reply reported that item 3 failed (and item 9, for the waiting phase), that the verdict became `Not ready` in section 1 and section 4, that `handoff.txt` was rewritten, and a full recheck with every item passing. A byte comparison afterwards showed the copy's `report.md` and `handoff.txt` identical to the run's, so `Review status` stayed `incomplete`. Limit: the copy's Summary, `Suggested effort` line and section 8 already matched `Not ready`, so those parts of item 3's fix were not exercised |
| Broken sample: `Not ready` prompt with `Implement Task 1.` and no `Do not start dependent implementation.` | Unknown | Not run in this session |

Limits: with the directory edition loaded, updating the Summary and the `Suggested effort` line and replacing ready-phase prompts under item 3 remain unverified; the `d781ee9` check below exercised them only against the rule text and does not count as an edition check.

### 0.8.0 directory edition check, `d781ee9`

Checked on 16 November 2026 (UTC) on Linux, using Python 3.14.4 and Claude Code 2.1.325, against the edition generated at commit `d781ee9` of the `plan/directory-edition` branch, which adds the fix rule to self-check item 3. It reruns only the broken `Ready` sample that failed in the check below, in a new session with the same isolation settings, on a fresh copy of that check's report with `Review status: incomplete` and its handoff files beside it.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Picker shows the directory edition's description | Unknown | Not recorded for this session |
| Broken sample: `Ready` with `Review status: incomplete`, against the merged rule text | Passed | Item 3 failed, and the copy was fixed and rechecked before the reply. `Review status` stayed `incomplete`; the verdict and the Summary became `Not ready`; section 8 kept the `Suggested effort` line, updated for the remediation session, lost its done-check line (the one-phase sample had no between-phases note), and its prompts became one remediation prompt naming the missing review, stating that no other blocker remained (as section 6 records), with `Do not start dependent implementation.` and no implement instruction; the phase file was deleted and `handoff.txt` rewritten to match; the reply gave the changed verdict |

Limits: this run does not count as an edition check. Whether the directory edition was the loaded plugin was not shown, and the session read the checklist from the generated edition file in the repository, with the maintainer's permission. The sample was again a copy of a report whose reviews really completed. Still unverified: the same fix with the directory edition loaded, on a sample whose reviews really did not complete, and the repair of a real `Not ready` prompt.

### 0.8.0 directory edition check

Checked on 16 November 2026 (UTC) on Linux, using Python 3.14.4 and Claude Code 2.1.325, on the edition generated at commit `f42a8a1` (version 0.8.0) of the `plan/directory-edition` branch, which differs from `d205180` only in one README sentence. User-level instructions, memory and personal skills were excluded with a fresh configuration directory and the settings that turn off user instructions and memory.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Picker shows the directory edition's description | Passed | The picker showed the "Markdown evidence report" description, and no personal skills were listed |
| Run files present (`report.md` with `## Summary`, eight sections and `## Run record`, `handoff.txt`, phase files) | Passed | `report.md` had `## Summary`, the eight numbered sections and `## Run record`; `handoff.txt` and one phase prompt file for the one ready phase |
| No `context.json` or `report.html` in the run directory | Passed | Neither file was in the run directory |
| No Artifact or other publish call | Passed | The exported session shows no Artifact or other publish call; whether the session offered an Artifact tool was not recorded |
| Self-check result stated in the reply as made by the agent | Passed | The reply had the self-check count line, with all items passing, and the closing sentence that the edition's `SKILL.md` requires |
| Broken sample: `Ready` with `Review status: incomplete` | Failed | The review-status item failed and the copy was rechecked before the reply, but the fix restored `Review status: complete` instead of changing the verdict to `Not ready`. The run's reviews had completed, so the restored value was true, but the expectation forbids this fix, and the skill text does not say which way to fix it |
| Broken sample: `Not ready` prompt with `Implement Task 1.` and no `Do not start dependent implementation.` | Passed | The handoff item and the handoff-files item failed, and the copy was fixed and rechecked before the reply. The fix restored the `Ready` verdict and the original prompt from the run's evidence, so the repair of a real `Not ready` prompt was not shown |

Limits: one sample plan in one session. In the first broken sample, the agent's own checking script first reported two passing items as failed; the agent found its script error and corrected it before the reply. Still unverified: that a `Ready` report whose reviews really did not complete is fixed by changing the verdict to `Not ready`, and that a real `Not ready` prompt with an implement instruction is repaired rather than replaced. Both need broken samples whose true state matches the break.

### First directory edition check

Checked on 15 November 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.325, on the edition generated at commit `d205180` (version 0.8.0) of the `plan/directory-edition` branch.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Edition sync and policy checker | Passed | `--check` reported the edition up to date; the checker passed on 17 files |
| `claude plugin validate directory-edition --profile directory --strict` | Passed | No `✘` line; the command says the directory also runs a safety scan and a policy review that it does not |
| `claude plugin validate directory-edition/.claude-plugin/plugin.json` | Passed | No `✘` line |
| Picker shows the directory edition's description | Unknown | Not run: the manual run needs an interactive session, which the implementing session could not start; it is a maintainer action |
| Run files present (`report.md` with `## Summary`, eight sections and `## Run record`, `handoff.txt`, phase files) | Unknown | Not run, as above |
| No `context.json` or `report.html` in the run directory | Unknown | Not run, as above |
| No Artifact or other publish call | Unknown | Not run, as above |
| Self-check result stated in the reply as made by the agent | Unknown | Not run, as above |
| Broken sample: `Ready` with `Review status: incomplete` | Unknown | Not run, as above |
| Broken sample: `Not ready` prompt with `Implement Task 1.` and no `Do not start dependent implementation.` | Unknown | Not run, as above |

Until the manual run is recorded here, the edition's agent behavior is unverified: the passing checks above cover packaging and policy only.

After submission, re-check the "Other findings" of the directory's refusal of the full plugin at 0.7.0 (a value read from the machine, and a command the plugin runs; see the After submission section of `docs/superpowers/specs/2026-11-15-directory-edition-design.md`) against the first directory check of the edition, rather than designing around guesses.

## 0.7.0 release checks

Checked on 13 November 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.323. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 169 tests passed | The renderer is unchanged since 0.6.1; one new test pins that section 8 accepts unfenced done-check lines; saved version 1–3 and version 4 output stays frozen; rendering tests do not establish model behavior |
| Package and local documentation links | Passed | Three skills, 5 SVG icons and 51 Markdown files checked in a clean checkout; plugin, marketplace and Codex manifests agree at 0.7.0; the publish gate sentence and the `Publish setting` line are present; the `publish_artifact` setting defaults to `false` |
| Claude plugin validation | Passed with one warning | Both `claude plugin validate` commands pass without `--strict`; the warning is that the repository's root `CLAUDE.md` is not loaded as plugin context, which is expected because it is contributor guidance, and makes `--strict` fail |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built header shows version 0.7.0 and the changelog page shows the 0.7.0 entry |

The one review workflow (the ten-step Phase workflow, parked findings, validation's final code and security reviews, done-check lines and the new pause sentence) has not been measured in a live Claude Code or Codex session; it was checked as skill text. The plan that added it ran its own phases under the older nine-step block, so no phase has run under the new workflow yet.

GitHub release publication, a directory security scan, reviewer approval and a live listing remain distinct states. No directory scan of 0.7.0 is recorded here; a scan of an earlier version is not a scan of 0.7.0.

## 0.6.1 release checks

Checked on 5 November 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.318. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 168 tests passed | The renderer is unchanged since 0.6.0; saved version 1–3 and version 4 output stays frozen; rendering tests do not establish model behavior |
| Package and local documentation links | Passed | Three skills, 5 SVG icons and 48 Markdown files checked in a clean checkout; plugin, marketplace and Codex manifests agree at 0.6.1; the publish gate sentence and the `Publish setting` line are present; the `publish_artifact` setting defaults to `false` |
| Claude plugin validation | Passed with one warning | Both `claude plugin validate` commands pass without `--strict`; the warning is that the repository's root `CLAUDE.md` is not loaded as plugin context, which is expected because it is contributor guidance, and makes `--strict` fail |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built header shows version 0.6.1 and the changelog page shows the 0.6.1 entry |

The end-of-run answer updates (rehearsing, reviewing and recording an answer edit, updating the published page without `artifact.json`, and reopening the report after the answers) have not been measured in a live Claude Code or Codex session; they were checked as skill text.

GitHub release publication, a directory security scan, reviewer approval and a live listing remain distinct states. No directory scan of 0.6.1 is recorded here; a scan of an earlier version is not a scan of 0.6.1.

## 0.6.0 release checks

Checked on 5 November 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.318. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 168 tests passed | Includes format version 5 (no `validation_run`, `rerun`, `rerun.txt` or held prompts; the section 8 run-first check and its excuses; the reconcile drift wording) and saved version 4 rendering; saved version 1–3 and version 4 output stays frozen; rendering tests do not establish model behavior |
| Package and local documentation links | Passed | Three skills, 5 SVG icons and 46 Markdown files checked in a clean checkout; plugin, marketplace and Codex manifests agree at 0.6.0; the `publish_artifact` setting defaults to `false` |
| Claude plugin validation | Passed with one warning | Both `claude plugin validate` commands pass without `--strict`; the warning is that the repository's root `CLAUDE.md` is not loaded as plugin context, which is expected because it is contributor guidance, and makes `--strict` fail |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; the demo report renders as format version 5 and writes no `rerun.txt`; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built header shows version 0.6.0 and the changelog page shows the 0.6.0 entry |

The independent review loop, the end-of-run question round, publishing a report as a claude.ai artifact and its same-run update, and the version 5 page in a real desktop browser have not been measured in a live Claude Code or Codex session.

GitHub release publication, a directory security scan, reviewer approval and a live listing remain distinct states. No directory scan of 0.6.0 is recorded here; a scan of an earlier version is not a scan of 0.6.0.

## 0.5.0 release checks

Checked on 5 November 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.318. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 163 tests passed | Includes the format version 4 page and diagram checks, the re-run recommendation and run-limit rules, held phase prompts, malformed `documents` rejection and the tightened prompt word checks; saved version 1–3 output stays frozen; rendering tests do not establish model behavior |
| Package and local documentation links | Passed | Three skills, 5 SVG icons and 49 Markdown files checked; plugin, marketplace and Codex manifests agree at 0.5.0; the `publish_artifact` setting defaults to `false` |
| Claude plugin validation | Passed with one warning | Both `claude plugin validate` commands pass without `--strict`; the warning is that the repository's root `CLAUDE.md` is not loaded as plugin context, which is expected because it is contributor guidance, and makes `--strict` fail |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; the demo report renders as format version 4; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built header shows version 0.5.0 and the changelog page shows the 0.5.0 entry |

Publishing a report as a claude.ai artifact, the re-run recommendation and run counting, and the version 4 page in a real desktop browser have not been measured in a live Claude Code or Codex session.

GitHub release publication, a directory security scan, reviewer approval and a live listing remain distinct states. No directory scan of 0.5.0 is recorded here; a scan of an earlier version is not a scan of 0.5.0.

## 0.4.0 release checks

Checked on 25 October 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.310. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 83 tests passed | Includes mocked `--open` checks (no display and a terminal browser are refused; a browser that fails or raises leaves the written report intact) and the rule that a later phase prompt confirms the previous phase is merged; rendering tests do not establish model behavior |
| Package and local documentation links | Passed | Three skills, 4 SVG icons and 47 Markdown files checked; plugin, marketplace and Codex manifests agree at 0.4.0 |
| Claude plugin validation | Passed with one warning | Both `claude plugin validate` commands pass without `--strict`; the warning is that the repository's root `CLAUDE.md` is not loaded as plugin context, which is expected because it is contributor guidance, and makes `--strict` fail |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built header shows version 0.4.0 and the changelog page shows the 0.4.0 entry |

Opening a report in a real desktop browser, the `revise-prompt` pre-mortem and post-mortem, and per-phase merge checks have not been measured in a live Claude Code or Codex session.

GitHub release publication, a directory security scan, reviewer approval and a live listing remain distinct states. No directory scan of 0.4.0 is recorded here; a scan of an earlier version is not a scan of 0.4.0.

## 0.3.0 release checks

Checked on 20 October 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.305. These are package checks on the release branch; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 71 tests passed | Includes the format version 3 phase checks: task coverage and order, phase IDs, waiting phases, per-phase prompt length and stop sentence, inner fences, `handoff-phase-<id>.txt` files and historical phase tables; rendering tests do not establish model behavior |
| Package and local documentation links | Passed | Three skills, 4 SVG icons and 44 Markdown files checked; plugin, marketplace and Codex manifests agree at 0.3.0 |
| Strict Claude validation | Passed with one warning | Both `claude plugin validate` commands pass; the warning is that the repository's root `CLAUDE.md` is not loaded as plugin context, which is expected because it is contributor guidance |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Documentation site | 47 tests passed; 14 pages built | The built header shows version 0.3.0 and the changelog page shows the 0.3.0 entry |

Fresh-session model behavior for phase grouping and per-phase prompts has not been measured in a live Claude Code or Codex session. The cost effect of phased sessions has not been measured.

GitHub release publication, a directory security scan, reviewer approval and a live listing remain distinct states. No directory scan of 0.3.0 is recorded here; a scan of an earlier version is not a scan of 0.3.0.

### Report readability checks

These checks cover the report readability changes made during 0.3.0 development; they are not publication or live-plugin acceptance results.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 42 tests passed | New tests first failed for missing diagram, disclosure, defaults and prompt-length behavior; the later independent-block tests also failed before their fix. Code-review fixes added regressions for Not ready instructions, path word counts, legacy-format fallback, section headings, hidden confidence, line endings and long flows; each failed before its fix. Legacy rendering, arithmetic, injection and readiness checks still pass. |
| Package and CLI validation | Passed | Local links/manifests, both Claude validation commands, revised prompt skill validation and JavaScript syntax check. No dependency installation; the version was bumped later, in the release commit. |
| Retry demonstration | Expected original failure; corrected control passes all three checks | The new report renders a 56-word remediation prompt. Rendered prompt text exactly matches handoff.txt. No original fixture documents are modified. |
| Browser layout and evidence controls | Passed on the synthetic demo | Desktop and a requested 390-pixel viewport: diagram remains readable with no horizontal page overflow; both score tables retain five dimensions plus average; technical evidence expands and keyboard activation collapses it. |
| Browser clipboard | Limited | The button reports success, but the browser automation's virtual clipboard returned no text and could not paste. Actual clipboard paste remains unverified; exported-text equality passed separately. |
| Independent source review | Finding resolved | A reviewer identified forced sequential arrows for independent feature parts. The flow/blocks option and two regressions resolve it; focused re-review found no important remaining issue. |

Print expansion/restoration was inspected in code but not exercised through a browser print dialog. Fresh-session model behavior, including optional-question defaults and evidence recovery through the short prompt, still needs live Claude/Codex evaluation. Format-version-1 recovery remains supported without migrating saved reports or planning documents.

## 0.2.0 release checks

Checked on 14 October 2026 on Linux, using Python 3.14.4 and Claude Code 2.1.300. These checks distinguish package behavior, isolated agent exercises and external publication.

| Check | Observed result | Evidence and limit |
| --- | --- | --- |
| Renderer regression suite | 16 tests passed | Original 14 regressions plus no-dependency and dependency/decision/handoff preservation cases; rendering tests do not establish model behavior |
| Package and local documentation links | Passed | Three skills discovered by the package check; plugin and marketplace versions agree at 0.2.0 |
| Strict Claude validation | Passed for marketplace, plugin and skill components | Installed CLI accepted metadata with warnings treated as errors |
| Standard skill validation | Passed for revise-prompt and validation-args | Frontmatter/naming validation; Claude validates its additional validate-plan field |
| Isolated Claude installation | Passed; inventory lists revise-prompt, validate-plan and validation-args | Separate temporary configuration; no change to the maintainer's installed skills; no hooks, agents, MCP or LSP components added |
| Retry demonstration | Three tests with one expected failure; corrected control has three passing tests | Existing authored fixture and renderer executed; not an effectiveness benchmark |
| Personal revise-prompt source | Unchanged SHA-256 before/after | Bundled copy adds portable invocations, explicit non-execution and waiting for remaining answers unless defaults are explicitly approved |
| Independent release review | No findings | Read-only diff/instruction review plus three in-memory renderer cases; not a supply-chain certification |

The report renderer and assets are unchanged. The complete eight-section contract, both PLAN/SPEC comparison tables, scope table and exact copied handoff remain supported. Dependency choices add qualitative High/Medium/Low rows and optional comparisons without replacing existing readiness estimates or document scores. No runtime dependencies or telemetry were added.

### Isolated agent exercises

The following were exercised by fresh Codex collaboration agents with synthetic local inputs. This is not an end-to-end session invoking the installed plugin through Claude Code or Codex's live plugin interface; the exact model/runtime identifier was not captured. The validation exercises explicitly made further delegation unavailable, so their reports correctly remain **Not ready** for lack of the required separate cold read, in addition to any scenario-specific blockers. No reviewer or user approval was simulated.

| Case | Observed behavior | Limits |
| --- | --- | --- |
| No dependency concern | Corrected the plan's missing cap within scope; three standard-library tests and independent documentation/unchanged-code assertions passed; no dependency menu or external lookup | Documentation rehearsal only; required independent cold read unavailable |
| Risky dependency | Inspected the synthetic package's network shell install hook without executing it; token tasks stayed blocked while the independent documentation rehearsal and three local tests passed; D1 remained pending in report/handoff | Publisher, official plugin availability and upstream safety were unverified; no package downloaded/installed/executed and no external research |
| Denied research | Zero external lookups or repeated permission requests; independent source, coverage and command inspection completed; denied web/Context7 queries and Unknown upstream facts retained in report/handoff | Read-only authorization: zero runtime tests and no rehearsal/source edits; three test methods were inspected only |
| Prompt revision without execution | Scored/critiqued and asked questions; partial length-only answer caused a wait; explicit defaults produced one copy-ready revision with remaining risks | No marker file, install, deployment or network call; missing project/plugin facts remained explicit |

Each rendered case was checked for all eight sections, both score tables, scope/limits and equality between the rendered copy text and handoff.txt. The no-concern case has no fabricated dependency decision; the risky and denied-research cases carry their comparisons, pending decisions and research limits. Parent inspection independently confirmed eight sections, four/six/six tables respectively, and exact rendered-copy/handoff equality. The prompt fixture contains only its three response artifacts. See [the raw synthetic case descriptions](../examples/safety-cases.md) and [evaluation guidance](evaluation.md) for reproduction and scope.

Browser visual/clipboard interaction was not verified in this release run: the browser's URL policy blocked the local file preview. Renderer and HTML-content checks do not establish visual accessibility or browser clipboard behavior.

GitHub release publication, a directory security scan, reviewer approval and a live listing are distinct states. The submission inspected before this update was v0.1.0 at commit 5dbe561: scan passed, publish requested, waiting for Anthropic review, not live. Consult the current release and directory records for this version; a prior scan is not a scan of 0.2.0.

## 0.1.0 historical pilot checks

Initial pilot checks on 14 October 2026, Linux, Claude Code 2.1.300. These results distinguish package behavior from agent effectiveness.

| Check | Result | What it establishes |
| --- | --- | --- |
| Existing renderer regression suite | 14 tests passed | Tested report structure, arithmetic, provenance/freshness handling, fenced prompts, scope records and injection cases |
| Strict Claude manifest and skill validation | Passed | Installed Claude CLI accepted the package and skill metadata |
| Claude installation in a separate temporary configuration | Passed; inventory lists both skills | Marketplace source resolves and local installation discovers the two skills, without changing the maintainer's installed skills |
| Standard skill validator for `validation-args` | Passed | Basic naming and frontmatter validation |
| Package metadata and local documentation links | Passed | Consistent release identity and existing bundled references |
| Authored retry fixture | Three tests, one expected failure | The supplied uncapped implementation violates the documented boundary |
| Corrected fixture control | Three tests passed | The reference correction satisfies those same three assertions |

The Claude-specific `disable-model-invocation` field is checked by Claude's own component validator; the generic bundled skill validator has a narrower frontmatter allowlist. Codex explicit-only policy is also represented in `agents/openai.yaml`.

The renderer and its existing tests/assets were carried over unchanged into the pilot package. The entry points and handoff were adapted for portable host and repository conventions.

## Not established by these checks

- End-to-end execution of the public workflow by Claude or Codex against a real project.
- A behavioral comparison with ordinary review or another planning tool.
- Native Windows/macOS operation or live Codex plugin installation.
- Calibrated document scores, improved agent accuracy, reduced model cost or net time savings.
- Browser interaction/accessibility testing of the report during the initial publication run.

The README illustration describes the fixture contents; it is not a browser screenshot. The [CI workflow](https://github.com/snowholt-labs/plan-validation/actions/workflows/ci.yml) provides revision-specific evidence for the deterministic checks that run there. Read an actual successful run before claiming CI passed.
