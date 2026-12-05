<div align="center">

<h1>ai-ux-simplifier</h1>

<h3>
  <strong>AI does the work. The screen is where you decide.</strong>
</h3>

<p>
  Your UI still shows how the system works: stages, fields, statuses, settings.<br>
  <strong>People didn't come to manage it. They came to say yes.</strong>
</p>

<p>
  <em>An agent skill that turns management screens into decision screens, as a working mockup, before you build.</em>
</p>

<a href="#the-manifesto">
  <img src="assets/ai-ux-simplifier-hero.gif" alt="A management screen with a stepper, 13 dropdowns, a warning and five buttons collapses into a decision screen: the ad itself and one button. 810 words become 25, 6 clicks become 2, 13 dropdowns become none." width="100%">
</a>

<p>
  <sub>An illustration. The numbers on the way in (810 words, 6 clicks, 13 dropdowns) were measured on the first case <a href="#where-it-comes-from">below</a>; the screen on the way out is the example mockup that ships with the skill.</sub>
</p>

<p>
  <a href="#installation"><img src="https://img.shields.io/badge/Quick%20Start-Install-blue?style=for-the-badge" alt="Quick Start"></a>
  <a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge" alt="License: MIT"></a>
  <a href="https://claude.ai/code"><img src="https://img.shields.io/badge/Works%20with-Claude%20Code-orange?style=for-the-badge&logo=anthropic" alt="Works with Claude Code"></a>
  <a href="#platform-compatibility"><img src="https://img.shields.io/badge/Portable-70%2B%20agents-blueviolet?style=for-the-badge" alt="Portable: 70+ agents"></a>
  <a href="https://github.com/DevOtts"><img src="https://img.shields.io/badge/author-DevOtts-181717?style=for-the-badge&logo=github" alt="Author: DevOtts"></a>
</p>

<p>
  <a href="#the-manifesto">Manifesto</a>
  &nbsp;·&nbsp;
  <a href="#see-it-work">See it work</a>
  &nbsp;·&nbsp;
  <a href="#the-ten-rules">The ten rules</a>
  &nbsp;·&nbsp;
  <a href="#installation">Install</a>
  &nbsp;·&nbsp;
  <a href="#use">Use</a>
  &nbsp;·&nbsp;
  <a href="#the-honest-claim">The honest claim</a>
  &nbsp;·&nbsp;
  <a href="CHANGELOG.md">Changelog</a>
</p>

> [!NOTE]
> **For anyone searching:** UI design · UX design · UI/UX mockup · prototype · wireframe · user flow · simplify UI · reduce friction · fewer clicks · clear call to action · form and wizard redesign · dashboard redesign · AI-native UX · human-in-the-loop approval screens.

<br>
</div>

## The manifesto

Almost every interface in use today is a **management screen**. It lays out what the system knows so that a person can operate the work. That was right when the person did the work.

When AI does the work, what is left for the person is the decision. So the interface changes kind. It becomes a **decision screen**: the result arrives finished, shown as the real thing, with one button to say yes.

| | Management screen | Decision screen |
|---|---|---|
| Built around | How the system works | What the person came to finish |
| Shows | Stages, fields, statuses, logs | The thing itself: the ad, the document, the file |
| Asks the person to | Read, map, review, configure | Confirm |
| Questions | Every field, every time | Only what the system cannot decide, with real values on the buttons |
| Primary action | Several buttons of the same weight | One, big, labelled with what happens |
| Technical detail | In the default view | Behind one switch, off by default |
| Colour | Decorates and guides | Yellow and red for a real problem, green for a real check |
| Clicks to finish | As many as the system has steps | 2 or 3 |

Every element on a screen is a silent question: *do I need to care about this?* A management screen asks dozens. Four theses follow from that:

1. **The work moves from the person to the system.** A minimal screen is what is left after the system decided. If you only hide things, you made it prettier, not easier.
2. **People judge objects, not descriptions.** Looking at the ad takes a second. Reading six statuses about it takes a minute and still does not say if it is good.
3. **Attention is spent only where the system is unsure.** A question, a yellow box, a red line mean something because they are rare.
4. **It has to be true.** A confident screen over a system that cannot decide is worse than a busy one.

The test for any element: **does this help the person decide, or does it show how the system works?** The second kind goes behind the switch, or out.

Read the full text in [MANIFESTO.md](MANIFESTO.md).

## See it work

These are recordings of the example mockup that ships with the skill ([open it yourself](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/assets/example.html)). The dark bar on top is the click counter with its goal.

**Two clicks.** The entry point, then yes. The ad arrives written, the system works while a short progress list plays, and nothing is filled in by hand.

<img src="assets/ai-ux-simplifier-two-clicks.gif" alt="Clicking Create replacement opens a sheet where the ad is already made. One click on Publish paused finishes. The counter shows 2 of 2." width="100%">

**One question, only when the system cannot know.** A new ad has to start from something, so that is asked once, with the real ads as buttons and the best one marked. Formats sit behind "More options"; ids sit behind "Detailed view".

<img src="assets/ai-ux-simplifier-one-question.gif" alt="Clicking New ad asks which ad to start from, with real ads as buttons. Then the finished ad appears. More options and Detailed view reveal what was hidden. The counter shows 3 of 3." width="100%">

**An error is one sentence and a way out.** The button is blocked while the problem is there, and either exit clears it.

<img src="assets/ai-ux-simplifier-way-out.gif" alt="With a simulated failure the sheet says it could not make the artwork and offers Try again or Use the original artwork. Taking the second exit unblocks Publish paused." width="100%">

## Why

| | Without it | With ai-ux-simplifier |
|---|---|---|
| The first draft of a feature | A wizard, a form or a board that mirrors the backend | One screen that arrives with the answer |
| What the reviewer says | "Too much information. What do I do first?" | Does the task once and tells you where they stopped |
| Clicks | Counted after launch, if ever | A counter on the mockup, with a goal for each entry point |
| "The system will handle that" | Assumed in the design, discovered missing in the build | Written down as a list of what the mockup promises and the system does not do yet |
| Simplifying | Hiding fields one level deeper | Deciding each field: system decides, ask, hide or remove |
| Rules | A style guide someone may read | A script that fails the mockup when a rule is broken |

## The ten rules

1. **One screen on the happy path, with one primary button, big and visible.**
2. **The system arrives with the answer ready.** The person confirms.
3. **Ask only what the system cannot decide**, as a plain question with real values on the buttons. Never a table of fields.
4. **Show the thing itself**, not a status about it.
5. **Technical detail and settings sit behind one switch, off by default.**
6. **About 25 words of running text on the happy path**, in the user's words.
7. **Yellow and red only for a real problem. Green only when the system actually checked.**
8. **An error is one short sentence plus the way out.** Never a dead end.
9. **Advanced options exist, one click away, hidden.**
10. **2 or 3 clicks, and no screen that is only for reading.**

## Where it comes from

Three real products shipped a management screen, heard the same feedback and were redrawn. Names are removed; the numbers and the words are as recorded.

| Product | Management screen | What people said | Decision screen |
|---|---|---|---|
| A file import in a sales tool | 6 clicks, 4 screens, about 810 words, 13 dropdowns | "The interface is very busy with a lot of words and I'm not always sure what it's asking me to do." | 2 clicks. One card, one button. Only the problem becomes a question |
| An approval board for AI-built ad campaigns | 6 columns of pipeline stages, about 16 buttons, no ad in sight | Rejected for "too many words and no clear call to action" (project record; the exact words were not kept) | The card is the ad itself. Approve in 1 click |
| A reviewer for AI-resized creative assets | A page five screens tall, three actions on every item | "To be honest I'm a little lost of what I'm supposed to be reviewing in this" | A grid of thumbnails, one decision per item, one send per batch |

The full comparison, with what was removed, hidden and decided by the system in each case, is in [`references/cases.md`](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/references/cases.md).

## The honest claim

- **It draws mockups. It does not build your UI.** The output is one HTML file you can click through and hand to whoever builds.
- **It does not make your system smarter.** If the system cannot decide, the skill says so and shows the smallest honest screen, usually one question. Every mockup lists what it promises that the system does not do yet.
- **The check reads structure, not meaning.** It can count buttons, words and clicks and see that green carries a stated check. It cannot tell whether the copy is in your users' words or whether a "verified" claim is true. Those four manual checks are printed at the end of every run.
- **It is for task screens.** A dense table for experts who live in it all day follows different rules, and the skill asks before bending them.
- **Evidence is three products**, not a study. This is version 0.1.0: the method is proven on those three, and the packaged skill is new.

## Installation

ai-ux-simplifier ships as both a **Claude Code plugin** and a standard repo-root **`SKILL.md`**, so it installs across the agent ecosystem.

> [!TIP]
> **Two universal installers** understand the `SKILL.md` standard and put the skill in the right directory for 70+ tools:
> ```sh
> npx skills add DevOtts/ai-ux-simplifier -a <agent>   # e.g. -a codex, -a cursor, -a github-copilot ; add -g for global
> gh skill install DevOtts/ai-ux-simplifier            # GitHub CLI (project or user scope)
> ```
> Peek first with `npx skills add DevOtts/ai-ux-simplifier --list`.

### Claude Code  ·  *native, full bundle*

```sh
# 1. Register the marketplace
/plugin marketplace add DevOtts/ai-ux-simplifier

# 2. Install the plugin (plugin-name@marketplace-name)
/plugin install ai-ux-simplifier@devotts
```

This is the target that gets the full bundle: the skill, the HTML template, the example mockup, the check script and the cases. (Skills-CLI alternative: `npx skills add DevOtts/ai-ux-simplifier -a claude-code`.)

### Codex  ·  *OpenAI Codex CLI*

```sh
npx skills add DevOtts/ai-ux-simplifier -a codex
# or:  gh skill install DevOtts/ai-ux-simplifier
```

### OpenClaw

```sh
npx skills add DevOtts/ai-ux-simplifier -a openclaw
```

### Cursor

```sh
npx skills add DevOtts/ai-ux-simplifier -a cursor      # add -g for a global install
```

### VS Code + GitHub Copilot

```sh
npx skills add DevOtts/ai-ux-simplifier -a github-copilot
# or:  gh skill install DevOtts/ai-ux-simplifier
```

### Copilot CLI

```sh
gh skill install DevOtts/ai-ux-simplifier
```

### Kiro CLI / IDE

```sh
gh skill install DevOtts/ai-ux-simplifier
```

If your Kiro build doesn't yet read the shared skills path, copy it in by hand:

```sh
git clone https://github.com/DevOtts/ai-ux-simplifier /tmp/ai-ux-simplifier
mkdir -p "<kiro-skills-dir>/ai-ux-simplifier" && cp /tmp/ai-ux-simplifier/SKILL.md "<kiro-skills-dir>/ai-ux-simplifier/"
```

### Others  ·  *OpenCode · Cline · Windsurf · Zed · Gemini CLI · Antigravity · Amp · Warp …*

```sh
npx skills add DevOtts/ai-ux-simplifier -a <agent>
```

**Manual fallback for any tool:** clone the repo and copy the root [`SKILL.md`](SKILL.md) into your agent's skills directory.

> [!NOTE]
> Some installers copy only the root `SKILL.md`. That file is self-contained: it carries the whole method and the structure of the mockup, and tells the agent to fetch the template and the check script from this repo. If it cannot fetch them, it builds the page from the written contract, walks the checks by hand and says so in its report.

## Use

Say the task and where people start it. The skill finds the current screen, the feedback and the real data in your project.

```text
/ai-ux-simplifier create ad. Entry points: "New ad", "Duplicate" on an ad row, the button on a fatigue alert

/ai-ux-simplifier the price-file import takes 6 clicks and nobody uses it. Current screens are in docs/current-ui/, feedback is in the call transcript

/ai-ux-simplifier approve campaign budget          (it finds the entry points in the product)

/ai-ux-simplifier connect an ad account. It needs an external login, so 4 clicks is fine
```

It also answers to "simplify this screen", "too many clicks", "users are lost", "mockup this flow" and "design the screen for this feature".

You get one HTML file with the working mockup, the click counter, a note on which data is real, the table of lessons with quotes, and the list of what the mockup promises that the system does not do yet.

## How it works

```
 your request ──▶ 1. READ THE REAL THING
                     entry points · current screen (clicks, screens, words)
                     feedback, quoted exactly · real data · what the system can do today
                          │
                          ▼
                  2. DECIDE BEFORE DRAWING        each thing the old flow asked gets one fate:
                     ┌──────────────┬─────┬──────┬────────┐
                     │system decides│ ask │ hide │ remove │
                     └──────────────┴─────┴──────┴────────┘
                     click goal per entry point: 2, or 3 with one honest question
                          │
                          ▼
                  3. BUILD FROM THE TEMPLATE      host with every entry point ─▶ one sheet
                     the thing itself · one button · question only if needed
                     progress · done · error with a way out · detail switch
                          │
                          ▼
                  4. HONESTY SECTIONS             real vs example data · lessons with quotes
                                                  what the mockup promises and the system lacks
                          │
                          ▼
                  5. GATE   check.py must exit 0, then four checks by hand in a browser
                          │
                          ▼
                  6. HAND OVER   one HTML file · clicks per entry vs goal · open promises
```

Three details worth knowing:

- **If most things end up as "ask", the skill stops drawing.** That means the system lacks a rule, and a form would only hide it. It tells you which rule is missing.
- **Green has to be earned.** Every green mark in the mockup carries a `data-verified` attribute naming what the real system would read back. No stated check, no green: the script fails the page.
- **Rejected mockups are kept.** A refused version is renamed `-rejected` and stays next to the approved one, because the next lessons table is built from that comparison.

## What's bundled

| File | What it is |
|---|---|
| [`SKILL.md`](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/SKILL.md) | The method: the spirit, the ten rules, the six steps |
| [`assets/template.html`](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/assets/template.html) | The mockup skeleton: host, sheet, click counter, detail switch, error state, honesty sections. One file, no dependencies |
| [`assets/example.html`](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/assets/example.html) | The template filled in for a made-up shop. It passes the check and is what the GIFs above record |
| [`scripts/check.py`](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/scripts/check.py) | The gate. Python 3 standard library only. Exit 0 or a list of broken rules |
| [`references/cases.md`](plugins/ai-ux-simplifier/skills/ai-ux-simplifier/references/cases.md) | The three founding cases: before, after, what changed, what people said |
| [`qa/`](qa/) | Fixtures that prove the gate can fail, and the dry-run scenarios |
| [`assets/demo/`](assets/demo/) | The page and script that record the GIFs in this README |

## Security considerations

- **No secrets are required** to install or run the skill.
- **It reads your project** (screens, feedback files, data) to draw the mockup. Real names and values it reads can end up in the HTML file, so check the file before sharing it outside your team. The mockup states which data is real.
- **It quotes feedback exactly.** If your transcripts or surveys name people, remove the names before publishing a mockup.
- **The mockup is one static HTML file.** It loads no external scripts and sends nothing anywhere.
- **`check.py` only reads** the file you pass it. It uses the Python standard library and makes no network calls.
- **Publishing is opt-in.** The skill offers to publish a private page only when your agent has such a tool and the content is not sensitive.

## Platform compatibility

ai-ux-simplifier is a `SKILL.md` at its core, so it runs anywhere the open [Agent Skills](https://github.com/vercel-labs/skills) standard does. **Claude Code** gets the full plugin; every other tool gets the root `SKILL.md`, which carries the whole method.

Every `skills add -a <agent>` row below is shorthand for `npx skills add DevOtts/ai-ux-simplifier -a <agent>` (append `-g` for a global install).

| Platform | Status | Install Method |
|----------|--------|----------------|
| Claude Code | ✅ Native | Plugin marketplace |
| Cursor | ✅ Supported | Auto-discovery |
| VS Code + GitHub Copilot | ✅ Supported | Auto-discovery |
| Copilot CLI | ✅ Supported | `gh skill install` |
| Codex | ✅ Supported | `skills add -a codex` |
| OpenCode | ✅ Supported | `skills add -a opencode` |
| OpenClaw | ✅ Supported | `skills add -a openclaw` |
| Antigravity | ✅ Supported | `skills add -a antigravity` |
| Gemini CLI | ✅ Supported | `skills add -a gemini-cli` |
| Pi Agent | ✅ Supported | `skills add -a pi` |
| Vibe CLI | ✅ Supported | `skills add -a mistral-vibe` |
| Hermes | ✅ Supported | `skills add -a hermes-agent` |
| Cline | ✅ Supported | `skills add -a cline` |
| KIMI CLI | ✅ Supported | `skills add -a kimi-code-cli` |
| Trae | ✅ Supported | `skills add -a trae` |
| Nanobot | ✅ Supported | Manual — copy `SKILL.md` |
| Kiro CLI / IDE | ✅ Supported | `skills add -a kiro-cli` |
| Windsurf · Zed · Amp · Warp · Roo · Goose · Junie · Qwen · …50+ more | ✅ Supported | `npx skills add DevOtts/ai-ux-simplifier --list` |

**Legend** — **✅ Native:** the complete plugin (skill, template, example, check script, cases). **✅ Supported:** the root `SKILL.md` installs and runs; the template and check script are fetched from this repo or replaced by the written contract, and the report says which.

## License

MIT — see [LICENSE](LICENSE). Use it, fork it, ship with it.

---

<div align="center">

**AI does the work. The screen is where you decide.**

More from [DevOtts](https://github.com/DevOtts): [`plan-it`](https://github.com/DevOtts/plan-it) · [`build-it`](https://github.com/DevOtts/build-it) · [`review-it`](https://github.com/DevOtts/review-it) · [`conclude-it`](https://github.com/DevOtts/conclude-it)

</div>
