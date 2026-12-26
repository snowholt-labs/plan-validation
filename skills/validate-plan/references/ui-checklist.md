# User interface checklist

What a plan must settle before screens are built, how the user sees the first one before the others, and what finished screens are checked for. "Step" and "section" numbers name the workflow steps in the `SKILL.md` of `validate-plan` and the sections of its report. `check-implementation` uses only "When it applies", the forms under "Look decision", "Checklist", "Using the checklist" and "In the implementation check".

## When it applies

The scope has a UI when it adds or changes something a person sees on a screen: a page, a view, a component, an email or a visible text. Command output, logs and API responses are not UI. Without a UI, nothing in this file applies: add no finding, question, task step or remark about it.

A scope with a UI has one of two sizes:

| Size | When | What applies |
|---|---|---|
| New look work | It adds a screen or a section of the product, or changes how an existing one looks | Everything in this file |
| Small UI change | It works inside an existing screen and keeps its look | Only the checklist rows that the change touches, never row 8, and no `Look:` line or first-screen step. The existing screen is the look, so ask nothing about it. A changed label usually touches no row |

When a scope has both, use the first size for the new or restyled screens and the second for the rest. A link or button added to an existing screen in its present style is a small UI change. Name the size used, and why, in section 5.

## Look decision

New look work needs a look decision in the spec. The user makes it; you only write down what the user decided. It has one of exactly three forms:

| Form | What the spec holds |
|---|---|
| New look | The parts listed below, and a mockup that the user approved for its look |
| Existing look | The screen that the user named, how to open it, and the date the user approved it as the look to follow. That screen supplies the parts, so do not ask for them |
| Plain on purpose | That the screens are plain by choice, why, and the date the user said so. No parts are needed |

A spec that holds one of these forms passes. Do not ask the user to confirm it again.

A settled look stays as the user settled it. Add to its section only what the user decided or the approved mockup shows. In a new look, ask about a part from the list below that is neither there nor recorded as delegated; never fill it in. Dark mode when the product has it, a main screen, or the script of a supported language is such a part when the look leaves it out, not a detail. When a part is there but leaves out a detail, such as the focus colour on one coloured surface, choose no value: write in the task what has to hold, such as the contrast, and name it in section 5.

The parts of a new look:

- the user's own words about how it should look and feel, quoted, with every "no" they gave, or a note that they had nothing to add;
- the main idea in one sentence, and how it looks with nothing, with one item, with very many, and before any content brings its own pictures;
- one or two sentences of direction, tied to this product: who the screens are for, what they should feel like and what they must not feel like;
- colours by role (page, surface, text, main action, states), also for dark mode when the product has it;
- type: the families and what each is for, including the script of every supported language;
- where pictures, icons and real text come from;
- for each main screen, the one thing that should be seen first;
- the approved mockup, with the date and the words, or the chosen option, that approved it **for its look**.

None of these is a look decision, also when the spec says that it is approved:

- approval of the whole spec or plan;
- a mockup approved for its layout, or without saying for what;
- a mockup whose colours or pictures are placeholders, such as grey boxes;
- "use the existing components" or "follow the design system", with no screen that the user named and approved;
- a screen to follow, without a sign that the user approved it and when;
- visual details "left to the builder", or a wish such as "clean and modern".

## Look lines

In new look work, every task that draws something carries a line under its file list: `Look: <spec section>, <reference>`, then what has to match, such as colours, type and order.

- The section is the one that holds the look decision. The reference is the approved mockup or the approved existing screen. For plain on purpose, the line names the section only.
- The reference must open in a fresh session: a file in the repository, or a running page with its address.
- While the look decision is pending, the lines are not written yet, and their absence is no finding.
- When the approved mockup is not in the repository, the line names the section only. The missing file is no finding as long as the section holds every part of the look or records it as delegated; for a part that it lacks, ask only about that part. The user's own copy of the mockup serves only for their comparison.
- When choices were delegated, the lines of the tasks after the first screen also name the file that records what the user approved, `<spec name>-approved-look.md` beside the spec. That file does not exist before the user's yes, which is no finding.

## First screen

In new look work, with any of the three forms of look decision, the user sees one finished screen before the other screens are drawn. Validation prepares this in step 4. It never shows a screen and never ticks the box itself, and no approval of a spec, a plan or a mockup ticks it.

**Choose the screen.** The first screen carries most of the look and can be finished without building another screen first. That is usually the screen people use most, and never a sign-in or settings form when a richer one is possible. Name it in section 5, with the reason and any compromise.

**Split and reorder the tasks.** Put the tasks that the first screen needs before it, and every other task that draws a screen, or changes how one looks, after it.

- When one task draws several screens, split it into the first screen and the rest. Each part gets its own files, tests and commit, and the tests pass after each part. Shared styles that the first screen needs go with it.
- A split task keeps its number with a letter: Task 5 becomes Task 5a and Task 5b. A moved task keeps its number, so the numbers may run out of order. Change every reference to a split task to the part it means, and every phase table or task range that a split or a move makes wrong.
- A task may move into another phase of the plan. Phase headings keep their names and order; only a task range in one is corrected.
- This is the same work in another order, so it needs no approval. Record each split and move in section 5.

**Add the step.** The last task that draws the first screen gets this last step, copied unchanged:

```markdown
- [ ] **Show the first screen.** The session that runs the plan does this step, not a subagent. Open the finished screen, not a rough version, with real content and with none, at phone and desktop width, in light and dark, and right to left when supported. Show the screenshots, beside the approved look when there is one, with an example of every choice the user delegated that this screen does not show. Wait for the user's yes, and tick this box only after it. If a later fix in this phase changes something the user approved here, untick the box and show the screen again.
```

Directly under the step, without a blank line, copy these lines unchanged:

```markdown
  - Only a clear yes ticks the box, and a yes covers only what the user names or was clearly answering about. When it leaves part of the shown look out, keep the box open and ask about the rest. After an unclear answer, such as "can it be better?", ask what is not right yet: the idea, the layout, the colours or the pictures.
  - No to the screen: fix it within the approved look and show it again.
  - No to the look itself: stop the phase here. Leave the box open, keep the branch, deliver nothing and park nothing. The look decision in the spec changes first and is merged into this branch. This task and the later ones are then validated again from this branch.
  - Until the yes, draw no other screen. When a shared style changes, other screens get only what keeps them working and their tests passing. Keep screenshots of the running app outside the repository, and never commit them.
```

When the spec records delegated choices, add this line after them, with the name of the spec file in place of `<spec name>`, and name the new file in the task's file list:

```markdown
  - The box stays open until the yes covers every delegated choice. Then write each choice, the approved value or reference (a value, a file in the repository, or a running page whose address may be committed; never a screenshot or a local path outside the repository), the user's words and the date to `<spec name>-approved-look.md` beside the spec, and commit it with this phase. Before that, the file does not exist.
```

**End the phase there.** The phase that holds the first screen ends right after that task, as [phase-grouping.md](phase-grouping.md) says. Two cases differ:

- The scope has only one screen: the step stays, and no extra phase is needed.
- The first screen cannot be delivered on its own: the stop stays inside the phase, before the first task that draws another screen. Say why in section 5.

**Later screens.** In each later phase that draws screens, the last task that does so gets this last step: `- [ ] **Show the built screens.** Open every screen that this phase built, and put its screenshots beside the approved look in the end-of-phase report. This is not a stop. Never commit the screenshots.` When the stop stays inside a phase, the rest of that phase gets the step too.

**Rehearsal.** In step 5, do not draw the screens after the first one. While the look decision is pending, do not draw the first one either. Exercise only their logic, data and interfaces, and record that in section 7 as a limit of the rehearsal.

**Validating again.** A ticked "Show the first screen." box in a merged phase settles this section. A later validation of the remaining phases adds no second first-screen step; the `Look:` lines and the step for later screens still apply. A plan that already has the step with an open box keeps that one step.

**After a no to the look itself.** The phase has stopped with its box open, and its finished tasks exist only on its branch. Do this in order:

1. The user makes a new look decision, and the spec changes first. The change lands as the repository's rules define (for a plan branch, a docs PR into it) and is merged into the kept branch.
2. Validate the tasks from the first screen on again, as a phase-only validation, from the worktree of the kept branch. The rehearsal starts from that branch. The phase's base is the merge base of the branch and its target branch after the merge in item 1, not the branch tip, so that the reviews and the PR also cover the tasks finished before the stop. Untick the steps of the first-screen task that the new look asks to do again. Keep the phase IDs.
3. In the new report, the repository path in the first prompt is the worktree of the kept branch. The note before the prompts also names that branch and the phase's base commit, and says that the phase continues on the branch. A report with one phase has no such note, so write this as a line of its own.

## Checklist

| # | Item | Before the build | After the build | It fails when |
|---|---|---|---|---|
| 1 | Each part that shows data has a decided look for loading, first use, no results and error. First use says what will appear and offers one action | Finding | Fault | The plan only says "a table of the user's orders" |
| 2 | Loading, failed and unknown never look like empty or 0. Stored codes never reach the screen | Finding | Fault | The server is down and the card says "0 roles" |
| 3 | An error says what happened and what to do next, beside the problem, and keeps what the user typed. Exception: sign-in, sign-up and reset errors do not reveal whether an account exists, and passwords, codes and payment details are not kept or shown again | Finding | Fault | A raw server message, or a cleared form |
| 4 | Everything works by keyboard, with visible focus and named controls. Text has a contrast of 4.5:1, large text and control edges 3:1, in every mode. Colour is never the only signal. At 320 px nothing scrolls sideways except tables and maps, and zoom stays on. Targets are at least 24 px or have enough free space around them; links inside text are exempt. Motion follows the reduced-motion setting | Finding | Fault | Pale grey hint text, or a menu that opens only with a mouse |
| 5 | With a right-to-left language only: direction and language are set, spacing uses start and end, phone numbers, links and codes are isolated, and arrows mirror while logos and digits do not. For Persian and Arabic script: no letter spacing, no capitals or fake italics as a signal, a font that has every letter in real weights, dots that are not cut off, a half-space that survives saving, and a stated choice of digits and calendar | Finding | Fault | The full stop sits on the right of a Persian sentence |
| 6 | Every shown value names its source, what creates its first record, and what a new user sees on day one | Finding | Fault | Cards count roles, and nothing creates a role before launch |
| 7 | Each screen is opened with no data, one record, and long or awkward real data | Finding when no task does it | "Not checked" for each screen nobody opened | Only the full sample data was looked at |
| 8 | The look decision exists in one of the three valid forms | Finding that needs the user's approval | A stated value that is not followed is a fault. Whether the result is attractive is a question | "Clean, modern and user-friendly" |
| 9 | Each main screen has one thing that is clearly seen first. Type sizes step clearly, space inside a group is smaller than between groups, and long text is at least 16 px | Finding when a new look does not name what is seen first. Does not apply to the other two forms | Question | An 18 px title over 16 px text, with the same gap everywhere |
| 10 | The screen is not lifeless: one deliberate focal element, sections that differ when their jobs differ, a visible answer to hover, press and success, and a look that does not depend only on pictures from the content. Skipped when plain on purpose | Question | Question | Every section has the same weight, and saving changes nothing on the screen |
| 11 | Finish: nothing overlaps, is clipped or is unreadable with real content. Shadows share one light direction, inner corners are not rounder than outer ones, and depth still shows in dark mode | Not checked | Fault for overlap, clipping and unreadable text. Question for the rest | A title runs under the price on a phone |
| 12 | The look can be recognized: when the look decision names a distinctive quality, a detail that can be pointed at expresses it, without the product name or logo. Skipped when the look is conventional or plain on purpose | Question, asked before a mockup is approved | Question | The decision says "warm, like a neighbourhood bakery", and nothing on the screen can be named that does it |

In row 1, a screen without controls, such as a display, needs no action; saying what will appear is enough.

In row 6, something creates the first record when the code or a plan task adds it, or when the documents name a person or a system that already can, such as a till that sends every order. A text for the empty case, or a file that somebody could fill by hand, does not create it.

In row 9, what is seen first is a part of the look. When it is missing, ask for it with the other missing parts; never choose it.

## Using the checklist

- The result of a row is one of: passes, finding (before the build) or fault (after it), question, not checked, does not apply. Say once for the whole scope what does not apply, not for every screen.
- Judge only what the scope adds or changes; after the build, only what the work changed. An older problem elsewhere on the screen is at most a question.
- A finding or a fault needs a fix or an answer. A question is only asked; it never blocks, and it lowers neither a verdict nor a result line. In validation it goes on the watch list. Whether a look is attractive is never a finding or a fault.
- Write one finding or fault for the same gap on several screens. Name the screens in it. In validation, everything that the documents leave out on rows 2 to 5, missing error texts included, is one finding for the whole plan. What the spec asks for and no task covers is an ordinary finding about coverage.
- **Screenshots:** ask narrow questions about a fault that has a place, such as a cut title or two equal main buttons. Do not judge whether a screen is beautiful, warm, modern or right for the brand; only the user can say that. What only a screenshot shows becomes a fault when the code or a measurement confirms it. Until then it goes on the list of what the user should look at.
- **Questions about the look** (rows 8 to 12): at most three in one run, the most important first. After the build, the user sees them with the screenshots, not among the faults.
- **An approved look settles the questions of rows 9 to 12** about what it shows. When the user approved a purple gradient, the gradient is no question. After the build, one question of row 12 stays: whether the built screen still shows the quality that the look decision names. An approved look never excuses a fault, such as a price that is cut off on a phone, also when the approved mockup has the same fault.

## In validation

In step 3, decide the size, then check the look decision and the rows. In step 4, repair what the table allows, and leave the rest as pending approvals:

| What is missing | What to do |
|---|---|
| Any word on rows 2 to 5, on row 5 only with a right-to-left language | For the screens that the scope adds or changes, add one line for the whole plan to its Global Constraints, or to the UI tasks when it has none. Add a check for each point of that line, contrast included, to the step of those tasks that opens the screen. Name only what the documents do not cover in their own words, such as keyboard use, contrast, small screens or showing a failure as a failure. When the line says anything about errors, it holds the exception of row 3 in full: sign-in, sign-up and reset errors do not reveal whether an account exists, and passwords, codes and payment details are not kept or shown again. Record one finding for the plan in section 5, not one for each screen or row, and one entry under "Decisions made without your reply". A product choice is a pending approval, on new screens too: which digits or calendar to use when the product has no convention yet, what data is kept, or a change in how something existing behaves |
| The look or text of a state in row 1, or the text of an error in row 3 | On a screen whose look is decided, write short default wording for a state that the spec has or that the screen reaches anyway, such as a failed load, with the actions that the screen already has, and record it under "Decisions made without your reply". For an error text, write the exception of row 3 beside it in full, as in the line above; a missing error text belongs to the one finding of that line. A new action, promise, factual claim or change in what the user can do is a pending approval |
| A source or day-one view in row 6 that the code answers and the spec does not say yet | Write it down in the spec. Section 5 |
| Anything that creates the first record in row 6 | A pending approval, because a way to create it is new scope. Its menu has only these three options: add the way to create it, launch with prepared data, or leave the part out until data exists |
| A task that opens the screens as row 7 says | Add the step to the tasks that draw them. Section 5 |
| Parts of the look that a mockup already approved for its look shows, but the spec does not list | Copy them into the spec. Section 5. Ask about a part that the mockup does not show only when the spec neither holds it nor records it as delegated, as the look menu says for option 1 |
| `Look:` lines, the first-screen step with its lines, the step for later screens, the split and the order of the tasks | Add them as "Look lines" and "First screen" say. Section 5, no approval. While the look decision is pending, do the split, the order and the steps, and write the `Look:` lines and the line for delegated choices when the answer settles the look |
| A look decision (row 8) | A pending approval with the menu below. Never choose colours, type or a look yourself |

A pending approval on row 6 or 8 goes in section 6 with its own decision ID. Every task that draws an affected screen depends on it, so its phase waits as a whole, and so does every later phase, also one without a UI. Tasks in earlier phases do not wait for it. Say this cost in the menu, and name the phases that wait. A read-only request gets the same findings and approvals, and no change to the documents. Section 5 then names the first screen and, unless the plan already has the first-screen step, says that the plan has no stop after it.

### The look menu

These options replace the options of the menu in step 7: "keep the original approach" is not offered, because no look is decided there. The reasons, tradeoffs, effort and confidence that step 7 asks for stay. Offer the options that fit, at most three, and mark your recommendation:

1. **Approve the mockup in the spec for its look.** Only when that mockup shows real colours, type and content; then recommend it. Otherwise do not offer it, and say why.
2. **Make a mockup first, and approve it for its look.** When option 1 is not offered. Recommend it for screens that customers use. Suggest comparing two or three directions that differ in their idea; several layouts with the same colours and type are one direction.
3. **Follow an existing screen.** Recommend it for internal and admin screens. You may suggest a screen by name; the user decides.
4. **Plain on purpose.** Give the reason that would be recorded.

With option 1, three more things go in the same question:

- List every part of the look that the mockup does not show and the spec does not hold, such as dark mode, another main screen, the idea or the direction. Offer one answer for all of them: "propose them and show me at the first screen". Say that a part without an answer keeps the phase waiting. A missing state is not such a part; the row 1 line of the table covers it.
- When the spec quotes no words of the user about the look, ask for them, or whether there is nothing to add.
- The question of row 12. Look in the mockup for a visible choice that comes from the audience, the purpose or the character of this product. When you find none, or when something prominent looks dated, name what you see and ask whether it is intended, such as "Another product could use this page by changing the photograph and the heading. Is that on purpose?" This question changes no recommendation and holds nothing back: an approval counts without an answer to it. Skip it when the look is conventional or plain on purpose.

### The answer to the look menu

- Only a reply that picks one of the options, or describes one of the three forms, decides the look. "Fine", "go ahead", "go with your recommendations" or an approval of the plan does not: the decision stays pending, and the final reply says what is still needed.
- Quote only what the user wrote. For a picked option, record which option was chosen and the date; never give the text of an option as the user's words.
- **Option 1:** copy the colours, type and focal points that the mockup shows into the look decision. Take the idea and the direction only from the words of the user or the spec, never from the mockup. The user's words about the look are a part like any other: they stay pending when the reply does not answer that request, and a reply that there is nothing to add answers it.
- **Parts that the mockup does not show:** record a part as delegated only when the reply says so, with that answer or in the user's own words. Write in the spec which parts are delegated, the date, and that the session that builds them proposes values and shows them to the user at the first-screen step. Write no values for them. Delegated parts do not hold back the phase.
- A part that the reply does not answer stays pending under the same decision ID, and its phases wait. Never record it as delegated, and never fill it in from the mockup's other colours, from another screen or from the existing styles.
- **Option 2:** the decision stays pending until a mockup is approved for its look.
- **Option 3:** when the reply names no screen and the menu did not suggest exactly one, the decision stays pending until the user names it.
- **Options 3 and 4:** write the form into the spec with everything that form asks for, and the date of the reply.
- After an answer that settles the look, check rows 1 to 7 again for the screens it covers, and add what "Look lines" and "First screen" still ask for. The settled decision does not tick the first-screen box.

## In the implementation check

The work is finished, so the column "After the build" counts. Check each screen that the plan, the spec or the diff names, and only for what the work changed there. A screen that is named only as the look to follow, and that the work did not change, is for comparison and is not counted. Without a base, judge only what the plan and the spec name; anything else is at most a question. Name the size of the scope in the result.

- Say for each result how it was checked: in the code, on a screenshot, or by using the screen.
- A fault breaks a row of the checklist or a promise of the spec or the plan. Anything else is at most a question. One cause that breaks several rows is one fault; name the rows in it.
- **Rows 1 and 2:** follow each state through the code as well: what the screen shows while it waits, and when the answer is an error. A fault that the code confirms needs no screenshot, and it counts even when the spec never mentioned the state. A state that the spec never mentioned is no fault when the screen handles it well.
- **Row 3:** follow each error through the code: which text reaches the screen, and what happens to the fields. A sign-in form that names neither field as the wrong one and empties the password is right.
- **Row 4:** the code can confirm a fault, such as a menu that opens only on hover, a focus outline that is removed, a control without a name, or a contrast worked out from the stated colours. It cannot show that keyboard use passes, and neither can a screenshot: that passes only when somebody used the keyboard in this check, and is not checked otherwise.
- **Row 5:** read the direction, the language and the isolation of numbers, links and codes in the code of each screen in a right-to-left language.
- **Row 6:** a plan task no longer counts. The finished code creates the first record, or a person or a system that the documents name already does.
- **Row 7:** name each screen that nobody opened in this check. For a screen that was opened, name the data states that nobody saw. Neither is a fault.
- **Row 8:** compare with the values and the order that the look decision, the approved mockup or screen and the approved-look file state. When the spec holds none of the three forms under "Look decision", this row does not apply: say so once, and ask for no decision about finished screens.
- **Rows 9 to 12:** in new look work whose spec holds none of the three forms, these questions are open. A screen that works but looks plain gets one question that names what is on it, and never a fault.
- **Row 11:** a browser without a window may lay a page out no narrower than about 500 px and cut the picture off at the right. Text that is cut off only at the edge of such a picture is no fault; the style rules decide.
