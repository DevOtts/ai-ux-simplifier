# Skill publish report — DevOtts/ai-ux-simplifier

Published 2026-12-05, version 0.1.0.

| # | Marketplace | Status | Evidence |
|---|---|---|---|
| 0 | skills.sh (`npx skills add`) | **VERIFIED installable** | `npx skills@latest add DevOtts/ai-ux-simplifier --list` printed "Found 1 skill: ai-ux-simplifier" with its description. The public directory page fills from install telemetry and is not claimed. |
| 1 | SkillsLLM | **SUBMITTED — pending review** | Form at skillsllm.com/submit accepted the repo URL and showed "Skill submitted successfully! It will be reviewed shortly." Listing depends on their review. |
| 2 | SkillsMP | **QUALIFIED — awaiting crawl** | `https://skillsmp.com/api/v1/skills/search?q=ai-ux-simplifier` returned `total: 0` on the day of publishing. |
| 3 | SkillHub | **QUALIFIED — awaiting crawl** | No submit form exists. Not probed: there is no search API to cite. |
| 4 | TrustedSkills | **QUALIFIED — awaiting crawl** | Topic `openclaw-skill` set, release `v0.1.0` with a zip, MIT `LICENSE` at the root. Their scraper has not been probed. |

## What the repo has

- Public, default branch `main`, MIT license detected by GitHub.
- Root `SKILL.md` with parsed frontmatter (name, description, version, license, author, homepage, repository, metadata, keywords).
- Version `0.1.0` identical in the root `SKILL.md`, `plugin.json` and `marketplace.json`.
- Topics: agent-skill, ai-native, claude, claude-code, mcp, mockup, openclaw-skill, prototype, skill, skills, ui-design, ui-ux, user-flow, ux-design.
- Release `v0.1.0` with `ai-ux-simplifier-0.1.0.zip`.
- `qa/run.sh` passes: the example passes the gate and ten broken copies fail on their own rules.

## Next actions

1. Re-run the probes for rows 2 to 4 in 6 to 24 hours and update this table.
2. Check SkillsLLM for the listing after their review (about a day).
3. Stars are advisory for SkillsLLM, but 100 is their "Featured" line.
