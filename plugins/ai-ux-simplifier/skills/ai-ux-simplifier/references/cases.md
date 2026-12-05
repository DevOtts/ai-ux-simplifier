# The three founding cases

Three real products shipped a first interface that people did not use, got feedback and were
redrawn. The same complaint came back each time: too much information, no clear call to action,
the person did not know what to do first. Read this before drawing, and reuse the rows in a
mockup's lessons table only when the project has no feedback of its own (say they come from other
projects).

Company, product and people's names are removed. A product name inside a quote is replaced with
"[the tool]". Everything else in a quote is as recorded, including the spelling of auto-captioned
calls. Where the record is second-hand it says so.

## 1. A file import inside a sales tool

Sales staff import a supplier's price file into a quote.

| | First version | Final mockup |
|---|---|---|
| Clicks | 6, starting behind an overflow menu | 2 (open, then **Import N lines**) |
| Screens | Upload, Map columns, Review and edit, Import | One modal with three states: ready, questions, failure |
| Reading | About 810 words before Import; 13 dropdowns; a 50-row grid; a 70-word warning | A verdict line, a four-fact strip, one green button |

What changed:

- **Removed:** the Map and Review screens as mandatory steps, the 4-step stepper, the tips, the notes
  and totals panels, the 70-word "cannot be undone" paragraph, an option the backend could not do.
- **Hidden:** "Review or edit lines" as a footer link; "What we checked" collapsed; "Change" as a link.
- **Decided by the system:** the name (from the quote number), the destination quote (by rule; asks
  once only when several exist and none is primary), the supplier, the cost column. It tests every
  answer combination against the printed total, and remembers answers per file format.
- **Primary action:** one green button, disabled and relabelled with what is missing
  ("Answer 1 question to import") until it is true.
- **Exceptions:** only the problem becomes a question, with real values from the file as the buttons
  ("Unit Price $54.12, $18.40…" against "List Price $72.00…"). An answered question shrinks to one row.
- **Colour:** the old orange guidance box was read as an error, so amber now means "needs you" only.

Feedback (a survey of the 16 people who use it, a beta form, and a review call):

- "The interface is very busy with a lot of words and I'm not always sure what it's asking me to do." (user, survey)
- "[The tool] has a lot going on and too much reading/options." (user, survey)
- "if i could simply drag & drop the file, click next, and it's done." (user, survey)
- "no review required. no manual inputs." (user, survey)
- "the dialog box has a lot of text... the orange coloring read more like a warning or error than routine guidance" (user, beta form)
- "I didn't understand the top section - at all nor do I really have time to read all of that." (user, beta form)
- "A lot of them said a fewer clicks, so they said that they only wanna have three or four clicks. There's too much reading in quotes, so the goal is to kind of drop the file and then you just move on." (the users' manager, call)
- "if we have a problem we just show the problem, not the entire table." (product owner, call)
- "if it's everything right, it goes straight to the last part... with like a big. Green check" (product owner, call)
- "That's not the issue. They are hiding the issue for you." (product owner, call, about a request for drag and drop, which the tool already had)

Rules this case gives: the system decides and the person confirms; only the problem is a question,
with real values as buttons; a request is a symptom, so find the pain behind it; benchmark clicks
against what people already use instead (here, a chat assistant that did the same job in 4).

## 2. An approval board for ad campaigns

A team approves ad campaigns that an AI pipeline builds.

| | Rejected mockup | Approved mockup |
|---|---|---|
| Structure | 6-column board by pipeline stage, token meter, event stream, drawer with tables | 4 columns by who must act; each card is the ad itself |
| First screen | About 250 to 350 words, about 16 competing buttons, no ad in sight | About 120 to 150 words, one filled button per card |
| Clicks | About 7 to approve and go live, including a role switch | Approve 1, go live 2, send back 3 |

What changed:

- **Removed from the default view:** state codes, rule ids, token counts, account ids, the preflight
  table, the steps list, the event stream, the intro paragraph, the simulation controls.
- **Hidden:** one "Detailed view" switch, remembered per person, reveals codes, the record and the
  "same action from chat" block.
- **Decided by the system:** the default view is "Needs you"; the confirmation sentence is written
  for the person with the real amount ("Start spending $95 a day on Google?"); each problem carries
  its own fix ("This task has no landing page. Add it on the task.").
- **Primary action:** one filled button per card. Everything else is quiet or a text link.
- **The thing itself:** the card body is the ad as the platform shows it, not chips about it.
- **Inline confirm** instead of a modal; "What's off?" with reason chips when sending back.
- **An action the viewer may not take is not shown**, with one line saying who can.

Feedback: the owner's exact words at the rejection were not kept. The project record written that
day says the first board was rejected for "too many words and no clear call to action". The one
direct phrase on file is the approval of the second: "way better". The approved spec then turned
the lesson into testable rules: at most 25 words of running text per card, and a click budget.

Rules this case gives: show the thing, not a status about it; organise by what the person must do,
not by how the system works; one switch for all technical detail, off by default; write the word
and click budgets down so they can be checked.

## 3. A reviewer for AI-resized creative assets

Designers check the sizes an AI tool produced from one master design.

| | First versions | Final (seventh round) |
|---|---|---|
| Structure | One option with five tabs plus extra pages and a 14-state control panel; another with nine screens; then one page 4,693 px tall, about 5 screens | A list of rows; an expanded row is a grid of thumbnails; a one-screen lightbox |
| Actions | Approve, Retry and Reject on every variant; two approval gates; redo from 3 places | **Looks good** per asset, then **Send to Team Review** per batch |
| Clicks | 2 to 4 clicks plus 2 to 5 scrolls to find the action | About 2 plus one per asset, arrow keys between assets |

Round by round: a 12-item written review cut 9 steps to 5 stages, merged two lists, hid credits
and turned popups that said "Would open…" into inline notes. The next round cut the page to about
2,249 px. The next made the simple view the default and moved the rest to an admin view (about
1,487 px). Then real test data and one decision per asset. The last round fixed what reviewers
could not see: the whole artwork fits on screen and is sharp.

What changed:

- **Removed:** the 9-step bar, the credits section, the duplicate lists, per-variant
  Approve/Retry/Reject, the double gate, manual archive buttons.
- **Hidden:** everything technical behind one "Detailed view" switch; the exact error is there too,
  while the person sees a plain one-sentence reason and one next action.
- **Decided by the system:** the trigger (a checkbox where people already work), all sizes at once,
  file names and folders, statuses, saving only what was approved, archiving after 7 days.
- **Redo asks first:** "What looked off?" with chips (Cropped wrong, Text unreadable, Logo missing,
  Wrong colors, Product distorted, Layout broke, Other) and an optional note. The answer becomes the
  instruction, and the result comes back as a new version to check.
- **Results are shown as the results:** a thumbnail per size with a status mark.
- **The primary button states what is missing:** disabled with "10 left" until every asset has a decision.

Feedback (a written review by the design lead, and two calls):

- "To be honest I'm a little lost of what I'm supposed to be reviewing in this and how to move through it to test it as this is my first involvement in [the tool]. Whenever I click on something it just says "would open.." in a pop up at the bottom of the screen." (design lead, written review)
- "We're thinking that the sizes and redo several deliverables may be able to get consolidated into one as it seems redundant." (design lead, written review)
- "I don't think the Credit & checks section is necessary in this view." (design lead, written review)
- "Will the step by step section at the top be shown on each rollout or is this just for our knowledge as we build it?" (design lead, written review)
- "When pressing redo, how do you add a prompt of what needs to change when it is redone?" (design lead, written review)
- "can't zoom out" and "pixelated" (design lead, on the sixth round; two-word fragments are all that was kept)
- "What is the the pain points where you need to click, click, click, click too much?" (product owner, discovery call)

No one on record said "too much information" in those words here: the nearest are "a little lost",
"redundant" and "not necessary".

Rules this case gives: a mockup the reviewer cannot move through teaches nothing, so every click
must do something; one decision per item, one send per batch; ask what went wrong before redoing;
if the person cannot see the whole thing clearly, nothing else on the screen matters.

## What the first versions had in common

Draw none of these on the happy path:

- a stepper, numbered tabs or a wizard for something the system could have finished;
- columns, statuses and names taken from how the system works inside;
- a screen whose only job is to be read before the next one;
- a table or form of fields that already had suggested values;
- tips, intro paragraphs and long warnings above the action;
- ids, token counts, credits, logs and "how it works" in the default view;
- several buttons of the same weight, or the same action reachable from several places;
- colour used for guidance, so real problems stop standing out;
- a control that only says what it would do.
