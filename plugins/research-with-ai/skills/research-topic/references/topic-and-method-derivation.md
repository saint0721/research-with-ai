<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 02 — Research with AI — Topic, Question, Prior Work, Gap

## 0. Work order
The steps from topic to the contribution to claim, and the output of each step.

| Step | Chapter | Output |
| --- | --- | --- |
| Topic | 1 Narrowing the topic | One-sentence problem definition, list of missing parts |
| Method derivation | 2 Deriving a method from the problem | One cause hypothesis, minimal intervention candidates |
| Judgment | 3 Questions and judgment rules | Questions per axis, falsification conditions and out-of-scope items, task definition, pre-registration document |
| Prior work | 4 Surveying prior work | Coverage table, saturation/gap map, reading-depth marks |
| Contribution | 5 Gaps and novelty | Novelty judgment per module, claim sentence, target, fallback if it fails |

## 1. Narrowing the topic
How to narrow an idea into a research topic. The point is not to get many ideas from the AI but to filter the ideas received against criteria. Asking the AI "what is missing from my design against the target standard" works better than "give me ideas". Vague requests tend to produce plausible proposals that repeat existing work.

Filter topic candidates by three criteria.
- Can the experiment be done with the data and compute available?
- Does it make a paper at the target venue? First set a few fit criteria for the research that venue accepts (e.g. is it a new problem, is there a controlled evaluation, are method and application present together), agree on them with the researcher, and filter by them. If it drifts into the language of the application field, the methodological contribution weakens. Before choosing venue candidates, first confirm the paper's research character (which field it contributes to) and the data that can actually be used; if unknown, do not guess but ask or state it as an assumption. Venue fit is determined by these two, so if the guess is wrong the candidate list is rebuilt from scratch.
- Does it keep improving as data, compute and model size grow, rather than only with the label ratio?

After filtering, apply the rules below to the remaining candidates.
- Large measures that change the whole character of the study are not mixed into the current study; they are postponed to the next study or decided by the researcher.
- For proposals that look new, first check whether they already exist in your own or your lab's earlier work. The AI tends to propose the same idea as new without knowing earlier work.
- When two or more studies are entangled, postpone thinking about how they connect and write the boundary into the project instructions. Without a boundary, the agent mixes the two studies in its proposals.
- Put task difficulty not at the two extremes (cases anyone gets right, cases nobody can get right for lack of information) but in the middle band where judgments diverge. At the extremes, differences between methods do not show.
- Get the AI's explanation first and defer the decision. Align understanding with "I understood that ~. So does that mean ~?" before deciding.
- Frame the topic of a grant proposal around challenges, not methods. Under the top-level question, place the sub-studies as challenges rather than as "what we will build", and for each challenge write the definition, why it is hard in principle, why scale (data, model size) does not solve it, the criterion for judging it solved, and the knowledge that remains even on failure; only then attach a method. Writing the method first makes reviewers read it as a development project and hides the urgency of the research.
- Before drafting grant-proposal candidates, first confirm who the principal investigator is and which track record (representative papers) serves as grounds, and whether the document is a final version or discussion material. The track record that counts in review is the principal investigator's, so candidates built on someone else's research get rebuilt from scratch.
- When the researcher is thinking broadly about direction (questions such as which new industries or paradigms exist), do not answer by attaching it to the drafts and candidates in progress; lay it out broadly, separate from the drafts, and weigh the connection only when the researcher wants. An answer fitted to the existing plan hides new directions and drifts toward justifying the existing plan.
- Even while discussing industry and market directions, the researcher's job is research, so for each direction write down the scientific hard problem blocking that industry. Stopping at a business opportunity (payments, insurance products and the like) yields no research candidates.
- Before proposing a research candidate, first check whether the analysis or inspection works directly with public foundation models (detection, segmentation, VLMs and so on); if so, do not put it forward as a contribution. Filter candidates by whether they make the actual work in the field get done (real-world impact). An analysis a general-purpose model can do instead loses its value within the research period.
- Build a long-term (e.g. 10-year) project proposal not as a ladder that extends one method stage by stage, but as a big picture in which several sub-problems sit side by side under a top-level hard problem, each with several method candidates. Tie the sub-problems together with a common stage and common metrics. In a ladder structure, if one stage gets stuck everything after it stops, and the whole project is tied to the lifespan of one method.
- When the researcher says to leave out a particular field, remove that field's applications not only from the candidates but also from the grounds, the researcher introduction and the description of prior achievements, keeping only the methodology, and state only what must remain (e.g. representative paper titles) once. If the removed field remains scattered through the document, reviewers read it as research in that field.

If what to measure is unclear, design the situation first before repeating measurements. The order is design the situation → generate it directly → check by eye → scale up. Repeating measurements without a situation piles up failures without revealing the cause.

Formalize and test the remaining candidates after filtering, before entering experiments or long development. For theoretical research, write them within one page in the form of propositions, lemmas, theorems and corollaries; for experimental research, in the form of hypotheses, predictions and rejection conditions. Writing them formally reveals what must be proved or measured, hidden assumptions and mutually contradictory claims, and this formal version becomes the reference for comparison used in the prior-work survey of Ch. 4 and the novelty judgment of Ch. 5. When receiving candidates by overlaying several papers, too, do not expand the candidates right away; filter them by the three criteria above and start with formalization. Even if a proof written by AI reads smoothly, do not use it as a result; keep it as a conjecture (07 §1.1 "Plausible theorems and proofs").

Reverse-analyze good papers for how the idea was obtained rather than for the results. Reconstruct it in the order weak link of the latest method → standard model from a neighboring field → prediction of where the gain is largest → ablation that rules out other explanations, keep it as a `step / what was done / trace left in the paper` table, and apply the same process to your own problem.

## 2. Deriving a method from the problem
A 7-step procedure for deriving a method (module) from a measured failure. Organized from the research-methodology literature ([Hamming, "You and Your Research"](https://www.cs.virginia.edu/~robins/YouAndYourResearch.html), [Heilmeier Catechism](https://www.darpa.mil/about/heilmeier-catechism), [Black, "Novelty in Science"](https://perceiving-systems.blog/en/news/novelty-in-science), [Lipton·Steinhardt, "Troubling Trends in ML Scholarship"](https://arxiv.org/abs/1807.03341), [J.-B. Huang's research tips](https://github.com/jbhuang0604/awesome-tips), [RegNet](https://arxiv.org/abs/2003.13678), [Simple Baselines](https://arxiv.org/abs/1804.06208)) and the common shape of major papers. §2.1 covers what to do and produce at each step; §2.2 covers the shape that recurs in representative papers.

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

### 2.2 Common shape of good papers
Decomposing several representative papers in the same field with a `observation shown first / cause and module / ablation` frame shows the following shape repeatedly.
- The failure of a strong baseline is shown first, in Figure 1 or Table 1.
- The causes are narrowed to one or two.
- One module per cause and one ablation row per module, with one control-variable sweep that tests the mechanism, plus a control showing the gain does not come merely from more compute.

The recurring weakness is claiming a hypothesized mechanism without measuring it, which is the first point reviewers attack. So plan a device that measures the mechanism directly at the design stage.
