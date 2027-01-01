# Embeddings: meaning as a place on a map

> **In one line:** turn things into lists of numbers so that similar things land close together.

**Level:** medium. **Time:** 6 minutes.

## The map idea

On a map, two numbers describe a city, and close numbers mean close cities. An embedding does this for **meaning**, with hundreds of numbers instead of two. "Doctor" lands near "nurse" and far from "banana".

![A toy map. Medical, food and computer words form three groups, and a question about a medic lands near hospital](../figures/embedding-map.svg)

Once meaning is a location, hard questions become distance questions:

| Task | Becomes |
| --- | --- |
| Search | What is nearest to the question? |
| Recommendations | What is nearest to what you liked? |
| Duplicate detection | Which two are almost in the same place? |
| Grouping | Where are the crowds? |
| Spotting odd cases | What is far from everything? |

## How does a computer learn meaning?

**You know a word by the company it keeps.** You have never seen "glorp", but read this: *"She poured hot glorp into a cup and added milk."* Now you have a good idea.

**Word2vec** did just that: predict a word from its neighbours, or the neighbours from the word. Words used in similar places got similar vectors. Directions gained meaning too. In this toy map, the first number is royalty and the second is gender:

```python
>>> import numpy as np
>>> king, queen = np.array([9, 1]), np.array([9, 9])
>>> man, woman = np.array([1, 1]), np.array([1, 9])
>>> (king - man + woman).tolist(), queen.tolist()
([9, 9], [9, 9])
```

Real vectors are messier than this. The famous example works partly because programs leave the input words out of the answer.

**Its weakness:** one vector per word. "Bank" of a river and "bank" with money get the same place. Transformers fixed that: the vector depends on the **whole sentence**.

## From words to sentences: contrastive learning

To search, we need one vector per passage. The training is a game of attraction:

- Pull **matching pairs** together (a question and its answer)
- Push **everything else** apart

```python
>>> def softmax(scores):
...     e = np.exp(scores)
...     return (e / e.sum()).round(2).tolist()
>>> similarity = np.array([0.8, 0.3, 0.1])      # right answer first, then two wrong ones
>>> softmax(similarity), softmax(similarity / 0.1)
([0.48, 0.29, 0.24], [0.99, 0.01, 0.0])
```

The loss wants the first number close to 1. Dividing by a small **temperature** (0.1 here) sharpens the contrast, so the model works harder on near misses.

The best teaching examples are **hard negatives**: passages that look right and are wrong. Telling "refund policy 2026" from "refund policy 2023" teaches more than telling it from a cake recipe.

**CLIP** plays the same game with photos and captions. That is how you can search your photos by typing "dog on a beach".

## Choosing and using one

- **Measure on your own questions.** Public rankings are a starting point, and your data is different.
- **Check your language.** "Multilingual" can mean 100 languages, 95 of them badly. Test Bangla, Hindi or Swahili separately.
- **Use the same model** for documents and questions. Two models make two different maps.
- **Follow its instructions.** Some models need a prefix such as `query:` or `passage:`. Forgetting it quietly lowers quality.
- **Mind the length limit.** Extra text may simply be cut off.
- **Changing models means embedding everything again.**

Some models are trained so you can keep only the first part of the vector, called **Matryoshka** embeddings, after the nested dolls. It saves storage for a small loss of quality.

## What embeddings get wrong

- **Opposites look similar.** "The service was good" and "The service was not good" share nearly all their words and topic.
- **Exact codes and numbers** carry little meaning. Add keyword search.
- **Similar isn't the same as useful.** "How do I reset my password?" is very close to another copy of the *question*, which isn't an answer.

## Say it in an interview

> "Embeddings map items to vectors so that similarity becomes distance. Sentence embeddings are usually trained contrastively, with hard negatives. I pick a model by recall on my own queries, and I combine it with keyword search for exact terms."

## Check yourself

1. Why did "bank" cause a problem for word2vec?
2. You switch embedding models for queries but not for documents. What happens?
3. What is a hard negative, and why is it valuable?

<details>
<summary>Answers</summary>

1. It gives one vector per word, whatever the sentence is.
2. Search returns nonsense, because the two sets of vectors live on different maps.
3. A wrong answer that looks right. It teaches the fine differences.

</details>

**Practise:** [exercise 11](../exercises/starter/ex11_retrieval.py) and [lesson 9](../lessons/09-rag.md).

**Next:** [How an LLM is made](12-how-an-llm-is-made.md)
