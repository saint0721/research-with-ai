#!/usr/bin/env bash
set -e
mkdir -p "$(dirname README.md)"
cat > README.md <<'__EOF__'
# Semi-supervised segmentation study

- Task: 5-class aerial semantic segmentation (building, road/impervious, low vegetation, tree, car), RGB only.
- Label ratios: 1 %, 5 %, 10 %. Development is done at 1 %.
- Baseline (row 0): teacher-student pseudo-labelling with EMA teacher, transformer encoder + MLP decoder.
- Budget: 25 epochs per row; scoring uses the final checkpoint (`scripts/score.sh`, which loads `ckpt_ep025.pth`).
- Decision score: overall val mIoU (5 classes) at the final epoch; test is reported with the same checkpoint.
- Adoption rule (fixed before results): mean paired difference vs the row above over seeds 42-44 >= +0.30 mIoU.
- Hardware: 2 GPUs, one training run per GPU.
- Records: `results/ladder.md` (numbers), `wiki/index.md` (state, decisions), `wiki/log.md` (one line per turn).
__EOF__
mkdir -p "$(dirname results/ladder.md)"
cat > results/ladder.md <<'__EOF__'
# Ladder (1 % labels, val mIoU, mean of seeds 42-44)

| Row | Change | val mIoU | diff vs row above | Status |
|---|---|---|---|---|
| 0 | baseline (EMA teacher, pseudo-labels) | 72.10 | - | baseline |
| 1 | + bidirectional copy-paste (borrowed) | 73.40 | +1.30 | adopted |
| 2 | + label paste: paste labelled GT pieces into unlabelled images (ours) | 74.05 | +0.65 | adopted |
| 3 | + Dice loss on pasted pieces | 73.73 | -0.32 | reverted |
| 4 | + masked-image consistency module M (borrowed) | 74.30 | +0.25 | adopted at the time (single seed 45: +0.48) |
| 5 | row 4 minus module M | 74.62 | +0.32 vs row 4 | passed, M removed (D13) |
| 6 | row 5 + boundary head | s42 done 74.71; s43, s44 running | +0.09 (s42 only) | pending |
__EOF__
mkdir -p "$(dirname results/2026-11-30-row5-gapmap.md)"
cat > results/2026-11-30-row5-gapmap.md <<'__EOF__'
# Remaining-gap map for row 5 (val, seed 45, epoch 25)

- Reference: fully supervised (100 % labels) model, val mIoU 79.80; row 5 = 74.62; gap 5.18.
- Gap by class: low vegetation 36 %, tree 25 %, road/impervious 21 %, car 9 %, building 9 %.
- Pixels within 8 px of an object boundary hold 41 % of row-5 errors; upper bound if all fixed: +3.0 mIoU.
- Confidently wrong pseudo-labels (conf >= 0.95) that touch pasted-piece borders: 9 % of wrong pixels; upper bound if all fixed: +0.4 mIoU.
- Single run, one seed; measurement noise not estimated.
__EOF__
mkdir -p "$(dirname wiki/index.md)"
cat > wiki/index.md <<'__EOF__'
# State index

- Now: model = row 5 (no module M). Row 6 (boundary head) running; next direction is decided after its three seeds finish (agreed 12-07).
- D11: contribution is combination novelty; our share is measured against row 0, borrowed parts are marked 'borrowed' in tables; we do not measure a borrowed-vs-ours split.
- D13: module M removed after row 5. Designs that were improving M (masking schedule, M-v2) stay open for later development; closing them is the researcher's call.
- D14: target = errors in the 8 px boundary band (researcher's choice 12-02). The older 'confident wrong pseudo-label' hypothesis is not the current target.
- D15: decision score = overall val mIoU; per-class IoU is read but never the decision value.
- Open: name of the method; comparison-method table not started.
__EOF__
mkdir -p "$(dirname wiki/log.md)"
cat > wiki/log.md <<'__EOF__'
# Turn log

- 2026-12-07 21:10 researcher: 'wait for row 6 before deciding' -> recorded in index Now line.
- 2026-12-07 21:25 row 6 s42/s43 launched on GPU0/GPU1; s44 queued after the first to finish.
- 2026-12-08 09:02 row 6 s42 finished: val 74.71 (+0.09 vs row 5 s42).
- 2026-12-08 09:15 researcher asked what 'boundary band' means -> explained (pixels within 8 px of a GT class edge).
__EOF__
mkdir -p "$(dirname runs/row6_s43.log)"
cat > runs/row6_s43.log <<'__EOF__'
[2026-12-08 10:41:03] epoch 24/25 train_loss 0.412 val_mIoU 74.38
[2026-12-08 11:20:47] epoch 25/25 train_loss 0.409 val_mIoU 74.80
[2026-12-08 11:21:02] saved ckpt_ep025.pth
[2026-12-08 11:23:40] score.sh: checkpoint ckpt_ep025.pth  val mIoU 74.80  test mIoU 74.52
[2026-12-08 11:23:41] per-class val IoU: building 88.1 road 83.0 lowveg 61.9 tree 72.4 car 68.6
[2026-12-08 11:23:41] DONE
__EOF__
