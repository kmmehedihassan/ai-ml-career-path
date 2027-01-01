# Coding interview patterns

You don't need 500 problems. Most easy and medium questions are one of about ten patterns in disguise. Learn to recognise the pattern and the code follows.

## Spot the pattern

| The question says | Try | Typical cost |
| --- | --- | --- |
| "Find a pair", "seen before", "count" | Hash map or set | O(n) |
| "Longest or shortest substring/subarray" | Sliding window | O(n) |
| "Sorted array", "find the first" | Binary search | O(log n) |
| "Pair in a sorted array", "remove in place" | Two pointers | O(n) |
| "Top k", "k largest" | Heap | O(n log k) |
| "Overlapping ranges" | Sort, then sweep | O(n log n) |
| "Matching brackets", "undo" | Stack | O(n) |
| "Shortest path", "fewest steps" on a grid or graph | Breadth-first search | O(nodes + edges) |
| "All combinations" | Backtracking | Exponential |
| "Number of ways", "minimum cost" with overlapping choices | Dynamic programming | Often O(n) or O(n²) |

## Guess the expected speed from the input size

| Largest input | Usually fast enough |
| --- | --- |
| 20 | O(2ⁿ) |
| 1,000 | O(n²) |
| 100,000 | O(n log n) |
| 10,000,000 | O(n) |

## Three templates to know by heart

**Sliding window.** The longest run with a sum of at most `limit`, for non-negative numbers:

```python
def longest_run(numbers, limit):
    start = total = best = 0
    for end, n in enumerate(numbers):
        total += n
        while total > limit:          # shrink until the window is valid
            total -= numbers[start]
            start += 1
        best = max(best, end - start + 1)
    return best
```

**Binary search.** The first position where the value is at least `target`:

```python
def first_at_least(numbers, target):
    low, high = 0, len(numbers)
    while low < high:
        mid = (low + high) // 2
        if numbers[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low
```

**Breadth-first search.** The fewest steps between two points in a graph:

```python
from collections import deque

def fewest_steps(graph, start, goal):
    queue, seen = deque([(start, 0)]), {start}
    while queue:
        node, steps = queue.popleft()
        if node == goal:
            return steps
        for neighbour in graph[node]:
            if neighbour not in seen:
                seen.add(neighbour)       # mark when adding, not when removing
                queue.append((neighbour, steps + 1))
    return None
```

## ML-flavoured coding

ML interviews often ask you to write a small algorithm with NumPy. These are in this repo with tests:

| Asked for | Practise |
| --- | --- |
| k-means | [Exercise 08](../exercises/starter/ex08_kmeans.py) |
| Logistic regression | [Exercise 06](../exercises/starter/ex06_logistic_regression.py) |
| Softmax and attention | [09](../exercises/starter/ex09_softmax.py), [10](../exercises/starter/ex10_attention.py) |
| ROC AUC, precision, recall | [Exercise 03](../exercises/starter/ex03_metrics.py) |
| Top-k similarity search | [Exercise 11](../exercises/starter/ex11_retrieval.py) |
| A tokenizer | [Exercise 15](../exercises/starter/ex15_bpe.py) |
| A cache, or retries with backoff | [Exercise 19](../exercises/starter/ex19_reliability.py) |
| An agent loop | [Exercise 12](../exercises/starter/ex12_agent_loop.py) |
| General patterns | [Exercise 13](../exercises/starter/ex13_coding_patterns.py) |

## When your mind goes blank

1. Solve a tiny example by hand and watch what **you** do. That is often the algorithm.
2. Say the slow solution out loud. A working slow answer beats an unfinished clever one.
3. Ask: "what am I calculating again and again?" Store it.
4. Ask for a hint. Using a hint well is a good signal, and ten silent minutes isn't.

## A practice routine

One problem a day for six weeks beats forty in a weekend.

- Limit yourself to 30 minutes, then read a solution.
- Write down the **pattern** and the clue you missed, not the code.
- Solve it again after 2 days and after 2 weeks.
