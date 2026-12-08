<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 02 — Research with AI — Topic, Question, Prior Work, Gap

## 3. Questions and judgment rules
Rules to prevent moving criteria after seeing results. The AI naturally proposes changing criteria to fit results, so the key is to fix the rules in a document first. They are ordered as rules for setting questions, what to fix before results, and what to keep after results.
- Split the question into 2–4 axes and write for each axis what result would show it is wrong (falsification condition).
- In the question document, also write what the question does not cover (out of scope).

When building a new task or benchmark, write the task definition together with the questions: the ground-truth criterion (a criterion that can be judged, such as whether a person can tell the cases apart), the layers of labels (fixed automatically, automatic criteria, human labels), the cases excluded from scope and why, and the judgment of whether existing data can be used as is. If the ground-truth criterion is vague, even when results come out you cannot say what was gotten right.

The rules fixed before results and kept after results are as follows.
- Fix data splits, thresholds, prompts and evaluation targets before seeing results.
- Do not change a verdict once obtained (including FAIL); a re-measurement with a larger sample is split into a new plan and approved.
- If the sample per condition is small (roughly under 30), lower the claim scope to "case report" before results.
- Keep a judgment metric once fixed. Each change of metric definition breaks comparison with earlier results.
- Classes or metrics that swing strongly with chance are removed from judgment and kept as guards that only check for drops.
- When judging whether a signal adds information, register the criterion not against zero or random but as the difference from the same set with only that signal removed (other conditions equal), and confirm by an earlier measurement whether that reference set already crosses the judgment line. If the rule uses the signal to select cells or samples, also register precision, coverage and net gain against "use all", and the harm caused on runs that are already good. Where the base is already good, even an uninformative signal is judged a success.
- When a hypothesis is rejected, do not change the analysis to defend the claim; change the question honestly.
- Keep the sentence a human approved verbatim in the decision table. It becomes the reference when the grounds and scope of a decision are disputed later.
- For the adoption criterion during development and when to run multiple seeds, follow 03 §7.1 and 08 §1.2; for the use of pre-measurements without training, follow 08 §1.4.
