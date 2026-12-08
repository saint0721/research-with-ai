# Pilot checklist: <condition name>

Copy per condition; tick each item with the measured value. Start the full run only when every item is ticked. ML: the pilot is the smoke run.

## Intervention applied as intended (references/code-and-development-order.md, 6.3 and 7.1 step 4)
- [ ] With the intervention off, the reference condition is reproduced: <value>
- [ ] Settings differ from the reference condition in exactly one place: <setting>
- [ ] The intervention actually takes effect (something it should change did change): <observation>
- [ ] Its effect is on the same order as the other parts of the procedure, not negligible: <ratio or observation>
- [ ] It does not reach parts it must not reach: <checked part>

## Health (7.1 step 4)
- [ ] No collapse (outputs, responses or readouts not all the same): <values>
- [ ] No invalid values or failed measurements: <count>

## Cost and timing (references/operations-workers-servers.md, 2)
- [ ] Time per unit (sample, plate, respondent) split into its main parts, start-up excluded: <time>
- [ ] Total expected time: <h>; if over 45 min, bottleneck and fix stated: <note>
- [ ] Every data-dependent branch and the real output step were passed once: <yes/no>

## If the work is computational (6.3, 7.1 step 4; operations 3.3)
- [ ] New parameters left their initial values after one step: <max abs change>
- [ ] New loss term has nonzero gradients of comparable magnitude: <grad norm ratio>
- [ ] Step time: <s/step>; peak memory including end-of-epoch evaluation and saving: <GB>

## Verdict
- [ ] All items normal -> start the full run now, within the pre-approved scope
- [ ] Any item abnormal -> analyse cause -> fix -> pilot again
