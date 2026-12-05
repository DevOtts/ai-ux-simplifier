# The decision screen manifesto

**AI does the work. The screen is where you decide.**

## The claim

Almost every interface in use today is a **management screen**. It lays out what the system knows
(stages, fields, statuses, settings, logs) so that a person can operate the work.

That was the right design when the person did the work. The screen was their workbench.

It is the wrong design now. When AI does the work, what is left for the person is the decision. A
workbench handed to someone who only needs to decide is a pile of things to read.

So the interface has to change kind, not just lose weight. It becomes a **decision screen**: the
result arrives finished, shown as the real thing, with one button to say yes.

Every layout that exists today should be put through this change.

## Why management screens fail

A management screen looks transparent. It shows everything, so nothing is hidden.

But every element on a screen is a silent question to the person looking at it: *do I need to care
about this?* Thirteen dropdowns with suggested values are thirteen questions. A status board with
six columns is six questions before the person has found their own task.

The system did the work, then handed the person the job of checking the system. People say this in
their own words every time:

- "I'm not always sure what it's asking me to do."
- "[The tool] has a lot going on and too much reading/options."
- "I'm a little lost of what I'm supposed to be reviewing."
- "no review required. no manual inputs."

These are real answers from the people who used the three products this method came from. None of
them asked for a nicer layout. They asked to be told what to do, or to not be asked at all.

## Four theses

**1. The work moves from the person to the system.**
A minimal screen is what is left after the system decided. If you only hide things, you made the
screen prettier, not easier. Every field you show is a decision you did not make.

**2. People judge objects, not descriptions.**
Looking at the ad takes a second. Reading six statuses about the ad takes a minute and still does
not say whether it is good. Show the thing itself: the ad, the document, the lines of the file.

**3. Attention is spent only where the system is unsure.**
If the system cannot decide one thing, that one thing becomes a question, with the real values on
the buttons. A question, a yellow box, a red line mean something because they are rare.

**4. It has to be true.**
A confident screen over a system that cannot decide is worse than a busy one. Green only when the
system actually checked. An error always comes with the way out. Every design states what it
promises that the system cannot do yet.

## The test

For any element on any screen, ask one question:

> Does this help the person decide, or does it show how the system works?

The first kind stays. The second kind goes behind a switch, or out.

## What a decision screen looks like

- One screen on the happy path, with one primary button, big and visible.
- The answer is already filled in. The person confirms.
- Two or three clicks from wherever they started. No screen that is only for reading.
- About 25 words of running text, in the person's own vocabulary.
- Technical detail behind one switch, off by default.
- Advanced options one click away, hidden.

## What this is not

- **Not minimalism as a style.** The measure is how much work is left for the person, not how much
  white space is on the page.
- **Not hiding complexity.** Hiding without deciding moves the problem one click deeper.
- **Not removing control.** Everything the expert needs is still there, one click away. It is just
  not in everyone's way.
- **Not a promise that the system is always right.** It is a way of drawing the screen so that the
  one place the system is unsure is the one place the person looks.

## Where this comes from

Three real products shipped a management screen, heard the same feedback and were redrawn:

| Product | Management screen | Decision screen |
|---|---|---|
| A file import in a sales tool | 6 clicks, 4 screens, about 810 words, 13 dropdowns | 2 clicks, one card, one button |
| An approval board for AI-built ad campaigns | 6 columns of pipeline stages, about 16 buttons, no ad in sight | The card is the ad, one button per card, approve in 1 click |
| A reviewer for AI-resized creative assets | One page five screens tall, three actions on every item | A grid of thumbnails, one decision per item, one send per batch |

The cases, with what was removed and what the users said, are in
[`references/cases.md`](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/references/cases.md).

## Use it

The [`ai-ux-simplifier`](README.md) skill applies this to your own product. It reads the screen
you have, decides what the system should decide, draws the decision screen as a working mockup and
checks it against these rules before showing it to you.

---
_Authored by [DevOtts](https://github.com/DevOtts)._
