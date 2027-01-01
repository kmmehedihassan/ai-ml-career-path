# Deep learning

### What is a neural network, in simple terms?

<details>
<summary>Answer</summary>

Layers of simple units. Each one takes a weighted sum of its inputs, adds a bias and passes the result through a non-linear function. Early layers learn simple patterns (edges) and later ones combine them (eyes, then faces). Training adjusts the weights to reduce a loss.

</details>

### Why do we need activation functions?

<details>
<summary>Answer</summary>

Without them, stacking linear layers still gives one linear function, however deep the network is. The non-linearity lets it bend. ReLU, `max(0, x)`, is a common default. GELU and SwiGLU are common in transformers.

</details>

### Explain backpropagation.

<details>
<summary>Answer</summary>

It works out how much each weight contributed to the error, using the chain rule from the output back to the input. Like tracing a bad dish back through the kitchen: how much was the sauce, and how much of that was the salt? Each layer reuses the gradient from the layer after it, so one backward pass costs roughly the same order as a forward pass.

</details>

### What are vanishing and exploding gradients?

<details>
<summary>Answer</summary>

Backpropagation multiplies many numbers together. If most are below 1, the gradient fades and early layers stop learning. If above 1, it blows up and the loss becomes NaN. Residual connections, normalisation, good initialisation and ReLU-like activations help with vanishing. Gradient clipping helps with exploding.

</details>

### Write the PyTorch training loop.

<details>
<summary>Answer</summary>

```python no-run
model.train()
for x, y in loader:
    optimizer.zero_grad()
    loss = loss_fn(model(x), y)
    loss.backward()
    optimizer.step()
```

For validation, call `model.eval()` and wrap the loop in `torch.no_grad()`. `eval()` changes how dropout and batch norm behave. `no_grad()` saves memory by not tracking gradients. They do different jobs, and you need both.

</details>

### Your loss isn't going down. How do you debug it?

<details>
<summary>Answer</summary>

1. Try to overfit **one small batch**. If you can't, there is a bug.
2. Check that inputs and labels match by looking at them.
3. Check the loss function and shapes, especially silent broadcasting.
4. Try a learning rate 10 times smaller and 10 times larger.
5. Confirm gradients exist and aren't zero or NaN.
6. Don't apply softmax before `CrossEntropyLoss`, which expects raw logits.

</details>

### How does dropout work?

<details>
<summary>Answer</summary>

In training it randomly switches off a share of units, so the network can't rely on any single one. Like a team that practises with random members absent. At inference every unit is on. PyTorch rescales during training, so nothing needs adjusting afterwards.

</details>

### Compare batch norm and layer norm.

<details>
<summary>Answer</summary>

Batch norm normalises each feature across the batch, so it depends on batch size and behaves differently at inference. Layer norm normalises across features within one example, so batch size and sequence length don't matter. That is why transformers use layer norm or the similar RMSNorm.

</details>

### What is the difference between SGD and Adam?

<details>
<summary>Answer</summary>

SGD uses one learning rate for all weights, usually with momentum. Adam adapts the step for each weight using running averages of the gradient and its square, so it usually works well with less tuning. AdamW fixes how weight decay is applied and is a standard choice for transformers.

</details>

### What is transfer learning?

<details>
<summary>Answer</summary>

Start from a model already trained on a large dataset and adapt it to your task. Somebody who plays the piano learns the organ faster. With little data, freeze most layers and train a new head. With more, unfreeze layers and use a small learning rate.

</details>

### Why do CNNs suit images?

<details>
<summary>Answer</summary>

A small filter slides across the image, so the same pattern detector works everywhere. That means far fewer weights than a fully connected layer and a built-in assumption that nearby pixels are related. Vision transformers make fewer assumptions and tend to need more data or pretraining.

</details>

### Explain attention without equations.

<details>
<summary>Answer</summary>

In "the animal didn't cross the street because **it** was tired", what does "it" mean? Attention lets each word look at the others and decide which ones matter.

Think of a library. The **query** is what you are looking for, the **key** is the label on each book's spine, and the **value** is what is inside. You compare the query with all keys and take a blend of values, weighted by how well they match.

</details>

### Why divide by the square root of d in attention?

<details>
<summary>Answer</summary>

Dot products of longer vectors have larger spread. Large scores make softmax almost one-hot, and its gradient nearly vanishes. Dividing by √d keeps the scores at a healthy size.

</details>

### Why do transformers need positional information?

<details>
<summary>Answer</summary>

Attention alone treats the input as an unordered set, so "dog bites man" and "man bites dog" would look the same. Position information is added to embeddings or, as in rotary embeddings (RoPE), applied inside attention.

</details>

### Compare encoder and decoder models.

<details>
<summary>Answer</summary>

- **Encoder (BERT):** sees the whole text both ways. Good for classification and embeddings.
- **Decoder (GPT style):** sees only earlier tokens and generates text. Most chat models are this type.
- **Encoder-decoder (T5):** reads one sequence and writes another, as in translation.

</details>
