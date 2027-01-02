# Phase 3: Deep learning, step by step

**Weeks 17 to 20.** At the end you can train a neural network, read its loss curve and explain attention.

You don't need to buy a GPU. [Google Colab](https://colab.research.google.com/) and Kaggle have free notebooks with limited GPU time.

## Week 17: One neuron, then many

**The idea:** send numbers forward, send the blame back.

- [ ] **Learn, 3 h:** [A neural network by hand](../lessons/06-neural-networks.md)
  - **How:** With a pencil. Do the table once from the page, and once with your own numbers
  - **Done when:** the loss goes down after your step
- [ ] **Practise, 1 h:** Do backpropagation by hand on `(a * b + c)`
  - **How:** Take a = 2, b = 3, c = 4. Ask for each letter: if it grows a little, how much does the answer grow?
  - **Done when:** you get 3, 2 and 1
- [ ] **Build, 5 h:** [Exercise 14](../exercises/README.md), your own tiny autograd
  - **How:** Make plus work first, with its slope. Then times. Then the rest
  - **Done when:** every test is green
- [ ] **Explain, 1 h:** What is backpropagation?
  - **How:** A team made a mistake. How much was each person's fault?
  - **Done when:** you didn't use the word "derivative"

**Move on when:** you can do backpropagation by hand on a small graph.

**Is it not making sense?** This is the third dip, and it is for everybody. Do the lesson 6 table again with different numbers. It usually clicks the third time.

**Want a second teacher?** Lecture 1 of [Zero to Hero](https://karpathy.ai/zero-to-hero.html) builds the same thing on video. Optional, and excellent.

## Week 18: PyTorch

**The idea:** five lines repeat: clear, guess, measure, blame, step.

- [ ] **Learn, 3 h:** [PyTorch: the training loop](../basics/16-pytorch.md)
  - **How:** Open a free Colab notebook beside it. Type the blocks, don't paste them
  - **Done when:** your two-moons model is right more than 95% of the time
- [ ] **Learn, 1 h:** [Training neural networks well](../theory/07-training-neural-networks.md)
  - **How:** Look for the three loss curves. They are your map for the rest of the phase
  - **Done when:** you can say which curve means overfitting
- [ ] **Build, 5 h:** Train on FashionMNIST
  - **How:** First overfit one batch, as the lesson shows. Then train on everything for 5 epochs
  - **Done when:** it is right on more than 85% of the test photos
- [ ] **Explain, 1 h:** Write the training loop from memory
  - **How:** On paper. Then compare, and write again what you forgot
  - **Done when:** all five lines are there, in the right order

**Move on when:** you can write the loop from memory.

## Week 19: Your own photos

**The idea:** borrow a trained network, and teach it your task.

- [ ] **Learn, 1 h:** [How computers see](../theory/08-computer-vision.md)
  - **How:** Follow the small 3 by 3 filter over the picture, with your finger
  - **Done when:** you can say what the first layers look for
- [ ] **Learn, 1 h:** [Teach a model your own photos](../basics/17-your-own-photos.md)
  - **How:** Read it completely **before** you take photos. The trap in part 1 ruins many projects
  - **Done when:** you know how you will avoid that trap
- [ ] **Practise, 2 h:** Take 100 photos of two or three things
  - **How:** Ripe and unripe mangoes, two kinds of leaves. Change the place, the light and the distance
  - **Done when:** they are in folders for train and test
- [ ] **Build, 4 h:** Train it on your photos
  - **How:** Follow the lesson in Colab, with the GPU switched on
  - **Done when:** it does clearly better than guessing
- [ ] **Explain, 2 h:** Find five photos it gets wrong
  - **How:** Put them side by side. What do they have in common? Save the loss curve too, and describe it
  - **Done when:** you know which photos you would take next

**Move on when:** you can read a loss curve.

## Week 20: Attention

**The idea:** every word can look back at every earlier word, and choose.

- [ ] **Learn, 2 h:** [Attention by hand](../lessons/08-attention.md)
  - **How:** Do one row of the table with a calculator
  - **Done when:** your row adds up to 1
- [ ] **Practise, 1 h:** Play with the [attention demo](https://kmmehedihassan.github.io/ai-ml-career-path/play)
  - **How:** Choose a word, and guess which earlier words it looks at
  - **Done when:** you know why it never looks forward
- [ ] **Learn, 1 h:** [Sequences](../theory/09-sequences.md) and [inside a transformer](../theory/10-inside-a-transformer.md)
  - **How:** Read for the pictures. The details come back in phase 4
  - **Done when:** you can name the parts of one block
- [ ] **Build, 5 h:** Exercises [09 and 10](../exercises/README.md)
  - **How:** Print the shape after every line. Most mistakes are shapes
  - **Done when:** every test is green
- [ ] **Explain, 1 h:** Explain attention with only the library picture
  - **How:** Say it out loud to a friend, without an equation
  - **Done when:** they can tell you what a query is

**Move on when:** you can explain attention without equations.

**You can now:** understand what is inside every modern AI system.

**Next:** [Phase 4: LLMs, RAG and agents](phase-4-llms-rag-agents.md)
