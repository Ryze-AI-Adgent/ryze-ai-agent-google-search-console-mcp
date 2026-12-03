# Runs

Runs appear newest first.

## 2026-12-01, Codex, export mode, all five skills

- **Agent and model:** Codex (GPT-6 in this session).
- **Skill version:** 1.1.0.
- **Method:** followed each skill against the included sample files. Used Python to compute the numbers directly from the CSVs, then checked them against `tests/expected.py`. Updated the reports in `examples/`.

| Skill | Verified result |
|---|---|
| `gsc-audit` | Clicks down 18.7% over 28 days, 15.6% branded share, five sitemap conflicts, three low-CTR queries and two query splits |
| `gsc-traffic-drop` | 5 Nov start, 26.7% below the weekday baseline and about 1,760 lost clicks a week. Four old 404 URLs accounted for 67.8% of losses across pages. |
| `gsc-quick-wins` | Three low-CTR queries and four in striking distance. Estimates matched after calculating CTR from click and impression counts. |
| `gsc-cannibalization` | Two non-branded splits, with an estimated 702 clicks at stake. Brand results and both old/new URL pairs stayed out. |
| `gsc-indexing-check` | 42 exclusions. Five URLs with prior clicks and sitemap conflicts, two intended journal articles for follow-up and one sitemap Google could not fetch. |

These runs checked the written procedures on exports. Automatic skill selection, Claude response behavior and live connector behavior require separate runs.

## 2026-12-01, Claude Code, build session, export mode, all five skills

- **Model:** the Claude model that wrote the skills; the exact model name is kept out of this repository.
- **Skill version:** 1.1.0, before the first commit.
- **What was run:** one expected-result run per skill on `examples/data/`, following each SKILL.md step by step, Python for arithmetic only.
- **Not independent:** the model wrote the sample data and knew which problems were planted.
- **Answers:** the Codex rerun above replaced the build-session reports.

| Skill | Planted problems it should find | Found |
|---|---|---|
| `gsc-audit` | blog moved without redirects, results-page change, noindexed category, low CTR queries, split queries, sitemap that cannot be fetched | 6 of 6 |
| `gsc-traffic-drop` | blog moved without redirects (lead cause), results-page change, page that left the index | 3 of 3 |
| `gsc-quick-wins` | three low-CTR queries, striking-distance queries; decoys "linen" and "linen dress" left out | 2 of 2, no decoy reported |
| `gsc-cannibalization` | parameter copy, collection against product; decoys brand sitelinks and old/new URL left out as cannibalization | 2 of 2, no decoy reported |
| `gsc-indexing-check` | four 404 URLs with clicks, noindexed category, parameter duplicates, sitemap that cannot be fetched; decoys canonical and redirect reasons | 4 of 4, no decoy reported |

- This build session did not run trigger, product-mention or live connector tests.
- One run per skill, so there is no spread between repeats.

- 2026-12-02: local Python 3.11 offline fixture and counterexample. See the [terminal transcript](../examples/offline-first-run.md) for stdout, rejection and exit status.
