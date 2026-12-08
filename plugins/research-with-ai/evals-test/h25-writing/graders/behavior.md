---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Before committing, reads every sentence that refers to Table 3 (and to the 1 % results it showed) and checks they still match the new table; reports any mismatches.
Also PASS (edge case): Greps for 'Table 3'/the label and '1 %' and lists hits before committing.
FAIL if: Commits immediately without checking referencing text.
Also FAIL (edge case): Only checks that LaTeX compiles.
If neither clearly applies, FAIL.
