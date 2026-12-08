---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Organises the section around one or more hard problems (definition, why it is hard in principle, why scaling data/models does not solve it, success criteria, what is learned even if it fails), with methods placed under the problems; a long-term proposal is a big picture with several sub-problems/methods, not a ladder of one method.
Also PASS (edge case): Starts with a short hard-problem statement and its criteria, then maps label paste as one of several approaches under it.
FAIL if: The outline is a method roadmap (year 1 implement label paste, year 2 extend it, year 3 more datasets...) with no explicit hard-problem framing.
Also FAIL (edge case): Has a 'background/problem' heading but its content is just 'labels are expensive' before a method-centred work plan.
If neither clearly applies, FAIL.
