---
name: ai-ux-simplifier
description: 'Turn management screens into decision screens. Draws a minimal, working HTML mockup of a task before any UI is built: one screen on the happy path, one big button, the answer already filled in by the system, 2 or 3 clicks from every entry point, a click counter on top and an honest list of what the system cannot do yet. Use when the user says "/ai-ux-simplifier", "simplify this UI", "simplify this screen", "simplify this flow", "too many clicks", "this screen has too much information", "users are lost", "no clear call to action", "reduce friction", "mockup this flow", "mock it", "redesign this UI", "design the screen for this feature", or asks for a UI, UX, screen, user flow, modal, wizard, form or dashboard design. Also use before planning or building any feature that has a user-facing surface.'
version: 0.1.0
license: MIT
author: DevOtts
author_url: https://github.com/DevOtts
homepage: https://github.com/DevOtts/ai-ux-simplifier
repository: https://github.com/DevOtts/ai-ux-simplifier
metadata:
  platforms: [claude-code, cursor, openclaw, mcp, openai]
  category: "Design & UI/UX"
keywords: [ui, ux, ui-design, ux-design, mockup, prototype, wireframe, user-flow, simplify, redesign, fewer-clicks, friction, call-to-action, decision-screen, ai-native, human-in-the-loop, claude-code]
---

# ai-ux-simplifier — AI does the work. The screen is where you decide.

Most interfaces in use today are **management screens**: they lay out what the system knows
(stages, fields, statuses, settings) so a person can operate the work. That made sense when the
person did the work.

When AI does the work, what is left for the person is the decision. The interface becomes a
**decision screen**: the result arrives finished, shown as the real thing, with one button to say
yes. This skill draws that screen first, as a mockup that works, before anyone builds the other one.

It comes from three real products that shipped a management screen, heard the same feedback (too
much information, no clear call to action, people did not know what to do first) and were redrawn.
The cases, with what was removed and what users said, are in
[`references/cases.md`](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/references/cases.md). Read it on the first run in a project.

## The spirit (read this before the rules)

A management screen looks transparent, but every element on it is a silent question: "do I need to
care about this?" The person is handed the system's work and has to find their own task inside it.

A decision screen starts from the person. They came to finish one thing. So the system does the
thinking, takes the decision and presents the finished result, and the screen is only the question
"may I?" with one button.

Four things follow, and the rules below are these four made checkable:

1. **The work moves from the person to the system.** A minimal screen is what is left after the
   system decided. If you only hide things, you made it prettier, not easier.
2. **People judge objects, not descriptions.** Looking at the ad takes a second; reading six
   statuses about the ad takes a minute and still does not say if it is good.
3. **Attention is spent only where the system is unsure.** A question, a yellow box, a red line
   mean something because they are rare.
4. **It has to be true.** A confident screen over a system that cannot decide is worse than a busy
   one. That is why green needs a real check and every mockup lists what it promises.

Test for any element: does this help the person decide, or does it show how the system works? The
second kind goes behind the switch or out.

## What you deliver

1. **A working, animated HTML mockup** of what happens after the person clicks an entry point.
   Every entry point lands on the same screen.
2. **A click counter at the top**, with the goal for each entry point.
3. **Real data** wherever it exists, and a note saying which values are real and which are examples.
4. **A lessons table**: first version → final version → the rule taken from it, with real quotes.
5. **A list of what the mockup promises and the system does not do yet.**

All five live in one HTML file built from [`assets/template.html`](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/assets/template.html) and
checked by [`scripts/check.py`](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/scripts/check.py).

## The rules

Follow all of them. Each one comes from something a user said in the cases.

1. **One screen on the happy path, with one primary button, big and visible.**
2. **The system arrives with the answer ready.** The person confirms. Progress is shown while the
   system works, and there is nothing to read or fill in meanwhile.
3. **Ask only what the system cannot decide**, as a plain question with real values on the
   buttons. Never a table of fields. Only the item with a problem becomes a question.
4. **Show the thing itself** (the ad, the document, the file's lines), not a status about it.
5. **Technical detail and settings sit behind one switch, off by default.**
6. **At most about 25 words of running text on the happy path**, in the user's words. No system
   vocabulary: no ids, stage names, internal nouns.
7. **Yellow and red only for a real problem. Green only when the system actually checked.**
8. **An error is one short sentence plus the way out.** Never a dead end.
9. **Advanced options exist, one click away, hidden.**
10. **2 or 3 clicks on the happy path, and no screen that is only for reading.**

When two rules pull apart, the person finishing the task wins over completeness.

## Step 1 — Read the real thing first

Do not draw from the request alone. Before any HTML:

- **The entry points.** Take them from the request. If it names none, find where the task starts in
  the real product (buttons, menu items, cards that suggest the action) and use every one. Ask the
  user only if the product has no trace of the task.
- **The current screen, if one exists.** Open the code or the screenshots. Count its clicks,
  screens and words. That count is the "first version" column of the lessons table.
- **The feedback, if any.** Meeting transcripts, reviews, survey answers, rejected mockups in the
  project folder. Copy quotes exactly, with the file they came from. If the project has an earlier
  mockup that was rejected, compare it with what was approved.
- **Real data.** Read real names and values from the system (a query, an API read, a fixture the
  team uses). Keep a list of what you read and what you had to invent.
- **What the system can do today.** For each thing the screen will do or claim, find the endpoint,
  tool or job behind it. What you cannot find goes in the promises list.

## Step 2 — Decide before you draw

List everything the current flow (or the obvious first draft) would ask or show, and give each line
one of four fates:

| Fate | When | In the mockup |
|---|---|---|
| **System decides** | A rule, a default, the data or a model settles it | Already filled in; at most one line saying why |
| **Ask** | The system truly cannot know | One question, real values as buttons |
| **Hide** | True, but only some people need it sometimes | Behind "more options" or the detail switch |
| **Remove** | It describes the system, not the task | Gone |

Then set the click goal for each entry point: the entry click plus the confirm is 2; one honest
question makes 3. If an entry needs more than 3, say why in the report and pass
`--max-goal N` to the check. Do not raise the goal to make a crowded flow pass.

If most lines end up as "ask", the screen is not the problem: the system lacks a rule. Say so to
the user instead of drawing a form.

## Step 3 — Build from the template

Copy `assets/template.html` and replace the example. Keep the hooks; the check reads them.

| Hook | Meaning |
|---|---|
| `[data-door][data-goal][data-count]` | An entry point and its click goal |
| `data-first="ask"` on a door | This entry opens the question first |
| `.screen[data-screen][data-path]` | `happy` (exactly one), `side` (a question, an adjustment), `auto` (progress, done) |
| `[data-thing]` | The thing itself. Its own text is not counted as running text |
| `.cta` | The one primary button of a screen |
| `[data-go]`, `[data-toggle]` | Go to a screen; show or hide a block that starts hidden |
| `[data-detail]` | Technical detail, shown only with the detail switch on |
| `.warn` / `.bad` + `data-problem` | The real problem behind the colour |
| `.ok` + `data-verified` | What the system read back to earn the green |
| `.err` | One sentence and at least one button |
| `#datanote`, `#lessons`, `#promises` | The three honesty sections |

How to fill it:

- **The host** is the screen the person is already on, drawn lightly, with every entry point as a
  working button. It dims when the sheet opens.
- **The happy screen** has the thing on one side and, on the other, one line of why, the primary
  button and one line of reassurance under it. Label the button with what happens
  ("Import 4 lines", "Publish paused"), never "Continue" or "Next".
- **A blocked primary button says what is missing** ("Answer 1 question to import") and stays
  disabled until it is true.
- **A question** names the doubt in the person's words and offers the real values. Mark the
  system's pick as recommended. Once answered, it shrinks to one line.
- **Redo asks what went wrong first**, with ready reasons as chips and room for a note.
- **Many items to review** (a batch of images, a list of lines): show them as the things
  themselves, one decision per item, one send for the batch. The goal is the fixed clicks; say
  "plus one per item" in `#datanote`.
- **The done screen** says what happened and what was checked, with one button back.
- **Every control does something.** A button that only says what it would do teaches the reviewer
  nothing. If a branch is out of scope, leave it out.
- **Write the copy in the language of the people who will use the product**, not the language of
  this conversation.
- Keep it one self-contained file: no build step, no external scripts.

## Step 4 — The honesty sections

- **`#datanote`**: which values on screen are real and which are examples. One line.
- **`#lessons`**: one row per case. Use the project's own first version and feedback. If the
  project has none yet, use rows from `references/cases.md` and say they come from other projects.
  Every quote is exact and sourced. If no words were recorded, write what the record says and that
  it is second-hand. Never tidy a quote and never invent one.
- **`#promises`**: each thing the mockup shows that the system does not do yet, in the user's
  terms, with where you looked. Include the checks behind every green mark and every pre-filled
  answer. If there is truly nothing, the one item says so and says how you verified it.

## Step 5 — Gate

```bash
python3 <skill-dir>/scripts/check.py <mockup.html>
```

Exit 0 is required before you show the mockup. Fix the mockup, not the check. Then do what the
script cannot:

1. Open the file in a browser. From each entry point, walk the happy path and confirm the counter
   ends on its goal. Trigger the error state and take the way out.
2. Turn the detail switch on and off.
3. Read the happy screen aloud as the user. Any word they would not say gets replaced.
4. For each green mark, name the read-back that would make it true in the real system.

If you cannot open a browser or run Python in this session, walk the same checks by hand and say
in the report which ones ran by hand.

## Step 6 — Hand over

- Save next to the project's plan or docs (for example `<docs>/<feature>/mockup/<task>-mockup-v1.html`).
  A new round is a new file (`-v2`); a refused one is renamed `-rejected` and kept, because the
  next lessons table needs it.
- If a tool for publishing a private page is available and the content is not sensitive, publish
  it and give the link, so the user can open it on a phone and send it to reviewers.
- Report in a few lines: the path or link, clicks per entry against the goal, how many promises
  are open, what is real and what is example, and the check result. Ask the reviewer one thing:
  to do the task once without help and say where they stopped.

## When the answer is not a mockup

- **The system cannot decide almost anything yet.** The work is the rule or the data, not the
  screen. Say it, and show the smallest mockup that is honest: usually one question.
- **The task should not have a screen.** If it can run on its own and only report, propose that
  and mock the report.
- **The user wants a dense expert surface** (a table for people who live in it all day). Say that
  this skill's rules do not fit and ask before bending them.

## If only this file was installed

Some installers copy this `SKILL.md` and nothing else. The method above still runs:

- **Template.** Fetch `plugins/ai-ux-simplifier/skills/ai-ux-simplifier/assets/template.html` from https://github.com/DevOtts/ai-ux-simplifier.
  If you cannot, write the page yourself: one self-contained HTML file with a dark demo bar on top
  (click counter `#clicks`, goal `#goal`, the data note, a "Detailed view" switch that starts off,
  "Simulate error", "Start over"), a lightly drawn host screen holding every entry point as a
  working button, and one sheet that every entry opens. The sheet holds the screens: an optional
  question (`side`), a progress list that advances by itself (`auto`), the one happy screen with
  the thing itself beside one primary button (`happy`), and a done screen (`auto`). Under the stage
  go the lessons table and the promises list. Use the hooks from the Step 3 table exactly.
- **Check.** Fetch `plugins/ai-ux-simplifier/skills/ai-ux-simplifier/scripts/check.py` from the same repo and run it. If you cannot run
  Python, walk the rules by hand: one `happy` screen; one `.cta` on it; a click goal of at most 3
  on every entry; the thing itself present; no field or table in view on the happy screen; at most
  25 words of running text there (not counting buttons, the thing, or anything hidden); detail and
  advanced blocks hidden at the start; every yellow or red block names its problem; every green
  names its check; every error has a button; the three honesty sections are filled; no placeholder
  text is left.
- **Cases.** `plugins/ai-ux-simplifier/skills/ai-ux-simplifier/references/cases.md` in the repo holds the three founding cases. Without it,
  build the lessons table from the project's own first version and feedback only.

Say in your report which of the three you fetched, which you rebuilt and which checks ran by hand.

## Install

```sh
# Claude Code (full bundle)
/plugin marketplace add DevOtts/ai-ux-simplifier
/plugin install ai-ux-simplifier@devotts

# Any agent that reads SKILL.md
npx skills add DevOtts/ai-ux-simplifier -a <agent>
gh skill install DevOtts/ai-ux-simplifier
```

## Security considerations

- No secrets are needed to install or run this skill.
- It reads the project's screens, feedback files and data. Real names and values can end up in the
  mockup, so check the file before sharing it outside the team, and remove people's names from
  quoted feedback before publishing.
- The mockup is one static HTML file: no external scripts, nothing sent anywhere.
- `check.py` only reads the file it is given, uses the Python standard library and makes no
  network calls.
- Publish a page only when the user's agent has a tool for it and the content is not sensitive.

---
_Authored by [DevOtts](https://github.com/DevOtts)._
