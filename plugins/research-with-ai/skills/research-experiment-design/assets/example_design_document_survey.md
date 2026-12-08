# Design document: C1 personalised reminder in an online survey

Illustrative example only (survey experiment): invitees are randomly assigned to reminder conditions; the outcome measure is the completion rate at day 14; replicates are three independent invitation batches; the pilot is a dry run with 60 invitees. All numbers are invented to show the format.

- Status: read by researcher
- Date: 2026-04-10
- Consecutive blocked candidates: 0

## 0. Premise measurement results
- Passing makes it worth trying (necessary condition); whether it solves the problem is known only from the full run; on failure this option is dropped.
- Reachable error share: 0.30 (invitees who opened the invitation but did not complete, from the previous wave's records)
- Gain if all fixed: 20 (completion-rate points if all of them completed)
- Ceiling: 6
- Adoption threshold: 2
- Ceiling decision: measure
- Criteria fixed on: 2026-04-03
- Result table: in the previous wave, 41 % of openers who did not complete gave "forgot" or "no time" as the reason in the follow-up item; per-age-group share 33 % to 48 %; the reasons item was answered by 62 % of non-completers.
- Judgment: present (qualifies for a full run only)

## 1. Constraints to keep
- No incentives beyond the approved amount; no more than two reminders; wording approved by the ethics board.
- Allocation by the pre-generated random list only.

## 2. Research question and problem
- Research question: Does a reminder that names the respondent's unfinished section raise completion among invitees who started the survey?
- Confirmed by researcher: 2026-04-02, "yes, the question is the drop-out after starting"
- Measured failure: in the previous wave 30 % of invitees opened the survey and did not complete it.
- Goal: raise completion among those who started, without lowering answer quality.

## 3. Candidates and decision
1. Personalised reminder naming the unfinished section: changes the reminder text for invitees who started; no blocking measurement; not a closed direction; expected gain about +3 points (estimate from prior reminder studies); medium adoption chance; main condition; cost negligible.
2. Shorter questionnaire: changes the instrument for all invitees; blocked because it changes the outcome measure itself.
3. Higher incentive: changes the reward for all invitees; blocked by the approved-amount constraint.
- Recommendation: candidate 1, because it targets only the measured drop-out and keeps the instrument fixed.

## 4. What is borrowed
- Reminder timing (day 3 and day 7) from the standard tailored-design schedule.

| Item | Original | Ours | Keep or change | How the paper states it |
| --- | --- | --- | --- | --- |
| Reminder days | 3 and 7 | 3 and 7 | keep | "standard schedule" |
| Wording | generic | names the unfinished section | change | the intervention |

## 5. Equations or mechanism
- Mechanism: naming the unfinished section lowers the perceived remaining effort, so more starters return.

## 6. Mechanism path
- Reminder text -> return to the survey link -> completion; logged as link clicks after each reminder.

## 7. Implementation and switch
- Survey platform reminder template with a variable for the unfinished section; switch `reminder.personalised`; with the switch off the generic text is sent unchanged.

## 8. Hypothesis and rejection condition
- Hypothesis: the personalised reminder raises completion at day 14 among starters.
- Rejection condition: the completion difference lies within reference mean ± run-to-run variability, or return clicks after reminders do not rise.

## 9. Conditions to compare

| Condition | Change | Factors changed | Replicates |
| --- | --- | --- | --- |
| C0 | reference condition (generic reminder) | none | batches A,B,C |
| C1 | personalised reminder | reminder wording | batches A,B,C |

## 10. Matched conditions and resources

| Key | Value | Matched |
| --- | --- | --- |
| Base population and instrument | same sampling frame, same questionnaire | yes |
| Split or allocation | random list, 1:1 per batch | yes |
| Unit size | 400 invitees per condition per batch | yes |
| Total budget | two reminders over 14 days | yes |
| Evaluation and outcome measure | completion rate at day 14, same coding rules | yes |
| Replicates | batches A,B,C | yes |

- Not matched: reminder wording (the intervention); personalised reminders take about 2 hours more set-up, recorded.
- Budget: two reminders, measured from the pilot's set-up and send log of the new condition
- Lower bound: 31.0 (no reminder, previous wave)
- Reference condition: 38.0 (generic reminders)
- Upper bound: 52.0 (phone follow-up, best attainable in the previous wave)
- Run-to-run variability: 1.5 (spread of the generic condition across three batches)

## 11. Reproducibility
- Protocol version: protocol v1.2, registered 2026-04-05
- Environment or materials record: survey platform version and reminder templates exported
- Data or sample manifest: invitee list with identifiers and batch labels, hashed
- Configuration: platform settings export; no default reminder settings left unset
- Randomization: allocation list from a recorded seed, generated before invitations
- Reference runs: 3 batches, 38.0 ± 1.5

## 12. Judging rule
- Rule: adopt C1 if mean completion across batches exceeds C0 by more than the run-to-run variability (1.5) on the same batches.
- Fixed on: 2026-04-05
- Results first seen: none

## 13. Benefit and role
- Expected margin about +3 points (estimate), medium adoption chance, main finding of the methods note.

## 14. Scientific validity review
- Variable isolation: C1 differs from C0 only in wording. Shortcuts: completion could rise by skipping items, so item non-response is checked as a quality measure.
- Discriminability: only starters receive reminders, so non-starters do not dilute the difference.

## 15. Measurement and loss review
- Completion is coded by the platform's completion flag with the same rule in both conditions; no loss is involved (not computational).

## 16. Same-result check and pilot gate
- With the switch off the platform sends the generic text byte for byte; pilot: 60 invitees, both templates delivered, variables filled, no send errors.

## 17. Difference from past failed conditions
- A previous reminder-timing change (day 2 and day 5) showed no gain in one batch; this condition keeps the timing and changes only the wording.

## 18. Researcher questions
- "What if someone has two unfinished sections?" -> name the first one; recorded in the template.

## 19. Decision
- 2026-04-10, researcher: "go with candidate 1, start batches if the pilot passes."

## 20. What to do right after passing
- Run the pilot, then send batches A, B and C with the pre-generated allocation, export completion and item non-response at day 14, score automatically and judge by section 12.
