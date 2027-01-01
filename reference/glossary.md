# Glossary

Plain meanings for words people use without explaining. Each is one or two sentences, so follow the links when you need more.

## Machine learning

| Word | Meaning |
| --- | --- |
| **Baseline** | The simple solution you must beat, such as always guessing the average |
| **Batch** | The small group of examples used for one training step |
| **Calibration** | Whether "70% sure" is right about 70% of the time |
| **Cross-validation** | Testing several times on different parts of the data and averaging |
| **Drift** | Production data slowly becoming different from training data |
| **Ensemble** | Several models combined |
| **Epoch** | One full pass through the training data |
| **Feature** | One input column, such as age |
| **Ground truth** | The correct answers you compare with |
| **Hyperparameter** | A setting you choose, such as tree depth. The model doesn't learn it |
| **Inference** | Using a trained model to make predictions |
| **Label** | The answer you want to predict |
| **Leakage** | Training with information you won't have in real use ([lesson 4](../lessons/04-honest-evaluation.md)) |
| **Loss** | A number for how wrong the model is. Training tries to lower it |
| **Overfitting** | Memorising training data and doing badly on new data |
| **Parameter** | A number the model learns, such as a weight |
| **Regularisation** | Discouraging a model from becoming too complex |

## Deep learning and LLMs

| Word | Meaning |
| --- | --- |
| **Agent** | A model in a loop that chooses which tools to use ([lesson 11](../lessons/11-agents.md)) |
| **Attention** | How a model decides which other tokens matter ([lesson 8](../lessons/08-attention.md)) |
| **Chunk** | A piece of a document stored for search |
| **Context window** | How much text a model can handle at once |
| **Distillation** | Training a small model to copy a large one |
| **Embedding** | A list of numbers for meaning. Similar things have similar numbers |
| **Fine-tuning** | Continuing to train an existing model on your examples |
| **Golden set** | Trusted test questions with known answers |
| **Grounding** | Tying an answer to supplied sources |
| **Guardrail** | A check in code that limits what a system can do |
| **Hallucination** | A confident answer that isn't true or isn't in the sources |
| **Logits** | Raw scores before they become probabilities |
| **LoRA** | Cheap fine-tuning that trains small added matrices |
| **MCP** | A standard way to connect AI apps to tools and data |
| **Mixture of experts** | A model that uses only some of its parts for each token |
| **Prompt injection** | Text that tricks a model into following an attacker's instructions |
| **Quantisation** | Storing weights with fewer bits to save memory |
| **RAG** | Finding relevant documents first, then answering from them ([lesson 9](../lessons/09-rag.md)) |
| **Reranker** | A slower, more accurate model that reorders search results |
| **Temperature** | How adventurous the choice of the next token is |
| **Token** | A piece of text, often part of a word |
| **Trace** | A record of every step a system took for one request |

## Shipping

| Word | Meaning |
| --- | --- |
| **API** | A way for programs to ask each other for things |
| **Canary release** | Giving a new version to a few users first |
| **CI/CD** | Testing and releasing automatically when code changes |
| **Container** | A running package with your code and everything it needs |
| **Endpoint** | One address of an API, such as `/predict` |
| **Idempotent** | Safe to repeat: doing it twice has the same effect as once |
| **Latency** | How long one request takes |
| **p95** | The time that 95% of requests stay under |
| **Rate limit** | The most requests allowed in a period |
| **Rollback** | Going back to the previous version |
| **Schema** | The agreed shape of data: its fields and types |
| **Shadow mode** | Running a new version on real traffic without showing its answers |
| **Throughput** | How many requests are handled per second |
