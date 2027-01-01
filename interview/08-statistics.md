# Statistics and probability

Common in ML engineer and data scientist interviews. Work the sums on paper first.

## Probability

### You flip a fair coin three times. What is the chance of at least one head?

<details>
<summary>Answer</summary>

Use the opposite event, which is usually easier. The chance of no heads is (1/2)³ = 1/8. So at least one head is 1 − 1/8 = **7/8**.

Whenever you hear "at least one", think "one minus none".

</details>

### A test catches 99% of cases and has a 5% false alarm rate. 1 in 1,000 people has the disease. You test positive. What is the chance you have it?

<details>
<summary>Answer</summary>

Count 100,000 people. 100 are sick and 99 test positive. 99,900 are healthy and 5% of them, 4,995, also test positive.

99 / (99 + 4,995) = **about 1.9%**.

The disease is so rare that false alarms swamp the real cases. A second independent test helps a lot. ML has the same problem: rare events make precision hard.

</details>

### What does it mean for two events to be independent?

<details>
<summary>Answer</summary>

Knowing one tells you nothing about the other, so P(A and B) = P(A) × P(B). Two coin flips are independent. Rain today and rain tomorrow usually aren't.

Don't confuse this with "can't happen together". Mutually exclusive events are strongly dependent: if one happens, the other can't.

</details>

### What is the expected value, and where do you use it in ML?

<details>
<summary>Answer</summary>

The long-run average: each outcome times its probability, added up. A bet that wins 10 with probability 0.3 and loses 2 with probability 0.7 is worth 3 − 1.4 = **1.6** on average.

In ML, use it to pick thresholds. If a missed fraud costs 100 and a check costs 5, check a payment when its fraud probability times 100 is more than 5, so above 5%. This needs calibrated probabilities.

</details>

## Statistics

### What is the central limit theorem, in simple terms?

<details>
<summary>Answer</summary>

Take many samples and average each one. Those **averages** form a bell curve as samples get larger, even if the original data doesn't look like one (it must have a finite variance). That is why we can put error bars on a mean or a conversion rate. It does **not** say that large datasets become normally distributed.

</details>

### What is the difference between standard deviation and standard error?

<details>
<summary>Answer</summary>

**Standard deviation** is how spread out the individual values are. **Standard error** is how uncertain your estimate of the average is, and equals the standard deviation divided by √n.

Collect more data and the standard deviation stays about the same, while the standard error shrinks. To halve the error you need four times the data.

</details>

### What does a 95% confidence interval mean?

<details>
<summary>Answer</summary>

If you repeated the whole study many times and built an interval each time, about 95% of those intervals would contain the true value. It is the **method** that is right 95% of the time. Strictly, it isn't "a 95% chance that the truth is in this one", although people often say that.

</details>

### Explain type I and type II errors.

<details>
<summary>Answer</summary>

- **Type I:** a false alarm. You claim an effect that isn't there. Its rate is the significance level, often 5%.
- **Type II:** a miss. There is an effect and you don't find it. **Power** is 1 minus this rate, often set to 80%.

A smoke alarm going off over toast is type I. Silence during a fire is type II.

</details>

### Correlation is not causation. Give an example and a way to test causation.

<details>
<summary>Answer</summary>

Ice cream sales and drownings rise together because of hot weather, a **confounder**. To test causation, run a randomised experiment: random groups differ, on average, only in the thing you changed. When that isn't possible, methods such as difference-in-differences can help, but they rest on assumptions you must defend.

</details>

### How do you run an A/B test properly?

<details>
<summary>Answer</summary>

1. Choose **one** main metric and the smallest improvement worth having.
2. Calculate the number of users needed **before** starting.
3. Assign users at random, and keep each user in the same group.
4. Run for the planned time, covering full weeks.
5. Check that the group sizes match the plan. If not, something is broken.
6. Report the lift with its interval, and check guardrails such as speed and refunds.

</details>

### Why shouldn't you stop an A/B test as soon as it becomes significant?

<details>
<summary>Answer</summary>

The p-value wanders while data arrives. If you look every day and stop at the first p < 0.05, you will declare far more than 5% false wins. Like flipping a coin until you happen to be ahead and then saying it's lucky. Fix the sample size in advance, or use a sequential method designed for repeated looks.

</details>

### You test 20 metrics and one is significant at 5%. Should you celebrate?

<details>
<summary>Answer</summary>

No. With 20 independent tests and no real effect, the chance of at least one false alarm is 1 − 0.95²⁰ ≈ **64%**. Name one main metric in advance, correct for multiple tests (for example with Bonferroni), or treat it as an idea for the next experiment.

</details>

### When is the median better than the mean?

<details>
<summary>Answer</summary>

When data is skewed or has extreme values, such as incomes, house prices and response times. One billionaire walking into a café changes the mean income enormously and the median hardly at all. Use the mean when the total matters, such as average revenue per user.

</details>

### What is selection bias? Give an ML example.

<details>
<summary>Answer</summary>

Your data isn't a fair sample of the cases you will meet. Classic example: a loan model trained only on people who were **given** loans. It has never seen what happens to those who were refused, yet it must score everybody. Ask how each row came to be in the table, and which rows never had the chance.

</details>
