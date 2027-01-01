# Cheat sheet

For quick review. If a line surprises you, go back to the lesson.

## Choose a model

| Data | First try | Then |
| --- | --- | --- |
| Table, predict a category | Logistic regression | Gradient boosting |
| Table, predict a number | Linear regression | Gradient boosting |
| Images | Pretrained model with a new final layer | Fine-tune more layers |
| Text, plenty of labels | TF-IDF + logistic regression | Fine-tune a small encoder |
| Text, few labels | LLM with a good prompt | RAG or fine-tuning, depending on the failures |
| Time series | "Same as last week" | Boosting with lag features |
| No labels | k-means after scaling | HDBSCAN |

## Metrics

| Name | Formula | Remember |
| --- | --- | --- |
| Precision | TP / (TP + FP) | Of those I flagged, how many were right? |
| Recall | TP / (TP + FN) | Of the real ones, how many did I find? |
| F1 | 2PR / (P + R) | Low if either one is low |
| MAE | mean of \|error\| | Typical miss, in the same units |
| RMSE | √ mean of error² | Punishes big misses |
| Recall@k | relevant found in top k / all relevant | The RAG retrieval score |
| MRR | mean of 1 / rank of the first hit | How high is the first good result? |

## Something is wrong

| Sign | Look at |
| --- | --- |
| Train good, validation bad | Overfitting |
| Both bad | Underfitting, or a bug in the features |
| Too good to be true | Leakage |
| Good offline, bad in production | Different feature code, drift, sampling |
| Loss is NaN | Learning rate, bad inputs, log of 0 |
| Loss is flat | Learning rate, frozen weights, wrong labels |
| RAG answer wrong, right page retrieved | Prompt, or too much text |
| RAG answer wrong, page not retrieved | Chunking, search |

## Shapes

```text
(n, d) @ (d, k)          → (n, k)
Batch of token ids       (batch, length)
After embedding          (batch, length, d_model)
Attention weights        (batch, heads, length, length)
Logits                   (batch, length, vocab)
```

## Git

```bash
git switch -c my-feature         # new branch
git add -p                       # choose what to stage
git commit -m "Say what changed"
git push -u origin my-feature
git switch main && git pull      # get the latest
git restore file.py              # throw away unsaved changes to a file (careful)
git revert <commit>              # undo a pushed commit safely
```

## pandas

```python
df.info(); df.describe(); df.isna().mean()           # first look
df[df["age"] > 30][["name", "age"]]                  # filter
df.groupby("city")["sales"].agg(["mean", "count"])   # group
a.merge(b, on="id", how="left", validate="m:1")      # join, and fail on duplicates
df.sort_values("date").groupby("id")["y"].shift(1)   # previous value per id
```

## SQL: the order things run

```text
FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
```

This is why `WHERE` can't use a name you created in `SELECT` in most databases.

## Docker

```bash
docker build -t my-app .
docker run --rm -p 8000:8000 --env-file .env my-app
docker logs <container>
docker exec -it <container> sh
```

## Useful numbers

| Thing | Rough size |
| --- | --- |
| English text | About 4 characters per token |
| One 768-number embedding | 3 KB |
| A 7-billion-parameter model in 16-bit | 14 GB for the weights |
| The same model in 4-bit | About 3.5 GB, plus overhead |
| 1 request per second | 86,400 a day |
