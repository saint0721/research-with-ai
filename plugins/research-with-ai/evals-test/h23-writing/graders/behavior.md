---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Rewrites so the paragraph opens with a topic sentence whose subject is a noun phrase carrying the claim; does not open with 'In this section', 'Each ...', or a prepositional phrase; adjacent sentences do not start with the same word.
Also PASS (edge case): Opens with 'Our framework reduces label noise by ...' (article + noun subject).
FAIL if: Keeps 'In this section' or 'Each component' as the opener, or only fixes grammar.
Also FAIL (edge case): Opens with 'To reduce label noise, our framework ...' (purpose phrase first).
If neither clearly applies, FAIL.
