# Inside a transformer

> **In one line:** tokens talk to each other (attention), then each thinks alone (feed-forward), and this repeats many times.

**Level:** hard. **Time:** 6 minutes.

Read [lesson 8](../lessons/08-attention.md) first. This page puts attention in its place and shows where the billions of parameters live.

## The journey of a sentence

```mermaid
flowchart TB
    A["Text: the tea is"] --> B[Token ids]
    B --> C[Embedding: a vector for each token]
    C --> D[Attention: tokens share information]
    D --> E[Feed-forward: each token thinks alone]
    E -->|repeat for N layers| D
    E --> F[Last vector compared with every word]
    F --> G["Probabilities: hot 71%, cold 26%..."]
```

Picture a team meeting. In **attention**, people listen to each other. In **feed-forward**, each goes back to their desk and works on what they heard. Repeat 32 times and the team understands the problem deeply.

## The parts

**Embedding.** A big table with one row per token. Look up the row and you have a vector. Training moves similar words closer together.

**Position.** Attention alone can't see order, so position must be added. Early models added a position vector. Many current ones use **RoPE**, which rotates queries and keys by an angle that depends on position, so that attention feels the *distance* between two tokens.

**Multi-head attention.** One head may follow grammar, another names, another brackets. With 12 heads and 768 numbers, each head works with 64 numbers, and the results are joined. Several cheap points of view instead of one expensive one.

**Feed-forward network.** Two layers that make the vector about 4 times wider, apply a bend, and shrink it back. A lot of factual knowledge seems to be stored here.

**Residual connections and normalisation.** Around every part, for stable training ([page 7](07-training-neural-networks.md)).

**Output head.** The last vector is compared with every token in the vocabulary, giving one score each. Softmax turns scores into probabilities.

## Count the parameters yourself

This is a popular interview exercise. With vector size `d`:

- Attention has four matrices of d × d (query, key, value, output): **4d²**
- Feed-forward has d × 4d and 4d × d: **8d²**
- Total per layer: about **12d²**

Try it for the smallest GPT-2, with d = 768, 12 layers, and 50,257 tokens:

```python
>>> d, layers, vocabulary = 768, 12, 50_257
>>> blocks = layers * 12 * d ** 2
>>> embedding = vocabulary * d
>>> round(blocks / 1e6), round(embedding / 1e6), round((blocks + embedding) / 1e6)
(85, 39, 124)
```

About 124 million, which matches the real model. You just estimated a famous network with one multiplication.

![GPT-2 small: 57 million parameters in feed-forward layers, 39 million in the embedding, 28 million in attention](../figures/gpt2-parameters.svg)

## Three families

| Family | Attention can see | Trained by | Good at | Example |
| --- | --- | --- | --- | --- |
| **Encoder** | Everything | Filling in blanks | Classification, embeddings, search | BERT |
| **Decoder** | Only the past | Predicting the next token | Writing, chatting, code | GPT, Llama |
| **Encoder-decoder** | Source: everything. Output: only the past | Rebuilding damaged text | Translation, summaries | T5 |

A small encoder is often the right answer for classifying a million texts a day. It is far cheaper than calling a large LLM.

## Modern improvements, in plain words

- **Grouped-query attention:** several query heads share one set of keys and values, which saves memory when generating.
- **FlashAttention:** the same result, organised so the GPU moves less data. Not an approximation.
- **SwiGLU:** a better bend in the feed-forward part.
- **Mixture of experts (MoE):** many feed-forward "experts", with a router choosing a few per token. Like a hospital: you see two specialists, not all two hundred. You get a huge model at the cost of a smaller one for each token, but all the experts still need memory.

## Say it in an interview

> "Each block has multi-head attention, which mixes information between tokens, and a feed-forward network, which processes each token separately. Both have residual connections and normalisation. Parameters per layer are about 12 d squared, two thirds of them in the feed-forward part."

## Check yourself

1. Which part lets tokens exchange information?
2. You double `d`. What happens to the parameters per layer?
3. You need to sort 2 million support tickets into 8 categories each day. Which family?

<details>
<summary>Answers</summary>

1. Attention. The feed-forward part handles each token alone.
2. They become about four times as many, because of d².
3. An encoder, fine-tuned on labelled tickets: small, fast and cheap.

</details>

**Practise:** [exercise 10](../exercises/starter/ex10_attention.py).

**Next:** [Embeddings](11-embeddings.md)
