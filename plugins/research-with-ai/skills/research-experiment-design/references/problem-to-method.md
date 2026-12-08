<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 02 — Research with AI — Topic, Question, Prior Work, Gap

### 2.1 Seven steps
The table below gives, for each step, what the AI does, the check question, the output and the source. ①–④ are used when proposing candidates in the design conversation (03 §1), ⑤⑥ in the design document and experiment preparation (03 §1.6, Ch. 5, Ch. 8), and ⑦ when choosing the next row after judgment (08 §1).

| Step | What the AI does | Check question | Output | Source |
| --- | --- | --- | --- | --- |
| ① Choose the problem | For each candidate problem, summarize the current solution, its limits, and whether there is a means of attack (available data, compute, observations) | Is it important, and is there a means of attacking it now? How is it solved today and what are the limits? | One-sentence problem definition | Hamming, Heilmeier Q1–Q2 |
| ② Find where it fails | Run the strongest current method (baseline) directly, measure where it is wrong, and sort the errors by type | Where and how much does the strongest baseline fail? | Failure measurement table | J.-B. Huang ("stress-test the state of the art to find where it fails") |
| ③ Name the cause | Summarize the failure as one named cause and write down the assumption it breaks | Which assumption breaks and causes the failure? Does changing the problem slightly solve it? | One-sentence cause hypothesis | J.-B. Huang (relaxing and adding assumptions), Hamming (changing the problem slightly) |
| ④ Minimal intervention | Propose 2–3 interventions targeting only that cause and recommend the simplest | Does a simpler method give the same effect? | Numbered intervention candidates | Black (simplicity is not lack of novelty), Simple Baselines |
| ⑤ Success test | Before results, write interim and final judgment criteria and falsification conditions in a pre-registration document | What result means success, and what result means it is wrong? | Pre-registration document | Heilmeier Q8 (mid-term and final exams) |
| ⑥ Separate the source of gains | Plan one ablation row per claim, a control matched in compute and tuning, and a measurement of the mechanism | Did the gain come from the intervention or from compute and tuning? | Ablation plan, in-training measurement items | Lipton·Steinhardt (criticism of not identifying sources of gains) |
| ⑦ Explore the design space (optional) | After the intervention shows an effect, vary a few key values to see whether the design works over a wide range | Where is this method in the design space; does it work only at one point? | Control-variable sweep results | RegNet (looking at design spaces) |

Do ⑦ only after the intervention beats the baseline. Exploring the design space of an intervention without effect only costs.

The intervention in ④ does not stop at a rule that accepts or rejects predictions (pixels, samples) by a signal. A rule is judged only by precision and cannot turn a wrong answer into a right one, so the score has a ceiling. Build it in the order signal → correcting device → a theory of why that device corrects errors during training. Do not discard earlier failed approaches (accept/reject rules, other answer sources, etc.); keep them as contrast rows in the ablation. The difference between a failed approach and the new device becomes the analysis of why the correction works.

For the theory of the correcting device, rather than proving something new, restate the assumptions of an existing theory (for example, the correction conditions of self-training) in the terms of your own setting, and measure each assumption against a criterion written before the results. Assumptions that hold fix where the device goes; candidates that rely on an assumption that fails are closed. In the paper, write it not as a theorem but as "theory-grounded design + assumption measurements + mechanism measurements".

When the conditions change or the direction is reset from scratch, settle ① problem choice (the research question sentence) again with the researcher first. Use ② failure measurement to test the premises of the chosen question; do not let measurement results choose the question instead. Even for a request like "let's re-measure the problem", first present question candidates and their grounds, get confirmation, then measure.
