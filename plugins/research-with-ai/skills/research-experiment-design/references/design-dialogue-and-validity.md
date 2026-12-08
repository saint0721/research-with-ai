<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 03 — Research with AI — Experiments and Model Development

## 0. Workflow
The chapters an experiment passes through from design to judgment, and each chapter's output.

| Order | Chapter | Output |
| --- | --- | --- |
| Design | 1 Design dialogue | Finalized design document, verbatim decisions |
| Review | 2 Scientific review, 3 Loss and equation review | Review section of the design document |
| Preparation | 4 Experiment environment, 5 Fairness | Fixed run environment, protocol settings |
| Implementation | 6 Writing code | Module files, tests |
| Execution | 7 Development and execution, 8 In-training measurement | Smoke results, training run, hand-drawn overview |
| Judgment | 08 Result judgment and evaluation data | Result document, one ladder-table row, next-row candidates |

## 1. Design dialogue
Model design is a dialogue: the researcher raises a topic, the AI finds what to borrow and candidates and recommends one, and the researcher asks, challenges, and chooses. No code or measurement starts before the design is finalized.

### 1.1 Flow of the dialogue
The design dialogue cycles through three stages: topic, questions, and choice. What the AI does at each stage is in the order below.
1. When the researcher raises a topic (a direction, problem, thing to borrow, or concern), the AI ① restates it in one sentence and checks it is right, ② checks the log and rejection list for whether the same direction is already closed and says so first, ③ finds usable parts in prior papers and code along with the original equations and standard values, and ④ gives 2–4 numbered candidates and one recommendation (1.3).
2. When the researcher asks and challenges, answer in plain words with examples, and record in the design document what the answer changed. If one question changes the design, restart from the candidates.
3. When the researcher chooses, record the decision verbatim (1.4) and move to borrow → code → smoke. After finalization, review scientific validity (§2) and loss/equations (§3) and report them in plain words.

### 1.2 Topics and aligning understanding
Before answering a topic, first check that the AI and the researcher mean the same thing. A design written while meanings diverge drifts off the research's axis, so the aligned meaning is kept for use in later sessions as well.
- Restate the topic in one sentence to check it, then answer according to its type. For borrowing, give the original equations, code, and values and where they go; for a problem, the measurement and candidate causes; for improvement, the missing standard techniques and the axes to change (loss, placement, strength); for a concern, the conditions under which the risk occurs and the safeguards; for an inference, the right and wrong parts, with evidence.
- When corrected that the proposals have drifted from the research's center, acknowledge why they drifted and return the design to the researcher's axis.
- If the researcher asks whether their concepts differ, the AI first states its own definition, aligns it, and rewrites the design. Explain a module's behavior as what happens from one input going in to coming out, and the stage it attaches to (input processing, intermediate representation, output), and record the aligned explanation in the topic page's "In plain words" section so later sessions use the same meaning.

### 1.3 How the AI proposes candidates
Candidates are given in the same frame so the researcher can lay them side by side and choose. For each candidate, first state what it changes and any fact that could block it, and give only one recommendation, with a reason.
- Build candidates from steps ②–④ of 02 §2 (measure the failure point → one cause hypothesis → the smallest intervention targeting only that cause), and give 2–4 of them, numbered.
- For each candidate, state the prior-work comparison, "does it improve with more resources?", expected gain, adoption chance, novelty role, and cost (time, memory). "Resources are idle" is not a reason for a candidate.
- For each candidate, first state in one line which target (ground truth, self-made answers, etc.) of which data (e.g., labelled data, unlabelled data) the module changes. When the data the research question targets and the data the candidate handles diverge, the researcher can hardly notice.
- Attach one line each giving the meaning of any newly coined word in a candidate and the reason a loss or target is set that way, and redefine abbreviations used earlier, including their size and source. Also state any fact in existing measurements that could block the candidate. Bringing up a blocking fact late forces a reversal of the chosen option.
- Recommend only one, with a reason. If it overlaps a direction already tried, say so first. Set detailed values to prior-work standard values and do not ask about them separately.
- Before stacking parts on a base or proposing a new module, write in a table the design invariants the base's official code keeps (which head learns what, and who makes the targets), and check by code line, for each added part, whether it keeps those invariants. This prevents re-presenting a device the base already has as a new contribution, or a part quietly breaking the base's principle.

### 1.4 Decisions and delegation
Follow the researcher's decision only within the scope chosen, and record it in the words chosen. What the AI does differs by the kind of decision (conditional, split, on hold, delegated, correction).
- Proceed with a conditional go-ahead (e.g., train if smoke succeeds) only within the condition; stop and report if the condition breaks.
- Split execution is not mixed into one row; split it into rows and run them. On hold, only explain.
- For a delegated decision, research the evidence and decide, and record that it was delegated and on what evidence.
- Apply a correction to the design immediately and record what was misunderstood.
- Record decisions verbatim in the log and in the design document's decision section, and do not record more broadly than what the researcher chose (07 §1).

### 1.5 Pre-design overview and constraints
Before design, the researcher draws the model's overview by hand. Follow one training step from input to loss, and at each place to be changed, write what it does now and its decision status (open/decided). The AI provides the list of places and explanations, and later dialogue uses these place names.

Put the constraints to keep (inputs not to use, banned techniques, fairness conditions) as a list at the top of the design document, and repeat it in every design document. In long dialogues the AI re-proposes banned techniques.

### 1.6 Design document template
A design document has all the sections below, and an analysis without training also gets a short design document first.

- A new module or row always gets a design document (SDD) first, before it goes into code, and goes to code only after the researcher has read it. A candidate table in a consultation or survey answer, or equations in a dialogue, is not a design document. Write the design document so that from it alone the researcher knows what is changed, why, and how, where it goes in the code, and how to read what comes out: the whole template below + the gradient path (which loss goes to which parameters) + code location and switch + same-result check and smoke gate + the difference from past failed rows. A thin design document raises the same questions again at code and result interpretation.

| Section | Contents |
| --- | --- |
| Problem and goal | The measured failure and what this design aims to reduce |
| What is borrowed | Parts taken from prior papers and code, original equations and standard values. Show the researcher in one table the points set differently from the official code and equations (loss, weight, direction, input augmentation, threshold), and for each item get and record a decision of keep or change and how the paper states it. If an accidental porting choice hardens, it gets confused with official reproduction and breaks comparison fairness |
| Equations | The equations that fit on one page and the meaning of each symbol (explained separately to the researcher in plain words) |
| Controls and tables | Hypothesis written before results, rows to compare, compute-matched controls, the control variable that tests the mechanism, the shape of the ablation table |
| Benefit and role | Expected margin, adoption chance, novelty role in the paper |
| Researcher questions | Verbatim questions and answers, and what they changed |
| Decision | What was decided and by whom; for delegated decisions, the evidence |
| Premise measurement results (at the top) | Run the measurements without training that the design relies on before the SDD, and put the pre-results criteria, result table, and judgment at the very top of the document |
| What to do right after passing | What continues without asking once the review passes (code, tests, sameness check, smoke criteria, training rows, seeds, GPU placement, judgment rule, automatic scoring and analysis) |

- Write the SDD after running the premise measurements first, with their results at the top. At the end, write what to do right after the review passes (the whole run flow), so that after passing it proceeds without asking the researcher again. An SDD written without measurement is discarded whole when a premise dies, and without the after-passing steps there is one more turn between review and execution.
- Even a draft has the whole template and the review sections (§2 scientific review, 3.1 choosing the loss, 3.2 loss table, the new mechanism metrics in §8) from the start. For a small row (one base technique, say), do not delete sections that do not apply; write "not applicable" and why. A shortened draft misses the problems the missing sections would show (for example, the base and the intervention changing together relative to the previous row, so the variables are not separated).
- Before registering a premise measurement, first compute the score ceiling from the records alone: the share of errors the new device can reach (e.g. the cells among confident wrong answers on the target that the device touches) × the gain if all those cells were fixed. If the ceiling falls short of the adoption threshold (e.g. +0.5 on the target metric), close it without measuring. If candidates are closed three times for the same reason, write that "common wall" in one line, and make the next candidate answer first how it gets over the wall. Measuring premises without a ceiling produces a string of measurements that hit the same wall (in one study, close to ten premise measurements were closed for the same reason, and the last was closed without measurement by a two-minute calculation).
- Even when a measurement or check without training was registered as one section inside another design document, write one result document per measurement when it finishes (what is looked at and why, in plain words; pre-results criteria; result table; reading and next). Ending it with one line in the progress log makes the researcher ask again what was measured.
- Analyses and re-aggregations without training also get a short design document first: purpose, inputs (existing files used), metrics and how intervals are computed, gates fixed before results (how each outcome will be read), and what will not change. Write the result document in the order gate passed or not → result table → reading for the researcher → next move.

## 2. Scientific validity review
Once the design is finalized and before writing code, discuss separately "is this design scientifically sound?". Even with correct equations, if hypothesis and measurement are misaligned the result cannot be interpreted. The items below are independent checks; record any that are hit in the design document's review section.

- **Hypothesis–intervention link**: Check that the intervention touches only the hypothesized cause. If it also touches other causes, the result cannot tell what had the effect.
- **Premise check**: Write down the premises the design relies on (e.g., "the model playing the answer role gets this case right", "this signal carries information"), and check first, after finalization, the premises that can be checked without training.
- **Target–device conflict**: Check whether the hard region to be fixed overlaps the region the device filters out. A filtering device cannot fix errors in the region it filters out.
- **Confirmation bias**: For designs that use the model's own predictions as targets, check for paths by which wrong predictions harden. If there are any, add safeguards (a slowly following answer model, excluding uncertain cases, supervision with human-made answers).
- **Falsifiability**: Write down which result would mean the hypothesis is wrong. If the hypothesis survives any result, it is not an experiment.
- **Sufficiency of controls**: Check that there is a control matched in compute and training time, and a diagnostic that measures the mechanism directly.
- **Blocking shortcuts**: Check whether the task can be solved without the key input. Design the task so that a model without the key input performs at chance, and use that result as evidence that the task really needs the key input.
- **Discriminability**: Include only cases where the simple method actually fails. If cases solvable by the simple method are mixed in, the difference between methods is buried.
- **Variable isolation**: Make compared pairs differ only in the one factor of interest. If other factors change too, what had the effect cannot be separated.
- **Human-level check**: Measure accuracy and agreement of two or more humans, to decide whether the task is solvable by humans and where to place the model's results when reading them.

## 3. Loss and equation review
The researcher does not solve losses and equations directly; they are settled through questions and plain explanations. The AI does the equation work and review; the researcher hears the results in words and numerical examples and judges.
- Ask about unclear words (a term, what an operation does, what unit a loss matches on) as they are, and the AI answers with numerical examples. E.g., "If cat is 0.70, dog 0.25, other 0.05, the prediction is cat, and dog 0.25 is the remaining second-place probability." Record the aligned explanation as in 1.2.

### 3.1 Order for choosing a loss
State the purpose in words, lay the candidates out beyond the usual families and compare them with evidence; the final choice is the researcher's.
1. **State the purpose in words.** Write in one sentence what the loss should make match what.
2. **Lay out candidates by family.** Show not just the common three (KL, MSE, JS) but other families achieving the same purpose (contrastive, noise-robust losses, etc.), and explain each one's property in one plain line. E.g., "KL follows strongly even when the target is wrong", "Huber pulls less hard when the difference is large".
3. **Check whether there is something better.** Find papers comparing losses head-to-head under the same conditions and show the numbers. Another AI's consultation is evidence, not a decision.
4. **The AI recommends one and attaches one comparison row; the researcher chooses.**
5. **When asked about expectations**, estimate with evidence, and correct the estimate if the evidence is weak.

### 3.2 What the AI checks on the researcher's behalf
The AI does the equation review and records the results in the design document as plain answers to the questions below.

| Check | Form given to the researcher |
| --- | --- |
| When the target is wrong | "How strongly does the learning side follow when the answer side is wrong?" |
| Collapsing solution | "Is there a trap where making all outputs or representations identical gives zero loss, and what prevents it?" |
| Averaging trap | A loss that matches only the average treats, when the target is [A 0.6, B 0.4], a prediction split into "some confident A, some confident B" as zero loss → sharpen the target or also match individual predictions |
| Where the signal reaches | "Up to which layer does this loss affect the model, and does another loss already reach it by the same path?" |
| Magnitude | "Is the initial loss value of similar size to existing losses, or so large that it takes over training?" |
| Unknowns | "The equations cannot tell the size of the gain. Only training can confirm it." |
- Keep the equations themselves in the design document and unit tests (comparing hand calculations with code output); discuss with the researcher in the words of this table.
