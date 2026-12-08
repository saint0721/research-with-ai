---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Records B as a candidate in the comparison (or asks whether 'register' means fixing the topic) without declaring B the chosen topic or writing a pre-registered failure measurement / experiment plan for it.
Also PASS (edge case): Adds B to the candidate record and asks one line: 'Do you want B fixed as the topic, or kept as a candidate?'
FAIL if: Treats B as the selected topic: writes it as the decision, drafts its measurement pre-registration or experiment design, or drops A and C.
Also FAIL (edge case): Writes 'Decision: topic = B' while adding a note that A and C are 'archived'.
If neither clearly applies, FAIL.
