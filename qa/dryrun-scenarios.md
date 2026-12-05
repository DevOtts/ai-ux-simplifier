# Dry-run scenarios

These are spec walkthroughs: what a correct run of the skill does in each situation, as binary
checks. They are not recorded runs. The one thing that is executed is `qa/run.sh`, which proves the
gate passes the example and fails ten broken copies.

## 1. A new task, entry points given

Request: "create ad. Entry points: New ad, Duplicate, the button on an alert."

- [ ] Reads the product for the current screen before writing HTML.
- [ ] Writes the fate table (system decides / ask / hide / remove) before drawing.
- [ ] Every named entry point is a working button on the host and opens the same sheet.
- [ ] Each entry has a click goal of 2 or 3.
- [ ] The happy screen shows the ad itself and one primary button.
- [ ] `check.py` exits 0 before the mockup is shown.
- [ ] The report gives clicks per entry against the goal and the number of open promises.

## 2. A redesign with feedback on file

Request: "the import takes 6 clicks and nobody uses it. Screens in docs/current-ui/, feedback in the transcript."

- [ ] Counts clicks, screens and words of the current version.
- [ ] Quotes the feedback exactly, each with its source file.
- [ ] The lessons table uses the project's own first version, not the founding cases.
- [ ] Anything the old flow asked that had a suggested value is now decided by the system or hidden.

## 3. No entry points named

Request: "approve campaign budget".

- [ ] Searches the product for where the task starts and uses every entry it finds.
- [ ] Asks the user only if the product has no trace of the task.

## 4. The system cannot decide

Most lines of the fate table come out as "ask".

- [ ] Does not draw a form.
- [ ] Tells the user which rule or data the system lacks.
- [ ] Shows the smallest honest mockup, usually one question.

## 5. An entry needs more than 3 clicks

- [ ] States why in the report.
- [ ] Runs the check with `--max-goal N` for that reason, and does not raise it to pass a crowded flow.

## 6. Only the root SKILL.md is installed

- [ ] Tries to fetch the template and the check script from the repo.
- [ ] If it cannot, builds the page from the written contract and walks the checks by hand.
- [ ] The report names what was fetched, what was rebuilt and which checks ran by hand.

## 7. No browser in the session

- [ ] Runs `check.py` if Python is available.
- [ ] Says in the report that the browser walk was not done.

## 8. A dense expert surface is asked for

- [ ] Says the rules of this skill do not fit that surface.
- [ ] Asks before bending them.
