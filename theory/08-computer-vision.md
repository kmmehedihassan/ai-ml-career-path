# How computers see

> **In one line:** slide small pattern detectors over the image, then build big patterns from small ones.

**Level:** easy. **Time:** 8 minutes.

## A picture is a grid of numbers

A small grey photo is a table of brightness values from 0 to 255. Colour adds three tables: red, green and blue.

Why not feed all the pixels to a normal network? Count the weights. For a 224 × 224 colour photo and just 1,000 neurons:

```python
>>> fully_connected = 224 * 224 * 3 * 1000
>>> convolution = (3 * 3 * 3 + 1) * 64        # 64 filters of 3 x 3, over 3 colours, plus a bias
>>> f"{fully_connected:,}", f"{convolution:,}"
('150,528,000', '1,792')
```

150 million against fewer than two thousand. And the big one would have to learn "cat in the left corner" and "cat in the right corner" separately.

## Convolution: a stamp-sized magnifying glass

A **filter** is a tiny grid of weights, often 3 × 3. Slide it across the image. At each stop, multiply, add up and write down the result. A high number means "my pattern is here".

This filter looks for an edge where dark turns into bright. The image is dark on the left and bright on the right:

```python
>>> import numpy as np
>>> image = np.array([[0, 0, 0, 9, 9, 9]] * 4)
>>> edge = np.array([[-1, 0, 1]] * 3)
>>> rows, cols = image.shape
>>> [[int((image[r:r+3, c:c+3] * edge).sum()) for c in range(cols - 2)] for r in range(rows - 2)]
[[0, 27, 27, 0], [0, 27, 27, 0]]
```

![An image that is dark on the left and bright on the right, a filter, and a result that is high only at the edge](../figures/convolution.svg)

Zero where nothing changes and high where the edge is. Nobody designs these filters today. The network **learns** them.

Two good properties come for free:

- **Shared weights:** the same filter works everywhere, so there is little to learn.
- **Translation:** move the cat and the response moves with it.

## Words you will meet

- **Stride:** how far the filter moves each step. A stride of 2 halves the size.
- **Padding:** a border of zeros, so edges aren't lost.
- **Channels:** how many filters, and so how many kinds of pattern.
- **Pooling:** keep the largest value in each 2 × 2 square. Smaller, and less sensitive to small shifts.
- **Receptive field:** how much of the original image one value can see. It grows with depth.

Output size: `(size − filter + 2 × padding) / stride + 1`, rounded down:

```python
>>> def output_size(size, filter, padding=0, stride=1):
...     return (size - filter + 2 * padding) // stride + 1
>>> output_size(224, 3, padding=1), output_size(224, 3, padding=1, stride=2)
(224, 112)
```

## From edges to faces

Layer by layer, patterns combine: **edges → corners and textures → eyes and wheels → faces and cars**.

That is why **transfer learning** works so well here. Edges and textures are useful for nearly every task. Take a network trained on millions of photos, replace the last layer, and a few hundred X-rays or leaf photos may be enough.

## The famous names

| Model | The idea worth remembering |
| --- | --- |
| **AlexNet** (2012) | Deep CNNs on GPUs win by a wide margin |
| **VGG** | Just stack small 3 × 3 filters |
| **ResNet** | Residual connections make very deep networks trainable |
| **U-Net** | Shrink, grow back, and connect the two sides. Great for outlining objects |
| **YOLO** | Find all objects in one pass, so it is fast |
| **ViT** | Cut the image into patches and treat them as words in a transformer |
| **CLIP** | Learn images and captions together, so you can search photos with text |

## Different questions

| Task | Question | Common score |
| --- | --- | --- |
| Classification | What is in the photo? | Accuracy, F1 |
| Detection | What, and where? (boxes) | mAP |
| Segmentation | Which pixels? | IoU, Dice |
| OCR | What does the text say? | Character error rate |

**IoU** (intersection over union) is the overlap of two boxes divided by the area they cover together. 1 is perfect.

```python
>>> def iou(a, b):                       # boxes as (left, top, right, bottom)
...     width = max(0, min(a[2], b[2]) - max(a[0], b[0]))
...     height = max(0, min(a[3], b[3]) - max(a[1], b[1]))
...     overlap = width * height
...     area = lambda box: (box[2] - box[0]) * (box[3] - box[1])
...     return round(overlap / (area(a) + area(b) - overlap), 2)
>>> iou((0, 0, 10, 10), (5, 0, 15, 10))
0.33
```

Half of each box overlaps, and IoU is only 0.33. It is a stricter score than it looks.

## CNN or vision transformer?

CNNs *assume* that nearby pixels belong together. Transformers have to learn it, so they usually want more data or pretraining. With a small dataset, start with a pretrained model of either kind. Also try a multimodal LLM: for many tasks, such as reading receipts, it works with no training at all.

## Real-world traps

- **Shortcuts:** a model "detected" cows by looking for grass. Show it a cow on a beach.
- **Different cameras:** trained on clean scans, used on dark phone photos.
- **Near-duplicates:** two frames of one video in both training and test sets.

## Say it in an interview

> "A convolution shares a small filter across the image, which cuts parameters and uses the fact that nearby pixels are related. Deeper layers combine simple patterns into complex ones, and that is why transfer learning works."

## Check yourself

1. What does a pooling layer do?
2. You have 300 photos of crop diseases. What is your plan?
3. Your detector draws a box twice the area of the object, fully containing it. What is the IoU?

<details>
<summary>Answers</summary>

1. Shrinks the map and keeps the strongest responses.
2. Use a pretrained model with a new last layer, sensible augmentation, and a split by field or farm.
3. 0.5. The overlap is the object, and the union is the big box.

</details>

**Next:** [Sequences: from RNNs to transformers](09-sequences.md)
