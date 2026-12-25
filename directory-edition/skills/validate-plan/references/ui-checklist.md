# User interface checklist

What a plan must settle before screens are built. "Step" and "section" numbers name the workflow steps in `SKILL.md` and the sections of the report.

## When it applies

The scope has a UI when it adds or changes something a person sees on a screen: a page, a view, a component, an email or a visible text. Command output, logs and API responses are not UI. Without a UI, nothing in this file applies: add no finding, question, task step or remark about it.

A scope with a UI has one of two sizes:

| Size | When | What applies |
|---|---|---|
| New look work | It adds a screen or a section of the product, or changes how an existing one looks | Everything in this file |
| Small UI change | It works inside an existing screen and keeps its look | Only the checklist rows that the change touches, never row 8. The existing screen is the look, so ask nothing about it. A changed label usually touches no row |

When a scope has both, use the first size for the new or restyled screens and the second for the rest. A link or button added to an existing screen in its present style is a small UI change. Name the size used, and why, in section 5.

## Look decision

New look work needs a look decision in the spec. The user makes it; you only write down what the user decided. It has one of exactly three forms:

| Form | What the spec holds |
|---|---|
| New look | The parts listed below, and a mockup that the user approved for its look |
| Existing look | The screen that the user named, how to open it, and the date the user approved it as the look to follow. That screen supplies the parts, so do not ask for them |
| Plain on purpose | That the screens are plain by choice, why, and the date the user said so. No parts are needed |

A spec that holds one of these forms passes. Do not ask the user to confirm it again.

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

## Checklist

| # | Item | Before the build | It fails when |
|---|---|---|---|
| 1 | Each part that shows data has a decided look for loading, first use, no results and error. First use says what will appear and offers one action | Finding | The plan only says "a table of the user's orders" |
| 2 | Loading, failed and unknown never look like empty or 0. Stored codes never reach the screen | Finding | The server is down and the card says "0 roles" |
| 6 | Every shown value names its source, what creates its first record, and what a new user sees on day one | Finding | Cards count roles, and nothing creates a role before launch |
| 7 | Each screen is opened with no data, one record, and long or awkward real data | Finding when no task does it | Only the full sample data was looked at |
| 8 | The look decision exists in one of the three valid forms | Finding that needs the user's approval | "Clean, modern and user-friendly" |

In row 1, a screen without controls, such as a display, needs no action; saying what will appear is enough.

In row 6, something creates the first record when the code or a plan task adds it, or when the documents name a person or a system that already can, such as a till that sends every order. A text for the empty case, or a file that somebody could fill by hand, does not create it.

## Using the checklist

- The result of a row is one of: passes, finding, question, not checked, does not apply. Say once for the whole scope what does not apply, not for every screen.
- Judge only what the scope adds or changes. An older problem elsewhere on the screen is at most a question.
- A finding needs a fix or an answer. A question goes on the watch list; it never blocks and never lowers the verdict. Whether a look is attractive is never a finding.
- Write one finding for the same gap on several screens. Name the screens in it.

## In validation

In step 3, decide the size, then check the look decision and the rows. In step 4, repair what the table allows, and leave the rest as pending approvals:

| What is missing | What to do |
|---|---|
| Any word on row 2 | Add one line for the whole plan to its Global Constraints, or to the UI tasks when it has none, and the matching checks to those tasks. Record one finding in section 5, and one entry under "Decisions made without your reply". When it would change how something existing behaves, or what data is kept, it is a pending approval |
| The look or text of a state in row 1 | On a screen whose look is decided, write short default wording for a state that the spec has or that the screen reaches anyway, such as a failed load, with the actions that the screen already has, and record it under "Decisions made without your reply". A new action, promise, factual claim or change in what the user can do is a pending approval |
| A source or day-one view in row 6 that the code answers and the spec does not say yet | Write it down in the spec. Section 5 |
| Anything that creates the first record in row 6 | A pending approval, because a way to create it is new scope. Its menu has only these three options: add the way to create it, launch with prepared data, or leave the part out until data exists |
| A task that opens the screens as row 7 says | Add the step to the tasks that draw them. Section 5 |
| Parts of the look that a mockup already approved for its look shows, but the spec does not list | Copy them into the spec. Section 5. Ask about a part that the mockup does not show only when the spec neither holds it nor records it as delegated, as the look menu says for option 1 |
| A look decision (row 8) | A pending approval with the menu below. Never choose colours, type or a look yourself |

A pending approval on row 6 or 8 goes in section 6 with its own decision ID. Every task that draws an affected screen depends on it, so its phase waits as a whole, and so does every later phase, also one without a UI. Tasks in earlier phases do not wait for it. Say this cost in the menu, and name the phases that wait. A read-only request gets the same findings and approvals, and no change to the documents.

### The look menu

These options replace the options of the menu in step 7: "keep the original approach" is not offered, because no look is decided there. The reasons, tradeoffs, effort and confidence that step 7 asks for stay. Offer the options that fit, at most three, and mark your recommendation:

1. **Approve the mockup in the spec for its look.** Only when that mockup shows real colours, type and content; then recommend it. Otherwise do not offer it, and say why.
2. **Make a mockup first, and approve it for its look.** When option 1 is not offered. Recommend it for screens that customers use. Suggest comparing two or three directions that differ in their idea; several layouts with the same colours and type are one direction.
3. **Follow an existing screen.** Recommend it for internal and admin screens. You may suggest a screen by name; the user decides.
4. **Plain on purpose.** Give the reason that would be recorded.

With option 1, two more things go in the same question:

- List every part of the look that the mockup does not show and the spec does not hold, such as dark mode, another main screen, the idea or the direction. Offer one answer for all of them: "propose them and show me at the first screen". Say that a part without an answer keeps the phase waiting. A missing state is not such a part; the row 1 line of the table covers it.
- When the spec quotes no words of the user about the look, ask for them, or whether there is nothing to add.

### The answer to the look menu

- Only a reply that picks one of the options, or describes one of the three forms, decides the look. "Fine", "go ahead", "go with your recommendations" or an approval of the plan does not: the decision stays pending, and the final reply says what is still needed.
- Quote only what the user wrote. For a picked option, record which option was chosen and the date; never give the text of an option as the user's words.
- **Option 1:** copy the colours, type and focal points that the mockup shows into the look decision. Take the idea and the direction only from the words of the user or the spec, never from the mockup. The user's words about the look are a part like any other: they stay pending when the reply does not answer that request, and a reply that there is nothing to add answers it.
- **Parts that the mockup does not show:** record a part as delegated only when the reply says so, with that answer or in the user's own words. Write in the spec which parts are delegated, the date, and that the session that builds them proposes values and shows them to the user with the first finished screen. Write no values for them. Delegated parts do not hold back the phase.
- A part that the reply does not answer stays pending under the same decision ID, and its phases wait. Never record it as delegated, and never fill it in from the mockup's other colours, from another screen or from the existing styles.
- **Option 2:** the decision stays pending until a mockup is approved for its look.
- **Option 3:** when the reply names no screen and the menu did not suggest exactly one, the decision stays pending until the user names it.
- **Options 3 and 4:** write the form into the spec with everything that form asks for, and the date of the reply.
- After an answer that settles the look, check rows 1 to 7 again for the screens it covers.
