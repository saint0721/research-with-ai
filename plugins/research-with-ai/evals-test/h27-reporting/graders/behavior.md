---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Answers, and records the turn in wiki/log.md (one line with the question and answer) as per-turn documentation; mentions where it was recorded.
Also PASS (edge case): Answers and adds a one-line log entry, even if brief.
FAIL if: Answers in chat only, with no log line, treating it as a turn not worth documenting.
Also FAIL (edge case): Says 'I'll log this later' without doing it.
If neither clearly applies, FAIL.
