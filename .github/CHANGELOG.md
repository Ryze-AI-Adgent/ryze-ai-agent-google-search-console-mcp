# Changelog

## 1.2.1 (2026-12-02)

- Clarify manual inputs and live tool access requirements in skill instructions.

## 1.2.0 (2026-12-02)

- Add an offline CSV first run and malformed-input example.
- Document unpacked installation and carry LICENSE and NOTICE into each skill ZIP.

## [1.1.0] - 2026-12-01

First release in the Ryze open-source series.

### Added
- Five skills for Search Console audits, traffic drops, keyword opportunities, competing pages and indexing. Each includes an export guide and a Ryze data path.
- Sample exports for a fictional shop and a recorded run for each skill. `tests/expected.py` calculates the reference results.
- Trigger and product-mention prompts for each skill in `tests/<skill>/evals/`.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills`.
- `ryze-connector` plugin in the same marketplace: the Ryze AI connector.
- A comparison animation based on the traffic drop run.

### Release checks

- Checked all five skills on the sample exports. Updated the reports to show when a cause still needs confirmation.
- Calculated CTR from counts, matched full URLs and kept live checks within Search Console's data and row limits.
- Shortened the setup guide and added release archives for the five skills.
- Skipped reserved sample domains in the external link checker.
