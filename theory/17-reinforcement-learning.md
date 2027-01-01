# Reinforcement learning

> **In one line:** try things, collect rewards, and do more of what worked.

**Level:** medium. **Time:** 8 minutes.

## Training a puppy

Nobody hands a puppy a list of correct answers. It tries something, sometimes gets a treat, and slowly learns. The treat may come late, so it must work out *which* action earned it.

| Word | For the puppy | For a game |
| --- | --- | --- |
| **Agent** | The puppy | The player |
| **Environment** | The house and you | The game |
| **State** | What it sees now | The screen |
| **Action** | Sit, bark | Left, jump |
| **Reward** | A treat | Points |
| **Policy** | Its habits: what to do when | The strategy |

**How it differs from supervised learning:** there is no right answer given, only a score. And your actions change what you see next.

## Explore or exploit?

You have a favourite restaurant. Go again (**exploit**), or try a new one that could be better or worse (**explore**)? Always exploit and you may miss the best place in town. Always explore and you eat many bad dinners.

**Epsilon-greedy** is the simplest answer: usually choose the best so far, and sometimes, say 10% of the time, choose at random. Here are three buttons with hidden success rates of 20%, 50% and 70%:

```python
>>> import random
>>> def play(explore, rounds=2000, chances=(0.2, 0.5, 0.7)):
...     rng = random.Random(1)
...     wins, tries = [0, 0, 0], [1, 1, 1]
...     total = 0
...     for _ in range(rounds):
...         if rng.random() < explore:
...             b = rng.randrange(3)
...         else:
...             b = max(range(3), key=lambda i: wins[i] / tries[i])
...         won = rng.random() < chances[b]
...         wins[b] += won; tries[b] += 1; total += won
...     return round(total / rounds, 2)
>>> play(explore=0.0), play(explore=0.1), play(explore=1.0)
(0.2, 0.68, 0.46)
```

Never exploring got stuck on a bad button. Always exploring wastes effort. A little exploration wins.

![Average reward over 2,000 tries. Exploring 10% of the time nears the best possible 70%. Never exploring stays near 20%](../figures/bandit.svg)

This one-step version is called a **multi-armed bandit**. Companies use it to choose headlines and offers, because it sends more people to the better option *while* it learns, unlike a fixed A/B test.

## Rewards later: the discount

Would you like 100 now, or 100 in a year? Now. RL does the same: a reward `t` steps away is multiplied by `gamma ** t`.

```python
>>> [round(100 * gamma ** 10) for gamma in (0.5, 0.9, 0.99)]     # worth of 100, ten steps away
[0, 35, 90]
```

A low gamma is impatient. A high gamma plans ahead.

## Learning values: Q-learning

Keep a table: *in this state, how good is each action in the long run?* After each move, nudge the entry:

`new = old + step size × (reward + gamma × best value of next state − old)`

In words: move your opinion a little towards what just happened plus what now looks possible.

A corridor with five rooms, where the prize is in the last one. At first the agent knows nothing:

```python
>>> Q = [[0.0, 0.0] for _ in range(5)]          # left, right
>>> rng = random.Random(0)
>>> for episode in range(200):
...     room = 0
...     while room != 4:
...         action = rng.randrange(2)
...         new = max(room - 1, 0) if action == 0 else room + 1
...         reward = 1.0 if new == 4 else 0.0
...         Q[room][action] += 0.5 * (reward + 0.9 * max(Q[new]) - Q[room][action])
...         room = new
>>> [round(max(q), 2) for q in Q[:4]]
[0.73, 0.81, 0.9, 1.0]
>>> ["right" if q[1] > q[0] else "left" for q in Q[:4]]
['right', 'right', 'right', 'right']
```

It moved at random and still learned to go right. Look at the values: the prize "leaks" backwards, and each room further away is worth 0.9 of the next.

With a screen of pixels there are far too many states for a table, so a neural network estimates the values. That is a **DQN**, which learned to play Atari games.

## Learning the policy directly

Instead of values, adjust the strategy itself: make actions that led to good results more likely. These are **policy gradient** methods. **PPO** adds a safety rule, *don't change too much at once*, which keeps training stable.

**Actor-critic** mixes both: an actor chooses, and a critic says how good that was.

## Where you will meet it

- **LLM training:** learning from human preferences and from checkable answers ([page 12](12-how-an-llm-is-made.md))
- Robots, games, chip layout, cooling data centres
- Bandits for content and prices

**Be honest about it:** RL needs huge numbers of tries, is sensitive to settings, and can't easily practise in the real world. If you have labelled data, use supervised learning.

## Be careful what you reward

A boat-racing agent was rewarded for points along the way, so it drove in circles collecting them and never finished the race. This is **reward hacking**. The agent did what you *said*, not what you *meant*.

## Say it in an interview

> "RL learns a policy that maximises long-term discounted reward through trial and error. The core tension is exploration against exploitation. In industry I'd reach for bandits first, because full RL needs a good simulator or a very large number of interactions."

## Check yourself

1. What is the difference between a reward and a label?
2. When would you choose a bandit over an A/B test?
3. You reward a support bot for short conversations. What could go wrong?

<details>
<summary>Answers</summary>

1. A label says what the right answer was. A reward only says how good your action was.
2. When you want to lose less while learning, and don't need a precise estimate for every option.
3. It could end chats quickly without helping anybody.

</details>

**Next:** [Responsible AI](18-responsible-ai.md)
