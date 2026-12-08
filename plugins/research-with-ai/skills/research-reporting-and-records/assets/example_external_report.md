# A boundary-aware training signal improves thin-class segmentation with few labels

## What changed in segmentation quality
Adding a training signal that weights pixels near object boundaries raised the average overlap between predicted and true regions from 70.4 % to 71.6 % when only 5 % of training images carried labels, and the gain came mostly from thin classes such as roads and building edges.

The gain was larger than the variation between repeated training runs with different random starting points, and it held in each of three repetitions. The added signal costs one extra pass over each batch, which made training about 8 % slower.

| Setting | Average overlap | Paired interval of the gain | Repetitions |
| --- | --- | --- | --- |
| Without boundary signal | 70.4 % | reference | 3 |
| With boundary signal | 71.6 % | 0.9 to 1.5 points | 3 |

Table: Average overlap on an evaluation set kept apart from development, aerial images of one city, 5 % labelled training images.

## Limits
The observation covers one city and one labelling rate. Whether the gain holds when only 1 % of images are labelled has not yet been measured.
