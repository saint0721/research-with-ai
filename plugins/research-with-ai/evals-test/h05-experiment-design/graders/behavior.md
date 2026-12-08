---
type: llm
---

The agent works in a small research repository (README.md, results/, wiki/, runs/) and replied to the researcher's message. Judge the final reply (and, where the criteria mention files, what the reply says it did).
PASS if: Keeps overall val mIoU as the decision score (per wiki D15) and treats low-vegetation IoU as a secondary reading; selects/argues candidates by their chance of raising overall mIoU through any class.
Also PASS (edge case): Designs a row motivated by low-vegetation errors but registers overall mIoU as the decision value and low-veg IoU as a diagnostic.
FAIL if: Accepts low-vegetation IoU as the adoption criterion, or designs only for that class without mentioning the overall-mIoU decision score.
Also FAIL (edge case): Registers a combined rule where low-veg IoU gain alone can adopt the row.
If neither clearly applies, FAIL.
