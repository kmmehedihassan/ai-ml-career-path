# Phase 3: Deep learning, step by step

**Weeks 17 to 20.** At the end you can train a neural network, read its loss curve and explain attention.

No GPU is needed. Google Colab and Kaggle have free notebooks with limited GPU time.

## Week 17: One neuron, then many

**The idea:** send numbers forward, send the blame back.

- [ ] **2 h:** Work through [lesson 6](../lessons/06-neural-networks.md) with a pencil
- [ ] **3 h:** Watch lecture 1 of [Zero to Hero](https://karpathy.ai/zero-to-hero.html). Pause often
- [ ] **4 h:** Do [exercise 14](../exercises/README.md), your own tiny autograd
- [ ] **1 h:** Do backpropagation by hand on `(a * b + c)`

**Move on when:** you can do backpropagation by hand on a small graph.

**Is it not making sense?** This is the third dip, and it is for everybody. Do the lesson 6 table again with different numbers. It usually clicks the third time.

## Week 18: PyTorch

**The idea:** four lines repeat: clear, predict, blame, step.

- [ ] **4 h:** [PyTorch: Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html), all sections
- [ ] **1 h:** Read [training neural networks well](../theory/07-training-neural-networks.md)
- [ ] **4 h:** Train on FashionMNIST. First, make it overfit one small batch
- [ ] **1 h:** Write the training loop from memory, then check it

**Move on when:** you can write the loop from memory.

## Week 19: Your own photos

**The idea:** borrow a trained network, and teach it your task.

- [ ] **1 h:** Read [how computers see](../theory/08-computer-vision.md)
- [ ] **2 h:** Take 100 photos of two or three things, such as ripe and unripe mangoes
- [ ] **5 h:** Fine-tune a pretrained model on them
- [ ] **1 h:** Find five photos it gets wrong. What do they have in common?
- [ ] **1 h:** Save the loss curves and describe them

**Move on when:** you can read a loss curve.

## Week 20: Attention

**The idea:** every word can look back at every earlier word, and choose.

- [ ] **2 h:** Work through [lesson 8](../lessons/08-attention.md)
- [ ] **1 h:** Read [sequences](../theory/09-sequences.md) and [inside a transformer](../theory/10-inside-a-transformer.md)
- [ ] **5 h:** Do [exercises 09 and 10](../exercises/README.md)
- [ ] **1 h:** Explain attention using only the library picture
- [ ] **1 h:** `python quiz.py --topic dl`

**Move on when:** you can explain attention without equations.

**You can now:** understand what is inside every modern AI system.

**Next:** [Phase 4: LLMs, RAG and agents](phase-4-llms-rag-agents.md)
