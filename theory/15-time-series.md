# Time series: learning from the past

> **In one line:** to guess tomorrow, separate the trend, the season and the noise, and never let the model peek at the future.

**Level:** easy. **Time:** 7 minutes.

Shops, power companies, hospitals and farms all need forecasts. It is one of the most useful and least glamorous skills in ML.

## What makes it different

In most ML problems the rows are independent, so you can shuffle them. Here **order is everything**. Monday affects Tuesday. Shuffle the days and you train on the future.

## Take the series apart

Ice cream sales are made of:

- **Trend:** slowly growing as the town grows
- **Seasonality:** a pattern that repeats, high in summer and at weekends
- **Events:** a festival, a strike
- **Noise:** what nobody can predict

![Twelve weeks of simulated sales, split into a rising trend, a repeating weekly pattern and noise](../figures/sales-parts.svg)

If the summer peak grows along with the trend, the parts **multiply** instead of adding. Taking logs turns that back into adding.

## Beat the lazy forecasts first

| Baseline | Says |
| --- | --- |
| **Naive** | Tomorrow will be like today |
| **Seasonal naive** | Next Monday will be like last Monday |
| **Moving average** | Like the average of the last few weeks |

These are embarrassingly hard to beat. Two weeks of sales in a shop that is busy at weekends:

```python
>>> week1 = [20, 22, 21, 23, 30, 50, 48]
>>> week2 = [21, 23, 22, 24, 31, 52, 49]
>>> def mae(forecast):
...     return round(sum(abs(f - y) for f, y in zip(forecast, week2)) / 7, 1)
>>> mae([week1[-1]] + week2[:-1])        # naive: same as yesterday
9.0
>>> mae(week1)                           # seasonal naive: same as last week
1.1
```

If your neural network can't beat "same as last week", you don't have a model yet.

## Classic methods

**Exponential smoothing:** a weighted average in which recent days count more. Like your opinion of a restaurant: last month's meal matters more than one from five years ago.

```python
>>> def smooth(values, alpha):
...     level = values[0]
...     for v in values[1:]:
...         level = alpha * v + (1 - alpha) * level
...     return round(level, 1)
>>> sales = [20, 20, 20, 40]             # a sudden jump on the last day
>>> smooth(sales, alpha=0.2), smooth(sales, alpha=0.8)
(24.0, 36.0)
```

Small alpha stays calm. Large alpha reacts quickly, and also reacts to noise.

**ARIMA**, in plain words:

- **AR:** today depends on recent values
- **I:** work with the *changes*, to remove a trend
- **MA:** correct using recent mistakes

It wants the series to be **stationary**: its average and spread shouldn't drift over time. Taking differences often achieves that.

## Machine learning on time series

Turn the problem into a table and use boosting. Useful columns:

- **Lags:** sales 1, 7 and 28 days ago
- **Rolling:** the average of the last 7 days
- **Calendar:** weekday, month, holiday, payday
- **Known future:** planned discounts

**The trap:** forecasting 14 days ahead, "yesterday's sales" won't exist for day 14. Only use lags at least as old as your horizon, or predict step by step. Rolling averages must end **before** the day you predict.

Trees have another limit: they can't predict above the highest value they have seen. With a strong trend, predict the *change* instead.

**Deep learning and pretrained forecasting models** help most when you have many related series. Simple linear models are surprisingly strong here, so always include one in your comparison.

## Test it like real life

```text
Train [Jan──────Jun]  Test [Jul]
Train [Jan─────────Jul]  Test [Aug]
Train [Jan────────────Aug]  Test [Sep]
```

This is **backtesting**. Leave a gap if data arrives late in real life.

## Measuring

- **MAE:** typical error in real units. A good first choice.
- **MAPE:** a percentage. It explodes when the true value is near zero, and it prefers forecasts that are too low.
- **MASE:** your error divided by the naive forecast's. Below 1 means you beat it.

## One number isn't enough

"Order 100" is less useful than "between 80 and 130, nine times out of ten". For medicine, running out is worse than having extra, so you order near the **high** end. **Quantile forecasts** give exactly that.

## Say it in an interview

> "I split by time and backtest over several periods. I start with seasonal naive, then try boosting with lags and calendar features, and only use lags available at prediction time. I report MAE and MASE, with intervals, because the business decision usually depends on the risk."

## Check yourself

1. Why is a random split wrong here?
2. You forecast 7 days ahead. Can you use yesterday's sales as a feature?
3. Your MASE is 1.3. What do you tell your manager?

<details>
<summary>Answers</summary>

1. The model would train on days after the ones it is tested on.
2. Not for day 7. At that time the newest known value is 7 days old.
3. The model is worse than simply repeating past values, so we shouldn't use it yet.

</details>

**Next:** [Recommendations and ranking](16-recommendations.md)
