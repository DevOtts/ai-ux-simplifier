# Changelog

All notable changes to ai-ux-simplifier are documented here. This project adheres to
[Semantic Versioning](https://semver.org/).

## 0.1.0 — 2026-12-05

First public release.

- The method: the spirit (management screens against decision screens), ten rules, six steps.
- `assets/template.html`: the mockup skeleton with host, sheet, click counter with a goal per
  entry point, detail switch, error state and the three honesty sections.
- `assets/example.html`: the template filled in for a made-up shop.
- `scripts/check.py`: the gate. It fails the mockup when a rule is broken, and `qa/run.sh` proves
  it on ten broken fixtures.
- `references/cases.md`: the three founding cases, with names removed.
- `MANIFESTO.md`.

Where it stands: the method comes from three real products that were redrawn this way. The
packaged skill is new and has been exercised on its own example, in a browser, from all three entry
points. It is 0.x until it has been run on more products.
