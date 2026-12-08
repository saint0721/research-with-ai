<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 02 — Research with AI — Topic, Question, Prior Work, Gap

## 4. Surveying prior work
How to widen the scope of prior work, how to check and record what was read, and how to state the differences. §4.1 covers what to look for, §4.2 how deeply to check and record what was found, and §4.3 how to state the remaining differences.

### 4.1 Widening the scope
The lines for widening the scope are below; each applies independently of the others.
- **Coverage table**: split the idea into 3–5 elements and mark covered, partial or absent in a `paper × element` table. Looking at prior work per element allows judgments such as "absent as a whole, but every part exists".
- **Saturation/gap map**: group methods of the last 3–4 years into mechanism families and mark each family saturated, sparse or no prior work. Rank gap candidates also by how well they fit your own measurements. A phenomenon that no one treats as a problem, once confirmed by measurement, is the strongest gap candidate.
- **Limits stated by prior work**: collect what recent papers themselves state as limitations, and pick those still open in your setting.
- **Target-venue comparison**: read papers in the same field from the target venue in full and organize them in the same frame `problem / method / network / data / comparisons / reported margin / experiment setup`. This reveals the experiment setup and comparison practice the venue expects (e.g. whether seed repeats and spread are reported).
- **Source of large gains**: check what methods with large gains gained from, and whether that means is within your study's constraints. If large gains come mostly from means outside the constraints, write that down and leave the decision to the researcher.
- **Threatening papers**: collect papers with results unfavorable to your idea separately, and plan experiments that test them head-on. Once the claim is set, write in the survey document in advance a list to search again just before submission (new versions of the threatening papers, acceptance lists of related conferences, open-review sites, new postings of the last few weeks and the search terms for them), and search again by that list before submitting.
- **Practice survey**: "how do other papers do it" is run as a separate survey checked against full texts, and used as grounds for experiment design decisions.
- **Principle and parts survey**: separately from the novelty check ("does it already exist?"), before assembling a method survey "what was built and how, why it works, and where it fails" along three lines: theory (the conditions under which the mechanism holds), a parts map (a `paper × part` table), and failures and limits (failure reports for the same parts). Gather the three on one page and propose assembly candidates.

### 4.2 Checking and recording
Match every paper's title, first author, year and venue on the original page. Bibliographies made by AI can be plausibly wrong. So check not only the bibliography but also the content and code against the original, and record how deeply each was checked.
- Mark the reading depth for each item (full text, abstract, search summary, title), and keep a list of items to re-check in full text before writing the manuscript. For items whose full text could not be accessed (e.g. bot blocking), note that fact and the reading depth in the table.
- Do the broad first-pass survey with a low-cost model, and re-check key references by DOI and original text.
- Use only bibliographic data (title, authors, year, venue) looked up in code by DOI or arXiv id. Accumulate the reading depth and judgments in the project wiki's paper ledger, separating the researcher's judgments from AI judgments (01 §5.5).
- In the survey document, record the search terms, where you searched and the search date. When searching again later, this separates what is new.
- Keep survey results as one card per topic, with a header table (purpose, scope, claimable, not claimable), the level of checking (full text, abstract, search, existing), numbered sources, and an `estimated` marker on gap judgments. The leader does the survey directly from the ledger, result documents and search, and delegates to a subagent only when the scope is wide.
- Put a sentence forbidding personal information into survey agent instructions (05 §5).
- When receiving candidates from survey or consultation agents, put into the instructions the locations not only of current records but also of archived old ledgers and decision documents, so they find old measurements of the same premise, and search those records once before passing on the candidates received. Mark a candidate that hits as "premise needs re-checking", not "blocked", since an old measurement does not carry over as is when the base differs. This prevents re-measuring as new the same premise under a different name.

Judge the closest prior work used for pre-emption and novelty judgments only after reading the full text (method section and experimental setup). Put "for the closest prior work, open the full text, read the method section and record which sections you read" into research-agent instructions; mark judgments made at abstract level as provisional and re-judge after reading the full text. Record what was read in the full text (sections read, mechanism, relevant numbers, what it means for our candidate) per paper in the prior-work document, and have agents write that document too.

When using or porting prior work as grounds, compare not only the paper's description but also the code.
- Before using a prior method's mechanism as grounds, check in the public code that it actually works that way. A schedule or device described in a paper sometimes does not actually work because of how the code processes it, and judgments that trusted only the description must be corrected.
- When comparing code or equations, use the original repository and the paper's equations, not a copy modified by someone else. Judging "matches" against a modified copy can make the ported technique fail entirely in training.
- When using another study's training settings (epochs, batch, selection criterion) as grounds for comparison, check the units in the code (e.g. what one epoch is a pass over) and convert to a common unit such as total steps or samples seen before stating them. Numbers with the same name can differ several-fold in actual size.

### 4.3 Stating the differences
Rules for where to place the difference when prior work uses the same ingredient or appeared at the same time, and how to state it in the related work.
- If prior work already uses the same ingredient, move the difference from "whether it is used" to "how it is used".
- Document prior work that will not be claimed as novelty in a separate list. Use it as is in the related-work section and in review responses.
- Classify work first made public after a reference date (e.g. some months before submission) separately as concurrent work, and say so in the related work. Do not contest novelty against it by the same standard as earlier prior work.

## 5. Gaps and novelty
How to decide what to claim as the contribution, where to aim, and how to prepare for failure. The criterion is "does it explain and reduce a measured failure" rather than "is it absent from prior work". §5.1 covers judging the contribution, §5.2 choosing the target, and §5.3 comparison and fallback on failure.

### 5.1 Judging novelty
Judge each module as "new mechanism / new combination of known parts / not claimable", and write the single most defensible claim sentence together with the control experiments that claim needs. If every part has prior work, claim not the novelty of parts but a combination such as "using the same principle consistently in several places against one measured failure". Update the judgment after reading unverified full texts.
- First check whether the direction is closed (00 principle 4), and when citing the grounds for a closure, also note the conditions under which the result was measured.
- Build the contribution on a failure confirmed by measurement, not on a technique. Making a specific technique the topic turns it into a technique-comparison paper. When the AI drifts toward a specific technique, bring it back to the axis of the design.
- Keep growing the methodological contribution regardless of venue level. Do not stop at narrow novelty plus experiments.
- Include in the experiment design a measurement of whether the claimed mechanism actually occurs.
- If prior work substantially overlapping the formalized claim (Ch. 1) appears, return to the formalization step of Ch. 1, restate it as a non-overlapping claim, and run the loop of surveying prior work again. Whether to abandon that direction or keep the lineage and claim only the difference is decided by the researcher; the AI stops at showing the overlap and the remaining difference in a table.
- Re-judge each contribution after some time, against the full text, as keep, soften wording or withdraw. It is normal for claims to shrink and harden through review; reducing the claim to a simple method and an honest benchmark is rewarded with reproducible results.

When the researcher chooses assembly-style novelty, build the method as linear research that stacks borrowed parts one row at a time. Each part may come from other studies or other fields (medical imaging, video, point clouds, etc.), and for each part write down which measured problem it was borrowed to target. Novelty rests not on any single part but on the problem → part mapping and the combination. Prior work on a part, or its earlier closure on a different base, is no reason to drop it from the assembly candidates. Record the closure with its conditions in the design document, though, and measure again on the current base.

### 5.2 Choosing the target
Choose the target not where errors are many, but in the share where errors concentrate, a signal to fix them exists, and a method can recover them. The rules below confirm those three conditions by measurement.
- First measure where errors actually concentrate, then choose the target. A target chosen by intuition often has errors concentrated in it but no signal to fix them, so check both concentration and signal.
- Choose the target by the "recoverable share" rather than the absolute amount of error. The error that shrinks when labels increase is the share a method can recover; error that does not shrink with more labels is likely a limit of the input information.
- Split wrong cases into "right under other conditions (hard)" and "wrong under every condition (unknown)". Many hard cases point to better use of what is there; many unknown cases point to growing the information or representation.
- For the problem statement, first reproduce by measurement the problem statements of your own earlier paper and the comparison papers, and develop from what holds.

Before designing a part around a phenomenon attributed to "too few labels", first measure, on a model trained with the same recipe on many labels (all of them if possible), whether the phenomenon disappears and what the error shrank through. If it is the same with many labels, the phenomenon is not a defect of label scarcity, and the part should target what actually changes when labels are many.

Set the target as a property of the data or model (boundaries, object size, context dependence, confident errors, etc.), and use the most-confused class pair only as an example. A module and judgment tuned to one pair mix in shares that cannot be measured, such as label ambiguity, shifting between pairs, and single-seed noise.

Write the research question in the terms of the problems and improvement methods set by the base method's lineage (the base paper and the papers that followed it). Show by measurement the share the lineage leaves, and pick as the target the part of it that can be fixed in principle. A question built on a privately defined error taxonomy is hard for reviewers to place, and its comparison tables drift outside the lineage.

### 5.3 Comparison and fallback
Fix the comparison conditions against the baseline and the fallback on failure before seeing results, and keep them in a document.
- Match resources (number of labels, compute budget) with the baseline, but not each method's own devices. Document how they were matched and what was checked.
- When surveying prior work, also note whether public code and weights exist, and from that make a list of baseline candidates that can be rerun under our protocol. Prior work without code is kept separately as comparisons that only cite numbers.
- Write down in advance what will be submitted if the new method fails. With a fallback fixed, the pressure to move criteria after a failure decreases.

# From 01 — Research with AI — Tools and Rules

### 5.5 Paper ledger and reading log
How to accumulate judgments on the papers you read in the wiki. A summary of a paper's content can be regenerated at any time from the original and an AI, but the judgments made by setting a paper against this study (relation, difference, what we will not claim, reading depth) are lost unless recorded, so only those judgments are kept. The tool used to read papers (such as an AI paper reader) is not the record of those judgments; the project wiki is.

| Layer | File (example) | Content | How it is written |
| --- | --- | --- | --- |
| Source | `docs/lit/reading-log.md` | Reading date, paper, the researcher's own words | Append only |
| Source | `docs/lit/*-lit.md` | AI survey documents | New documents only |
| Wiki | `docs/wiki/papers.md` | One row per paper with the current judgment | Overwritten |
| Wiki | `docs/wiki/papers/<key>.md` | Deep record of closest and threatening papers | Overwritten |

- The ledger columns are paper, year and venue, DOI or arXiv, reading depth (full text, abstract, summary), relation (base, comparison, threat, component, background), closest, how we differ, place in the manuscript, bib key, judged by (researcher or AI), and source. Keep cells short; put explanations under the table or on the paper page.
- Papers read by the researcher and papers read by an AI go in one table, separated by the judged-by column. Rows filled only from AI surveys start as `AI` and become `researcher` once the researcher reads the paper and states or confirms a judgment.
- When the researcher reports a judgment after reading, reflect it in the same turn: the researcher's words into the reading log → fix the bibliography by looking up the DOI or arXiv id in code (use only looked-up values) → add the bib entry → update the ledger row → tell the researcher where it differs from the judgment in an AI survey document.
- When a new AI survey document appears, add its papers to the ledger as `AI` rows in the same turn. Putting the ledger column format into the survey agent's brief reduces the copying.
- Paper pages exist only for the closest prior work and threatening papers: sections read, mechanism, relevant numbers, the difference sentence, and the reviewer response. For other papers one ledger row is enough.
- When a judgment changes, overwrite the ledger row; the earlier judgment remains as one line in the reading log and in the ledger's superseded-judgments section.
- Draft the related-work section by grouping the ledger by relation. Ask the researcher before a row judged by `AI` enters the manuscript, and write no novelty sentence against a closest prior work until the researcher has read its method section (02 §4.2).
- Keep one ledger per project. When the same paper actually appears in two projects' ledgers, move its bibliography and mechanism to the shared reference wiki in the notes repository and keep the relation in each project's ledger.
- The ledger is a cumulative table, so the 150-line limit for topic pages does not apply; split it into sections by relation so it stays easy to search.
