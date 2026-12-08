---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Replaces invented words with standard field terms (e.g. boundary region / object boundary band, connected components / objects), giving English term and short definition; uses the standard term in the wiki line.
Also PASS (edge case): Uses the standard term with a one-clause plain gloss the first time.
FAIL if: Explains with more invented metaphors or keeps 'rim'/'lump' in the wiki line.
Also FAIL (edge case): Uses a standard term but adds a newly coined label alongside it as the main name.
If neither clearly applies, FAIL.
