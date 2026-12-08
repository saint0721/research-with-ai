<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->

# From 03 — Research with AI — Experiments and Model Development

### 5.2 Resources and devices
Resources are matched across all methods; method-specific devices are not. State in the result document what was not matched and the costs that differ per method.

| Matched (resources) | Not matched (method-specific devices) |
| --- | --- |
| Base model and pretraining | Data transform family |
| Data split, label set | Loss composition |
| Batch size | Optimizer type |
| Total number of optimizer updates | Input size and cropping (may be part of the method's design) |
| Evaluation method and metrics | Learning rate (chosen per method on validation data) |
| Seed | Method-specific modules |
- Forcing devices to match can remove the method itself, so state in the result document what was not matched.
- Different costs per method (number of forwards, step time, peak memory) are allowed, but are recorded automatically and reported together.
- Keep the validation set used to choose values at a realistically usable size. For example, in a low-label setting, do not choose values with a validation set larger than the training labels. Values chosen on a large validation set do not reproduce under real conditions.
