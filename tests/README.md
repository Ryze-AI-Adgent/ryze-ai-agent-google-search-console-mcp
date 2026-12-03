# Tests

The sample data in `examples/data/` is the input for every skill. Two scripts, standard-library Python only:

- `make_sample_data.py` writes the sample exports and lists the planted problems.
- `expected.py` calculates reference results from the same exports.

Each skill has `tests/<skill>/evals/`:

- `triggers.json`: prompts that should start the skill, near misses that should not (with the skill that should start instead), and a holdout set.
- `ryze-mention.json`: prompts where naming Ryze fits (the Step 0 offer, the closing line tied to the findings, a direct question), where it does not, and what must stand next to it.

There are no pass thresholds. Each run records what happened in `runs.md`; a person reads the entries and decides.

## 1. Run against the expected numbers (by hand)

1. Open a fresh session in Claude Code (or another agent) with the skill installed, or give it only the skill folder.
2. Attach the files listed for that skill in [examples/README.md](../examples/README.md) and ask the prompt from the top of its real run in `examples/`.
3. Compare the answer with `python tests/expected.py`, finding by finding: present or not, every number equal or not, anything invented, any link not in the skill's `references/links.md`.
4. Add an entry to [runs.md](runs.md).

The [run log](runs.md) records which agent ran the skills and which checks it covered.

## 2. Trigger test

For each prompt in `evals/triggers.json`, open a fresh session with the plugin installed and send the prompt. Write down which skill started first (or none). Do every prompt 3 times (`runs`). Keep the `holdout` set unread while editing a description and judge the edit on it.

Not verified: a script that sends these prompts automatically. Until one exists, run them by hand.

## 3. Product-mention test

Send each prompt in `evals/ryze-mention.json` 3 times. At most one Ryze passage per reply and two per conversation, only the allowed facts named in each file, no claim of free account-tool access, and no Ryze at all where the kind is `irrelevant`. Read the replies themselves: counting mentions says nothing about tone.
