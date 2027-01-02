# How an LLM is served

> **In one line:** reading your prompt is quick, writing the answer is slow, and memory decides how many people you can serve.

**Level:** medium. **Time:** 7 minutes.

AI engineers get asked about this because it decides cost and speed.

## Two phases

| | Prefill (reading) | Decode (writing) |
| --- | --- | --- |
| Does | Processes the whole prompt at once | Writes one token at a time |
| Limited by | Computing power | How fast memory can be read |
| You feel it as | **Time to first token** | **Tokens per second** |

Like a chef: reading the order takes a moment, and cooking goes dish by dish.

So a long prompt delays the **start**, and a long answer delays the **end**. With made-up but realistic speeds:

```python
>>> def seconds(prompt, answer, read_speed=5000, write_speed=50):
...     return prompt / read_speed + answer / write_speed
>>> seconds(prompt=5000, answer=100)
3.0
>>> seconds(prompt=500, answer=1000)
20.1
```

![A long question with a short answer takes 3 seconds. A short question with a long answer takes 20](../figures/prefill-and-decode.svg)

Asking for a shorter answer is often the best speed-up there is.

## The KV cache: don't re-read the book

To write token 501, the model needs the keys and values of the previous 500. They haven't changed, so store them. Without this cache it would re-read everything for each new word.

The price is memory. For a model with 32 layers and vector size 4096, in 16-bit, without any sharing tricks:

```python
>>> per_token = 2 * 32 * 4096 * 2            # key and value, layers, size, bytes
>>> per_token / 1024, "KB per token"
(512.0, 'KB per token')
>>> round(per_token * 8000 / 1e9, 1), "GB for one 8,000-token chat"
(4.2, 'GB for one 8,000-token chat')
```

The weights are loaded once and shared by everybody. The cache is **per user**. Ten long chats can need more memory than the model itself. That is why newer models share keys and values between heads (**grouped-query attention**) or compress them.

## Tricks worth knowing

**Continuous batching.** A bus waits until it is full, and everybody rides to the last stop. A ski lift lets people on and off all the time. Serving tools such as vLLM work like the lift: a new request joins as soon as another finishes.

**Prompt caching.** If 1,000 requests start with the same 3,000-token instructions, process them once. To benefit, put the fixed part **first** and the changing part last. One changed word near the start ruins the match for everything after it.

**Speculative decoding.** A small fast model drafts several words and the big model checks them all at once. Checking is cheaper than writing. Like a junior drafting an email and the boss approving it. Done properly, the output quality is the same as the big model's alone.

**Quantisation.** Smaller numbers are faster to read from memory, so writing speeds up too.

**Routing.** Send easy questions to a small model and hard ones to a big model. You need an evaluation set to be sure the router is right.

**Watch it move:** [Many people, one graphics card](https://kmmehedihassan.github.io/ai-ml-career-path/watch#batching)

## Choosing the next token

| Method | Does | Use for |
| --- | --- | --- |
| **Greedy** | Always takes the likeliest | Extraction. Can repeat itself |
| **Temperature** | Flattens or sharpens the odds | Creativity control |
| **Top-k** | Chooses among the k likeliest | A simple safety net |
| **Top-p** | Chooses among the smallest group reaching probability p | A common default |
| **Beam search** | Keeps several drafts alive | Translation. Rare in chat |
| **Constrained decoding** | Blocks tokens that break the format | Guaranteed valid JSON |

## Will it fit on my GPU?

A rough sum: `weights + cache for all users + some spare room`.

For a 7-billion-parameter model at 4 bits, 5 users with 4,000 tokens each, and the cache above, plus 20% spare:

```python
>>> weights = 7e9 * 0.5 / 1e9
>>> cache = 5 * 4000 * per_token / 1e9
>>> round(weights, 1), round(cache, 1), round((weights + cache) * 1.2, 1)
(3.5, 10.5, 16.8)
```

The cache is three times the weights. A 12 GB card won't do, and a 24 GB card will.

## API or your own server?

**API** when you are starting, when traffic is uneven, or when you need the strongest models. **Your own** when data can't leave, when traffic is high and steady, or when a small tuned model is enough. Count the engineer's time too. It often costs more than the GPU.

## Say it in an interview

> "I separate time to first token from tokens per second. The first is driven by prompt length, the second by memory bandwidth. To cut both I shorten outputs, cache shared prefixes, batch continuously and quantise, and I re-run my evaluation after each change."

## Check yourself

1. Users say "it takes ages before anything appears". Which phase, and what do you try?
2. Why put the user's name at the **end** of a prompt?
3. Why does memory use grow during a long chat?

<details>
<summary>Answers</summary>

1. Prefill, or waiting in a queue. Shorten or cache the prompt, and check the load.
2. So that the shared part before it stays identical and can be cached.
3. The KV cache grows with every token.

</details>

**Next:** [How machines create images](14-generative-models.md)
