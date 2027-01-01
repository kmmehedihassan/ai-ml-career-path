# How an LLM is made

> **In one line:** read a library, learn to follow instructions, then practise with feedback.

**Level:** easy. **Time:** 6 minutes.

Think of training a doctor: years of reading, then supervised cases, then feedback from real practice.

## Stage 1: Pretraining, the library

Hide the next token, guess, check, adjust. Repeat for trillions of tokens. Nobody labels anything, because the text is its own answer key. That is **self-supervised learning**.

The result is a **base model**. It knows a lot, but it only *continues* text. Ask "What is the capital of France?" and it may reply "What is the capital of Spain?", because quizzes look like that.

Data quality matters enormously here: removing duplicates, spam and private data, and choosing the mix of books, web pages and code.

**Scaling laws** found that loss falls smoothly as you add parameters, data and computing power, and that model size and data should grow **together**. A huge model with too little text is a waste.

## Stage 2: Instruction tuning, supervised cases

Show thousands of examples of good behaviour: an instruction and an ideal answer. This is **SFT** (supervised fine-tuning). Now it answers instead of continuing.

A small set of excellent examples often beats a large set of average ones.

## Stage 3: Learning from feedback

It is hard to *write* the perfect answer and easy to say which of two is better. So we use comparisons.

- **RLHF:** people compare answers → a **reward model** learns their taste → the LLM is trained to score well. Powerful, with many moving parts.
- **DPO:** skips the reward model and learns directly from pairs: make the chosen answer more likely and the rejected one less likely. Simpler, and very popular.
- **Learning from checkable results:** for maths and code, a program can tell whether the answer is right. Let the model try many times and reinforce what works. This is behind many **reasoning models**, which learn to write out long, useful thinking.

**Watch for reward hacking.** Pay children for each dead rat and somebody will breed rats. If people prefer confident, flattering answers, the model learns to flatter. This is called **sycophancy**.

## Making it yours: fine-tuning

Full fine-tuning changes every weight, which needs a lot of memory. **LoRA** freezes the model and learns a small correction made of two thin matrices. Like sticky notes on a textbook instead of a new edition.

One 4096 × 4096 layer, with LoRA rank 8:

```python
>>> full = 4096 * 4096
>>> lora = 2 * 4096 * 8
>>> f"{full:,}", f"{lora:,}", f"{lora / full:.1%}"
('16,777,216', '65,536', '0.4%')
```

Under 1% of the numbers to train. Notes are also easy to swap: one set for legal style, another for support.

**QLoRA** goes further: it loads the frozen textbook in 4-bit and trains only the notes at higher precision. That fits a much larger model on one ordinary GPU. It is often a little slower to train, and results are usually close.

**SFT or DPO?** Use SFT when you can **show** the right answer ("write it like this"). Use DPO when it is easier to **compare** ("this one is better than that one"). Teams often do SFT first, then DPO.

| You want | Try first |
| --- | --- |
| Facts from your documents | RAG |
| A fixed format or tone | A better prompt, then LoRA |
| A small, cheap model for one narrow task | Distillation or LoRA |
| A new language or field | More pretraining on that text, then SFT |

**Catastrophic forgetting:** push hard on a new skill and old ones fade. Mix in some general examples, and test the old skills too.

## Making it smaller

**Quantisation** stores each number with fewer bits, like writing 3.14 instead of 3.14159265. For 7 billion parameters:

```python
>>> {bits: 7e9 * bits / 8 / 1e9 for bits in (32, 16, 8, 4)}      # gigabytes
{32: 28.0, 16: 14.0, 8: 7.0, 4: 3.5}
```

![Memory for 7 billion parameters: 28 GB at 32 bits, 14 at 16, 7 at 8, and 3.5 at 4](../figures/quantisation.svg)

At 4 bits it fits on many laptops. Quality usually drops a little, and more at 3 bits and below.

**Distillation:** a big teacher model writes answers, and a small student learns from them. The student is good at what it was shown and weaker elsewhere. Check the teacher's licence first, as some forbid it.

**Pruning:** remove weights or parts that hardly matter.

## Say it in an interview

> "Pretraining gives knowledge, instruction tuning gives the habit of answering, and preference training shapes quality and safety. I would prompt first, add RAG for knowledge, and fine-tune with LoRA for behaviour, always against an evaluation set."

## Check yourself

1. Why might a base model answer a question with another question?
2. What is the main difference between RLHF and DPO?
3. Your company wants the model to know this week's prices. Fine-tune?

<details>
<summary>Answers</summary>

1. It was trained only to continue text, and lists of questions are common in text.
2. RLHF trains a separate reward model first. DPO learns directly from pairs of answers.
3. No. Prices change, so fetch them with RAG or a tool.

</details>

**Next:** [How an LLM is served](13-how-an-llm-is-served.md)
