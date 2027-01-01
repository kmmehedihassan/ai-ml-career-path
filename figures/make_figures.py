"""Draw every figure in the guides, in a light and a dark version.

    pip install -r examples/requirements.txt matplotlib
    python figures/make_figures.py            all figures
    python figures/make_figures.py descent    only names containing "descent"

Curves come from real calculations. The few that only illustrate an idea say
so inside the picture.
"""

import math
import sys
from dataclasses import replace
from pathlib import Path

import matplotlib

matplotlib.use("svg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap

HERE = Path(__file__).resolve().parent
for font in (HERE / "fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(str(font))
    # The weight is in the file name, because the font's own name hides it.
    fonts = font_manager.fontManager.ttflist
    fonts[-1] = replace(fonts[-1], name="Hind Siliguri", weight=int(font.stem.rsplit("-", 1)[1]))

LIGHT = dict(page="#ffffff", text="#1c2540", soft="#51597a", rule="#d5dff0", blue="#3059cf",
             red="#d6334a", gold="#c98500", wash="#eef3fc", marker="#ffe35a")
DARK = dict(page="#141c30", text="#e8edfa", soft="#a9b4d0", rule="#2c3a5c", blue="#5b82f0",
            red="#e8566b", gold="#b98300", wash="#1c2742", marker="#8a7420")
C = dict(LIGHT)
FIGURES = []


def figure(width=7.2, height=3.6, panels=1, **grid):
    """Register a drawing function. It receives its axes."""
    def register(draw):
        FIGURES.append((draw.__name__.replace("_", "-"), draw, (width, height), panels, grid))
        return draw
    return register


def build(only=""):
    for mode, colours in (("", LIGHT), ("-dark", DARK)):
        C.update(colours)
        plt.rcParams.update({
            "font.family": "Hind Siliguri", "font.size": 12, "svg.hashsalt": "figures",
            "figure.facecolor": C["page"], "axes.facecolor": C["page"], "savefig.facecolor": C["page"],
            "text.color": C["text"], "axes.labelcolor": C["soft"], "axes.edgecolor": C["rule"],
            "xtick.color": C["soft"], "ytick.color": C["soft"], "axes.titlecolor": C["text"],
            "axes.titleweight": 600, "axes.titlesize": 13, "axes.titlelocation": "left",
            "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
            "axes.grid.axis": "y", "grid.color": C["rule"], "grid.linewidth": 0.8, "axes.axisbelow": True,
            "lines.linewidth": 2.2, "lines.solid_capstyle": "round", "xtick.major.size": 0, "ytick.major.size": 0,
        })
        for name, draw, size, panels, grid in FIGURES:
            if only not in name:
                continue
            fig, axes = plt.subplots(1, panels, figsize=size, **grid)
            draw(axes)
            fig.tight_layout(w_pad=2.2)
            fig.savefig(HERE / f"{name}{mode}.svg", metadata={"Date": None})
            plt.close(fig)


def note(ax, x, y, text, colour="text", **kw):
    kw.setdefault("fontsize", 12)
    ax.text(x, y, text, color=C[colour], **kw)


def dots(ax, x, y, colour, size=60, **kw):
    ax.scatter(x, y, s=size, color=C[colour], edgecolor=C["page"], linewidth=1.5, zorder=3, **kw)


def bars(ax, labels, values, colours="blue", fmt="{:g}", height=0.5, room=1.18):
    """Horizontal bars with the value at the end of each."""
    colours = [colours] * len(values) if isinstance(colours, str) else colours
    ys = np.arange(len(values))[::-1]
    ax.barh(ys, values, height=height, color=[C[c] for c in colours])
    ax.set_yticks(ys, labels, color=C["text"])
    ax.set_xlim(0, max(values) * room)
    ax.set_xticks([])
    ax.grid(False)
    ax.spines["bottom"].set_visible(False)
    for y, v in zip(ys, values):
        ax.text(v + max(values) * 0.015, y, fmt.format(v), va="center")


def plain(ax):
    ax.set_xticks([]), ax.set_yticks([])
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)


def blues():
    return LinearSegmentedColormap.from_list("blues", [C["page"], C["blue"]])


# ---------------------------------------------------------------- starting out

@figure(8.6, 4.2)
def learning_curve(ax):
    weeks = [1, 2.5, 4, 6, 8, 10.5, 13, 16, 17.5, 20, 23, 26, 28, 30, 33, 34.5, 36]
    feel = [45, 62, 34, 46, 62, 38, 52, 70, 42, 58, 76, 70, 58, 74, 82, 60, 88]
    fine = np.linspace(1, 36, 400)
    from scipy.interpolate import PchipInterpolator
    ax.plot(fine, 4 + 88 * ((fine - 1) / 35) ** 0.95, color=C["blue"])
    ax.plot(fine, PchipInterpolator(weeks, feel)(fine), color=C["red"])
    note(ax, 13.6, 20, "What you can really do", weight=600)
    note(ax, 4.9, 69, "How it feels", weight=600)
    for x, y, t in [(4, 34, "Syntax and\nerrors"), (10.5, 38, "The maths\narrives"), (17.5, 42, "Backprop"),
                    (28, 58, "Your laptop is\nnot a server"), (34.5, 60, "Interviews")]:
        ax.plot([x, x], [y, 101], color=C["soft"], lw=0.8)
        dots(ax, x, y, "red")
        note(ax, x, 104, t, "soft", ha="center", va="bottom", fontsize=11, linespacing=1.1)
    ax.set(ylim=(0, 124), xlim=(0, 37), yticks=[], xlabel="Week")
    ax.set_xticks([1, 8, 16, 20, 26, 30, 36])
    ax.grid(False)
    ax.set_title("Skill grows steadily. Confidence doesn't. (An illustration, not measured data)")


@figure(7.2, 2.3)
def study_week(ax):
    bars(ax, ["Learn: watch or read", "Build: type it yourself", "Explain: in your own words"], [4, 5, 1],
         ["blue", "gold", "red"], "{:g} h")
    ax.set_title("Ten hours a week: most of it is building")


@figure(7.6, 3.7)
def forgetting_curve(ax):
    days = np.linspace(0, 30, 600)
    once = 100 * np.exp(-days / 4)
    reviewed, last, strength = [], 0, 4
    for d in days:
        for r in (1, 7, 21):
            if last < r <= d:
                last, strength = r, strength * 2.6
        reviewed.append(100 * math.exp(-(d - last) / strength))
    ax.plot(days, once, color=C["red"])
    ax.plot(days, reviewed, color=C["blue"])
    note(ax, 8.5, 19, "Read once", weight=600)
    note(ax, 9.2, 47, "Reviewed on days 1, 7 and 21", weight=600)
    ax.set(ylim=(0, 104), xlim=(0, 30), xlabel="Days", ylabel="Remembered, %", yticks=[0, 50, 100])
    ax.set_title("Each review makes the memory last longer (an illustration)")


@figure(7.2, 4.0)
def skills_in_job_posts(ax):
    bars(ax, ["Python", "LLMs", "RAG", "Machine learning", "AWS", "APIs", "CI/CD", "PyTorch", "SQL", "Docker"],
         [71, 66, 40, 38, 37, 33, 24, 23, 19, 18], fmt="{:g}%", height=0.55)
    ax.set_title("Skills named in 3,449 AI engineer job posts, May 2026")


# --------------------------------------------------------------------- lessons

@figure(8.4, 3.0, 3)
def cosine_arrows(axes):
    for ax, a, b, t in zip(axes, [(1, 2), (1.9, 0), (1.9, 0)], [(0.5, 1), (0, 1.9), (-1.9, 0)],
                           ["Same direction: 1", "Unrelated: 0", "Opposite: −1"]):
        for v, c, w in ((a, "blue", 3), (b, "red", 3)):
            ax.annotate("", v, (0, 0), arrowprops=dict(arrowstyle="-|>", color=C[c], lw=w, mutation_scale=16))
        ax.set(xlim=(-2.2, 2.2), ylim=(-0.4, 2.3), aspect="equal")
        plain(ax)
        ax.set_title(t, loc="center")


@figure(7.6, 3.9)
def bayes_people(ax):
    kinds = ["red"] * 9 + ["soft"] * 1 + ["gold"] * 89 + ["rule"] * 901
    x, y = np.arange(1000) % 50, 19 - np.arange(1000) // 50
    for kind in dict.fromkeys(kinds):
        chosen = np.array(kinds) == kind
        ax.plot(x[chosen], y[chosen], ls="", marker="o", ms=4.6, mew=0, color=C[kind])
    plain(ax)
    ax.set(xlim=(-1, 50), ylim=(-5.4, 20.5))
    for i, (c, t) in enumerate([("red", "9 sick, test positive"), ("gold", "89 healthy, test positive"),
                                ("soft", "1 sick, missed"), ("rule", "901 healthy, test negative")]):
        px, py = (0, 26)[i % 2], (-2.2, -4.4)[i // 2]
        ax.scatter(px, py, s=40, color=C[c])
        note(ax, px + 1, py, t, va="center")
    ax.set_title("1,000 people tested: most positives are false alarms")


@figure(7.2, 4.0)
def descent_path(ax):
    w = np.linspace(-0.3, 4.3, 200)
    ax.plot(w, 2.5 * (w - 2) ** 2, color=C["soft"], lw=1.6)
    path = [0.0]
    for _ in range(5):
        path.append(path[-1] - 0.1 * 5 * (path[-1] - 2))
    path = np.array(path)
    ax.plot(path, 2.5 * (path - 2) ** 2, color=C["blue"])
    dots(ax, path, 2.5 * (path - 2) ** 2, "blue", 75)
    note(ax, 0.12, 10.1, "Start: w = 0, loss 10", weight=600)
    note(ax, 1.14, 2.9, "Step 1")
    note(ax, 2, -1.0, "Best: w = 2", ha="center", weight=600)
    ax.set(xlabel="The weight, w", ylabel="Loss", ylim=(-1.6, 12), xlim=(-0.4, 4.4), yticks=[0, 5, 10])
    ax.set_title("Each step follows the slope downhill, and steps shrink near the bottom")


@figure(8.6, 3.3, 3)
def learning_rates(axes):
    for ax, lr, t, c in zip(axes, [0.01, 0.1, 0.42], ["Too small: 0.01", "Good: 0.1", "Too large: 0.42"], ["gold", "blue", "red"]):
        w, losses = 0.0, []
        for _ in range(16):
            losses.append(2.5 * (w - 2) ** 2)
            w -= lr * 5 * (w - 2)
        ax.plot(losses, color=C[c])
        ax.set(ylim=(0, 42), xlim=(0, 15), xlabel="Step", yticks=[0, 10, 20, 30, 40], xticks=[0, 5, 10, 15])
        ax.set_title(t)
    axes[0].set_ylabel("Loss")


def _scores():
    rng = np.random.default_rng(3)
    return rng.beta(2.2, 5, 4000), rng.beta(5, 2.6, 1000)     # normal mail, spam


@figure(8.6, 3.5, 2)
def threshold_tradeoff(axes):
    fine, spam = _scores()
    bins = np.linspace(0, 1, 34)
    axes[0].hist(fine, bins, color=C["blue"], alpha=0.55)
    axes[0].hist(spam, bins, color=C["red"], alpha=0.7)
    axes[0].axvline(0.5, color=C["soft"], ls=(0, (5, 3)), lw=1.4)
    note(axes[0], 0.02, 345, "Normal mail", weight=600)
    note(axes[0], 0.74, 105, "Spam", weight=600)
    note(axes[0], 0.515, 345, "Cut at 0.5", "soft")
    axes[0].set(xlabel="Model score", ylabel="Emails", ylim=(0, 385), yticks=[0, 150, 300])
    axes[0].set_title("The two groups overlap (simulated)")
    ts = np.linspace(0.02, 0.93, 80)
    tp = np.array([(spam >= t).sum() for t in ts])
    fp = np.array([(fine >= t).sum() for t in ts])
    axes[1].plot(ts, tp / (tp + fp), color=C["blue"])
    axes[1].plot(ts, tp / len(spam), color=C["red"])
    note(axes[1], 0.13, 0.11, "Precision", weight=600)
    note(axes[1], 0.24, 1.02, "Recall", weight=600)
    axes[1].set(xlabel="Threshold", ylim=(0, 1.1), yticks=[0, 0.5, 1])
    axes[1].set_title("Raising the bar trades one for the other")


@figure(7.4, 3.4)
def leakage_accuracy(ax):
    def accuracy(leak, seed):
        rng = np.random.default_rng(seed)
        X, y = rng.normal(size=(50, 5000)), np.array([-1, 1] * 25)
        train, test = np.arange(30), np.arange(30, 50)
        rows = np.arange(50) if leak else train
        strength = X[rows].T @ y[rows]
        best = np.argsort(-np.abs(strength))[:10]
        return 100 * np.mean(np.sign(X[test][:, best] @ np.sign(strength[best])) == y[test])
    rng = np.random.default_rng(0)
    for row, leak, c in ((1, True, "red"), (0, False, "blue")):
        scores = np.array([accuracy(leak, s) for s in range(50)])
        ax.scatter(scores + rng.uniform(-0.9, 0.9, 50), row + rng.uniform(-0.16, 0.16, 50), s=34, color=C[c], alpha=0.7, lw=0)
        note(ax, scores.mean(), row + 0.27, f"average {scores.mean():.0f}%", ha="center", weight=600,
             bbox=dict(facecolor=C["page"], edgecolor="none", pad=2))
    ax.axvline(50, color=C["soft"], ls=(0, (5, 3)), lw=1.4)
    note(ax, 50.8, 1.42, "Pure guessing: 50%", "soft")
    ax.set_yticks([1, 0], ["Chose columns\nusing all the data", "Chose columns\nfrom training data"], color=C["text"])
    ax.set(ylim=(-0.45, 1.6), xlim=(18, 103), xlabel="Accuracy on random numbers, 50 repeats")
    ax.set_xticks([25, 50, 75, 100], ["25%", "50%", "75%", "100%"])
    ax.grid(False)
    ax.set_title("Leakage turns noise into a wonderful score")


def _curve_data():
    rng = np.random.default_rng(4)
    x, xv = np.sort(rng.uniform(0, 1, 18)), np.sort(rng.uniform(0.02, 0.98, 200))
    f = lambda v: np.sin(2 * np.pi * v)
    return x, f(x) + rng.normal(0, 0.25, 18), xv, f(xv) + rng.normal(0, 0.25, 200)


@figure(7.4, 3.8)
def complexity_curve(ax):
    x, y, xv, yv = _curve_data()
    ds, tr, va = range(1, 12), [], []
    for d in ds:
        p = np.polynomial.Polynomial.fit(x, y, d)
        tr.append(np.mean((p(x) - y) ** 2) ** 0.5)
        va.append(np.mean((p(xv) - yv) ** 2) ** 0.5)
    best = int(np.argmin(va)) + 1
    ax.axvline(best, color=C["soft"], ls=(0, (5, 3)), lw=1.4)
    ax.plot(ds, tr, color=C["blue"])
    ax.plot(ds, va, color=C["red"])
    top = 1.0
    ax.set(ylim=(0, top), xlim=(1, 11), xlabel="Model flexibility (polynomial degree)", ylabel="Error", yticks=[0, 0.5, 1])
    note(ax, 8.2, 0.05, "Training error", weight=600)
    note(ax, 7.0, 0.86, "New data", weight=600, ha="right")
    note(ax, 1.15, 0.80, "Too simple", "soft")
    note(ax, best + 0.12, 0.93, "Just right", "soft", va="center")
    ax.set_title("Training error keeps falling. Error on new data turns back up")


@figure(7.2, 3.6)
def crowd_vote(ax):
    ns = np.arange(1, 102, 2)
    for p, c in ((0.7, "blue"), (0.6, "gold"), (0.45, "red")):
        acc = [100 * sum(math.comb(int(n), k) * p**k * (1 - p)**(int(n) - k) for k in range(int(n) // 2 + 1, int(n) + 1)) for n in ns]
        ax.plot(ns, acc, color=C[c])
        note(ax, 103, {0.7: 103, 0.6: 91}.get(p, acc[-1]), f"each right {p:.0%}", va="center")
    ax.set(xlim=(1, 101), ylim=(0, 106), xlabel="Independent voters", ylabel="Majority is right, %", yticks=[0, 50, 100])
    ax.set_title("A crowd beats its members, if each is better than a coin")


@figure(9.0, 3.1, 3, sharey=True)
def boosting_rounds(axes):
    from sklearn.tree import DecisionTreeRegressor
    rng = np.random.default_rng(1)
    x = np.sort(rng.uniform(0, 1, 70))
    y = np.sin(2 * np.pi * x) + rng.normal(0, 0.15, 70)
    grid = np.linspace(0, 1, 400)
    pred, gpred, done = np.full(70, y.mean()), np.full(400, y.mean()), 0
    for ax, rounds in zip(axes, (1, 5, 40)):
        while done < rounds:
            tree = DecisionTreeRegressor(max_depth=2).fit(x[:, None], y - pred)
            pred = pred + 0.3 * tree.predict(x[:, None])
            gpred = gpred + 0.3 * tree.predict(grid[:, None])
            done += 1
        ax.scatter(x, y, s=16, color=C["soft"], alpha=0.6, lw=0)
        ax.plot(grid, gpred, color=C["blue"])
        ax.set(xticks=[], yticks=[])
        ax.grid(False)
        ax.set_title(f"{rounds} tree{'s' * (rounds > 1)}")


@figure(8.6, 3.0, 3, sharey=True)
def activations(axes):
    z = np.linspace(-4, 4, 300)
    gelu = z * 0.5 * (1 + np.vectorize(math.erf)(z / math.sqrt(2)))
    for ax, v, t in zip(axes, (np.maximum(0, z), gelu, 1 / (1 + np.exp(-z))), ("ReLU", "GELU", "Sigmoid")):
        ax.axvline(0, color=C["rule"], lw=1)
        ax.plot(z, v, color=C["blue"])
        ax.set(ylim=(-0.6, 4.2), yticks=[0, 2, 4], xticks=[-4, 0, 4], xlabel="Input")
        ax.set_title(t)
    axes[0].set_ylabel("Output")


@figure(8.8, 2.9, 3)
def softmax_temperature(axes):
    z = np.array([2.0, 1.0, -1.0])
    for ax, t, n in zip(axes, (0.5, 1.0, 2.0), ("Careful: 0.5", "Normal: 1", "Adventurous: 2")):
        p = np.exp(z / t) / np.exp(z / t).sum()
        bars(ax, ["hot", "cold", "purple"], p * 100, fmt="{:.0f}%", room=1)
        ax.set_xlim(0, 118)
        ax.set_title(n)


@figure(7.0, 3.5)
def surprise(ax):
    p = np.linspace(0.008, 1, 400)
    ax.plot(p, -np.log(p), color=C["blue"])
    for q, t, dx in ((0.71, "Expected it: 0.34", -0.02), (0.04, "Shocked: 3.22", 0.03)):
        dots(ax, [q], [-math.log(q)], "red", 80)
        note(ax, q + dx, -math.log(q) + 0.28, t, weight=600)
    ax.set(xlim=(0, 1.02), ylim=(0, 5), xlabel="Probability given to the right token", ylabel="Loss", yticks=[0, 2, 4])
    ax.set_xticks([0, 0.5, 1], ["0%", "50%", "100%"])
    ax.set_title("Confident mistakes cost the most")


@figure(5.6, 4.2)
def attention_heatmap(ax):
    K = np.array([[3.0, 0], [0, 3.0], [1.0, 0]])
    Q = np.array([[1.5, 0.3], [1.2, 1.6], [2.0, 0]])
    s = np.where(np.tril(np.ones((3, 3))) > 0, Q @ K.T / math.sqrt(2), -np.inf)
    w = np.exp(s) / np.exp(s).sum(1, keepdims=True)
    ax.imshow(w, cmap=blues(), vmin=0, vmax=1, aspect="auto")
    for i in range(3):
        for j in range(3):
            hidden = j > i
            dark = w[i, j] > 0.5
            ax.text(j, i, "hidden" if hidden else f"{w[i, j]:.0%}", ha="center", va="center",
                    color=C["soft"] if hidden else "#ffffff" if dark else C["text"], weight=400 if hidden else 600)
    words = ["cat", "sat", "it"]
    ax.set_xticks(range(3), words, color=C["text"])
    ax.set_yticks(range(3), words, color=C["text"])
    ax.xaxis.tick_top()
    ax.grid(False)
    ax.set_ylabel("This word...")
    ax.set_xlabel("...looks at these words (toy numbers)")
    for side in ax.spines.values():
        side.set_visible(False)
    for g in (0.5, 1.5):
        ax.axhline(g, color=C["page"], lw=3), ax.axvline(g, color=C["page"], lw=3)


@figure(7.2, 3.5)
def recall_at_k(ax):
    ranks = [1, 1, 3, 2, None, 1, 7, 1, None, 2]
    ks = list(range(1, 11))
    r = [10 * sum(x is not None and x <= k for x in ranks) for k in ks]
    ax.plot(ks, r, color=C["blue"], marker="o", ms=8, mec=C["page"], mew=1.5)
    ax.axhline(80, color=C["soft"], ls=(0, (5, 3)), lw=1.4)
    note(ax, 1, 84, "Ceiling 80%: two pages are never found", "soft")
    note(ax, 5.1, 57, "Recall@5 is 70%", weight=600)
    ax.set(xlabel="Results passed to the model (k)", ylabel="Right page included, %", ylim=(0, 100), yticks=[0, 50, 100], xticks=ks)
    ax.set_title("More results help, until they don't")


@figure(7.2, 3.6)
def margin_of_error(ax):
    n = np.arange(10, 1001)
    m = 196 * np.sqrt(0.82 * 0.18 / n)
    ax.fill_between(n, 82 - m, np.minimum(82 + m, 100), color=C["blue"], alpha=0.16, lw=0)
    ax.axhline(82, color=C["blue"])
    for k in (50, 200, 1000):
        e = 196 * math.sqrt(0.82 * 0.18 / k)
        ax.plot([k, k], [82 - e, 82 + e], color=C["red"])
        note(ax, k + (12 if k < 1000 else -12), 82 - e - 4.5, f"{k} questions: ±{e:.0f}", ha="left" if k < 1000 else "right", weight=600)
    ax.set(xlim=(10, 1010), ylim=(60, 101), xlabel="Questions in your test set", ylabel="Score, %", yticks=[60, 80, 100])
    ax.set_title("The same 82% score means more with more questions")


@figure(7.2, 3.6)
def agent_steps(ax):
    n = np.arange(1, 31)
    for p, c in ((0.99, "blue"), (0.95, "gold"), (0.85, "red")):
        v = 100 * p ** n
        ax.plot(n, v, color=C[c])
        note(ax, 30.5, v[-1], f"{p:.0%} per step", va="center")
    ax.set(xlim=(1, 30), ylim=(0, 102), xlabel="Steps in the task", ylabel="Whole task succeeds, %", yticks=[0, 50, 100])
    ax.set_title("Small mistakes add up over many steps")


@figure(7.4, 3.5)
def latency(ax):
    t = np.random.default_rng(2).lognormal(math.log(105), 0.5, 5000)
    t[:150] = np.random.default_rng(3).uniform(800, 3000, 150)
    ax.hist(np.minimum(t, 700), np.linspace(0, 700, 71), color=C["blue"], alpha=0.75)
    for v, n, y in ((np.median(t), "median", 440), (t.mean(), "average", 360), (np.percentile(t, 95), "p95", 280)):
        ax.axvline(v, color=C["red"], lw=1.6, ymax=y / 480)
        note(ax, v + 7, y - 12, f"{n} {v:.0f} ms", weight=600, va="center")
    note(ax, 695, 178, "700 or more", "soft", ha="right", va="bottom")
    ax.set(xlim=(0, 705), ylim=(0, 480), xlabel="Response time, ms (simulated)", ylabel="Requests", yticks=[0, 200, 400])
    ax.set_title("A few very slow requests drag the average away from everybody")


@figure(7.6, 3.1)
def async_timeline(ax):
    for row, (start, y) in enumerate([(0, 5.2), (0.1, 4.5), (0.2, 3.8), (0, 2.2), (0, 1.5), (0, 0.8)]):
        ax.barh(y, 0.097, left=start, height=0.46, color=C["red" if row < 3 else "blue"])
    note(ax, 0, 5.78, "One by one: 0.3 seconds", weight=600)
    note(ax, 0, 2.78, "Together with gather: 0.1 seconds", weight=600)
    ax.set(xlim=(0, 0.32), ylim=(0.3, 6.4), yticks=[], xlabel="Seconds")
    ax.set_xticks([0, 0.1, 0.2, 0.3])
    ax.grid(False)
    ax.spines["left"].set_visible(False)
    ax.set_title("Three calls that each take 0.1 seconds")


@figure(7.8, 2.9)
def streaming(ax):
    ax.barh(1, 8, height=0.42, color=C["rule"])
    ax.barh(0, 0.6, height=0.42, color=C["rule"])
    for i in range(24):
        ax.barh(0, 0.26, left=0.65 + i * 0.307, height=0.42, color=C["blue"])
    ax.scatter([8.16], [1], s=80, color=C["blue"], marker="s")
    note(ax, 8.35, 1, "all at once", va="center")
    note(ax, 0.14, 1, "the user sees nothing", "soft", va="center")
    ax.plot([0.63, 0.63], [-0.24, 0.42], color=C["red"], lw=1.6)
    note(ax, 0.72, 0.38, "first words after 0.6 s", va="center", weight=600)
    ax.set_yticks([1, 0], ["Without streaming", "With streaming"], color=C["text"])
    ax.set(xlim=(0, 9.9), ylim=(-0.45, 1.4), xticks=[0, 2, 4, 6, 8], xlabel="Seconds (example numbers)")
    ax.grid(False)
    ax.set_title("The same total time, and a very different wait")


@figure(8.2, 3.5)
def trace_waterfall(ax):
    spans = [("answer question", 0, 4000, "soft", ""), ("model: choose a tool", 0, 700, "blue", ""), ("tool: search_docs", 700, 150, "red", "found 0"),
             ("model: choose a tool", 850, 800, "blue", ""), ("tool: search_docs", 1650, 150, "red", "found 0"), ("model: write the answer", 1800, 2200, "blue", "")]
    for i, (name, start, ms, c, extra) in enumerate(spans):
        ax.barh(-i, ms, left=start, height=0.5, color=C[c])
        end = start + ms
        ax.text(end + 50, -i, f"{ms:,} ms" + (f", {extra}" if extra else ""), va="center", weight=600 if extra else 400)
    ax.set_yticks([-i for i in range(6)], [s[0] for s in spans], color=C["text"])
    ax.set(xlim=(0, 4700), xlabel="Milliseconds since the question")
    ax.set_xticks([0, 1000, 2000, 3000, 4000], ["0", "1,000", "2,000", "3,000", "4,000"])
    ax.grid(False)
    ax.set_title("One trace: both searches found nothing, and it answered anyway")


# ---------------------------------------------------------------------- theory

@figure(9.0, 3.3, 3, sharey=True)
def three_fits(axes):
    x = np.array([0, 1, 2, 3, 4, 5])
    y = np.array([0.2, 0.8, 4.3, 8.7, 16.4, 24.8])
    g = np.linspace(-0.2, 7.2, 200)
    for ax, d, t, c in zip(axes, (1, 2, 5), ("Too simple", "Just right", "Memorised"), ("gold", "blue", "red")):
        ax.plot(g, np.polyval(np.polyfit(x, y, d), g), color=C[c])
        dots(ax, x, y, "soft", 50)
        ax.scatter([7], [49], s=90, facecolor="none", edgecolor=C["text"], lw=2, zorder=4)
        ax.set(ylim=(-20, 62), xlim=(-0.4, 7.7), xticks=[], yticks=[])
        ax.grid(False)
        ax.set_title(t)
    note(axes[0], 6.6, 53, "the truth", "soft", ha="right", va="center")


@figure(7.2, 3.4)
def sigmoid(ax):
    z = np.linspace(-6, 6, 300)
    ax.axhline(50, color=C["soft"], ls=(0, (5, 3)), lw=1.4)
    ax.plot(z, 100 / (1 + np.exp(-z)), color=C["blue"])
    dots(ax, [0], [50], "red", 80)
    note(ax, 0.35, 40, "Score 0: no idea, 50%", weight=600)
    ax.set(xlim=(-6, 6), ylim=(0, 103), xlabel="Score (weights × features, added up)", ylabel="Probability, %", yticks=[0, 50, 100])
    ax.set_title("The sigmoid turns any score into a probability")


@figure(7.2, 3.5)
def l1_and_l2(ax):
    w1 = w2 = 1.0
    a, b = [w1], [w2]
    for _ in range(20):
        w1, w2 = max(w1 - 0.1, 0), w2 - 0.1 * w2
        a.append(w1), b.append(w2)
    ax.plot(a, color=C["red"])
    ax.plot(b, color=C["blue"])
    note(ax, 5.0, 0.27, "L1 reaches zero", weight=600, ha="right")
    note(ax, 11.5, 0.37, "L2 gets close, and never arrives", weight=600)
    ax.set(xlim=(0, 20), ylim=(-0.02, 1.03), xlabel="Shrinking steps", ylabel="Weight", yticks=[0, 0.5, 1], xticks=[0, 5, 10, 15, 20])
    ax.set_title("Pay per item, or pay by weight")


@figure(8.6, 3.4, 2)
def likelihood_and_entropy(axes):
    p = np.linspace(0.001, 0.999, 300)
    L = 120 * p**7 * (1 - p)**3
    axes[0].plot(p, L, color=C["blue"])
    dots(axes[0], [0.7], [L.max()], "red", 80)
    note(axes[0], 0.67, L.max(), "best story: 0.7", ha="right", weight=600)
    axes[0].set(xlabel="Chance of heads", yticks=[], ylim=(0, 0.3), xticks=[0, 0.5, 1])
    axes[0].set_title("7 heads in 10: which coin fits?")
    axes[1].plot(p, -p * np.log2(p) - (1 - p) * np.log2(1 - p), color=C["blue"])
    dots(axes[1], [0.5, 0.9], [1, 0.47], "red", 80)
    note(axes[1], 0.5, 1.06, "fair coin: 1 bit", ha="center", weight=600)
    note(axes[1], 0.86, 0.38, "90/10: 0.47", ha="right", weight=600)
    axes[1].set(xlabel="Chance of heads", ylabel="Entropy, bits", ylim=(0, 1.2), yticks=[0, 0.5, 1], xticks=[0, 0.5, 1])
    axes[1].set_title("Uncertainty peaks at 50/50")


@figure(7.2, 3.5)
def distance_collapse(ax):
    dims = [2, 3, 5, 10, 20, 50, 100, 200, 500, 1000]
    out = []
    for d in dims:
        r = []
        for s in range(5):
            pts = np.random.default_rng(s).random((500, d))
            dist = np.linalg.norm(pts[1:] - pts[0], axis=1)
            r.append(dist.min() / dist.max())
        out.append(np.mean(r))
    ax.plot(dims, out, color=C["blue"], marker="o", ms=8, mec=C["page"], mew=1.5)
    ax.set_xscale("log")
    ax.set_xticks([2, 10, 100, 1000], ["2", "10", "100", "1,000"])
    ax.minorticks_off()
    ax.set(ylim=(0, 1), yticks=[0, 0.5, 1], xlabel="Number of features", ylabel="Nearest ÷ farthest distance")
    note(ax, 1.8, 0.37, "\"Near\" means something", weight=600)
    note(ax, 900, 0.95, "Everything is equally far", weight=600, ha="right")
    ax.set_title("The curse of dimensionality (500 random points)")


@figure(6.4, 4.0)
def svm_street(ax):
    from sklearn.svm import SVC
    rng = np.random.default_rng(5)
    X = np.vstack([rng.normal((-1.7, -0.9), 0.62, (22, 2)), rng.normal((1.7, 0.9), 0.62, (22, 2))])
    y = np.r_[np.zeros(22), np.ones(22)]
    m = SVC(kernel="linear", C=100).fit(X, y)
    (a, b), c = m.coef_[0], m.intercept_[0]
    g = np.array([-4, 4])
    mid, lo, hi = [(-c - a * g + k) / b for k in (0, -1, 1)]
    ax.fill_between(g, lo, hi, color=C["marker"], alpha=0.45, lw=0)
    ax.plot(g, mid, color=C["text"])
    for k, col, mk in ((0, "red", "o"), (1, "blue", "s")):
        ax.scatter(*X[y == k].T, s=42, color=C[col], marker=mk, edgecolor=C["page"], lw=1, zorder=3)
    ax.scatter(*m.support_vectors_.T, s=190, facecolor="none", edgecolor=C["text"], lw=1.6, zorder=4)
    ax.set(xlim=(-3.6, 3.6), ylim=(-2.7, 2.7))
    plain(ax)
    ax.set_title("The widest street. Only the circled points hold it in place")


@figure(9.6, 2.9, 4, sharex=True, sharey=True)
def kmeans_steps(axes):
    rng = np.random.default_rng(6)
    X = np.vstack([rng.normal(m, 0.55, (35, 2)) for m in ((-1.6, -1), (1.7, -0.8), (0.1, 1.7))])
    cen = np.array([[-0.6, 1.9], [0.5, 2.4], [1.0, 1.2]])
    cols, marks = ["blue", "red", "gold"], "os^"
    step = 0
    for ax, want in zip(axes, (0, 1, 2, 8)):
        while step < want:
            lab = ((X[:, None] - cen) ** 2).sum(2).argmin(1)
            cen = np.array([X[lab == k].mean(0) if (lab == k).any() else cen[k] for k in range(3)])
            step += 1
        lab = ((X[:, None] - cen) ** 2).sum(2).argmin(1)
        for k in range(3):
            ax.scatter(*X[lab == k].T, s=18, color=C[cols[k]], marker=marks[k], lw=0, alpha=0.75)
            ax.scatter(*cen[k], s=170, color=C[cols[k]], marker=marks[k], edgecolor=C["text"], lw=1.8, zorder=4)
        plain(ax)
        ax.set_title("Start" if want == 0 else f"After {want} move{'s' * (want > 1)}")


@figure(6.4, 3.9)
def pca_direction(ax):
    rng = np.random.default_rng(7)
    t = rng.normal(0, 1.5, 120)
    X = np.c_[t, 0.62 * t + rng.normal(0, 0.38, 120)]
    X -= X.mean(0)
    _, s, V = np.linalg.svd(X, full_matrices=False)
    share = s**2 / (s**2).sum()
    ax.scatter(*X.T, s=22, color=C["soft"], alpha=0.55, lw=0)
    for v, sc, c in ((V[0] * np.sign(V[0, 0]), 3.3, "blue"), (V[1] * np.sign(V[1, 1]), 1.25, "red")):
        ax.annotate("", v * sc, (0, 0), arrowprops=dict(arrowstyle="-|>", color=C[c], lw=3, mutation_scale=18))
    note(ax, 1.0, 2.5, f"Best angle: {share[0]:.0%} of the spread", weight=600, ha="right")
    note(ax, -0.85, 1.35, f"The rest: {share[1]:.0%}", weight=600, ha="right")
    ax.set(aspect="equal", xlim=(-4.6, 4.6), ylim=(-2.9, 3.0))
    plain(ax)
    ax.set_title("PCA turns the camera to the most informative angle")


@figure(4.8, 4.2)
def hour_clock(ax):
    a = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.sin(a), np.cos(a), color=C["rule"], lw=1.6)
    for h in range(24):
        t = 2 * np.pi * h / 24
        big = h in (23, 0, 12)
        dots(ax, [math.sin(t)], [math.cos(t)], "red" if h in (23, 0) else "blue", 90 if big else 26)
        if h % 6 == 0 or h == 23:
            note(ax, 1.17 * math.sin(t), 1.15 * math.cos(t), f"{h}:00", ha="center", va="center", weight=600 if big else 400)
    ax.set(aspect="equal", xlim=(-1.45, 1.45), ylim=(-1.3, 1.3))
    plain(ax)
    ax.set_title("On a circle, 23:00 and 0:00 are neighbours", loc="center")


@figure(8.8, 3.3, 2, sharey=True)
def momentum_paths(axes):
    gx, gy = np.meshgrid(np.linspace(-11, 4, 120), np.linspace(-1.3, 1.3, 120))
    for ax, mom, t, c in zip(axes, (0.0, 0.7), ("Plain steps: bounces, slow", "With momentum: rolls along"), ("red", "blue")):
        ax.contour(gx, gy, 0.5 * gx**2 + 25 * gy**2, levels=[2, 8, 18, 32, 50, 72], colors=C["rule"], linewidths=1.2)
        x, y, vx, vy = -10.0, 1.0, 0, 0
        path = [(x, y)]
        for _ in range(25):
            vx, vy = mom * vx + x, mom * vy + 50 * y
            x, y = x - 0.035 * vx, y - 0.035 * vy
            path.append((x, y))
        ax.plot(*np.array(path).T, color=C[c], marker="o", ms=4.5, lw=1.5)
        ax.scatter(0, 0, marker="*", s=180, color=C["gold"], zorder=4)
        plain(ax)
        ax.set_title(t)


@figure(9.0, 3.0, 3)
def loss_curves(axes):
    e = np.linspace(0, 30, 200)
    shapes = [("Healthy", 0.25 + 0.9 * np.exp(-e / 6), 0.3 + 0.9 * np.exp(-e / 6.4)),
              ("Overfitting", 0.04 + 1.1 * np.exp(-e / 7), 0.42 + 0.78 * np.exp(-e / 4.5) + 0.00042 * np.maximum(0, e - 8) ** 2.2),
              ("Underfitting", 0.72 + 0.43 * np.exp(-e / 4), 0.76 + 0.43 * np.exp(-e / 4.2))]
    for ax, (t, tr, va) in zip(axes, shapes):
        ax.plot(e, tr, color=C["blue"]), ax.plot(e, va, color=C["red"])
        ax.set(ylim=(0, 1.3), xlim=(0, 30), xticks=[], yticks=[], xlabel="Training time")
        ax.grid(False)
        ax.set_title(t)
    axes[0].set_ylabel("Loss")
    note(axes[1], 29, 0.08, "training", ha="right", va="bottom", weight=600)
    note(axes[1], 29, 1.0, "validation", ha="right", weight=600)
    note(axes[2], 1, 0.06, "Typical shapes, drawn by hand", "soft", fontsize=10.5)


@figure(8.6, 3.0, 3)
def convolution(axes):
    img = np.array([[0, 0, 0, 9, 9, 9]] * 6)
    k = np.array([[-1, 0, 1]] * 3)
    out = np.array([[(img[r:r + 3, c:c + 3] * k).sum() for c in range(4)] for r in range(4)])
    for ax, m, t in zip(axes, (img, k, out), ("Image: dark, then bright", "Filter", "Result: the edge lights up")):
        ax.imshow(m, cmap=blues(), vmin=min(m.min(), 0), vmax=m.max() * 1.15)
        for (r, c), v in np.ndenumerate(m):
            ax.text(c, r, str(v).replace("-", "−"), ha="center", va="center", fontsize=11,
                    color="#ffffff" if v > 0.5 * m.max() else C["text"])
        plain(ax)
        ax.set_title(t, loc="center", fontsize=12)


@figure(7.2, 3.5)
def rnn_memory(ax):
    n = np.arange(0, 101)
    ax.plot(n, 100 * 0.9**n, color=C["red"])
    ax.axhline(100, color=C["blue"])
    note(ax, 24, 14, "RNN: the signal is passed on at every step", weight=600)
    note(ax, 24, 90, "Attention: one direct step, at any distance", weight=600, va="top")
    ax.set(xlim=(0, 100), ylim=(0, 104), xlabel="Words between the clue and where it is needed", ylabel="Signal left, %", yticks=[0, 50, 100])
    ax.set_title("Why RNNs forget (each step keeps 90%)")


@figure(7.2, 2.5)
def gpt2_parameters(ax):
    d = 768
    bars(ax, ["Feed-forward, 12 layers", "Token embedding", "Attention, 12 layers"],
         [12 * 8 * d**2 / 1e6, 50257 * d / 1e6, 12 * 4 * d**2 / 1e6], fmt="{:.0f} million")
    ax.set_title("Where GPT-2 small keeps its 124 million parameters")


@figure(7.0, 4.0)
def embedding_map(ax):
    groups = {"red": ("o", [("doctor", 1.2, 3.9), ("nurse", 1.9, 3.5), ("hospital", 1.3, 3.0)]),
              "gold": ("s", [("banana", 4.9, 1.2), ("mango", 5.6, 1.5), ("rice", 5.2, 0.6)]),
              "blue": ("^", [("Python", 5.4, 4.0), ("code", 4.7, 3.6), ("laptop", 5.8, 3.4)])}
    for c, (m, words) in groups.items():
        for w, x, y in words:
            dots(ax, [x], [y], c, 90, marker=m)
            note(ax, x + 0.14, y, w, va="center")
    ax.scatter([2.15], [2.55], marker="*", s=300, color=C["text"], zorder=4)
    note(ax, 2.35, 2.5, "\"Where can I see a medic?\"", weight=600, va="center")
    ax.plot([2.1, 1.38], [2.62, 2.95], color=C["soft"], lw=1.2)
    ax.set(xlim=(0.7, 6.9), ylim=(0.2, 4.4))
    plain(ax)
    ax.set_title("Meaning as a place on a map (a toy example)")


@figure(7.2, 2.8)
def quantisation(ax):
    bars(ax, ["32-bit", "16-bit", "8-bit", "4-bit"], [28, 14, 7, 3.5], ["blue", "blue", "blue", "gold"], "{:g} GB")
    ax.set_title("Memory for a 7-billion-parameter model")


@figure(7.6, 2.7)
def prefill_and_decode(ax):
    rows = [("Long question, short answer", 1.0, 2.0), ("Short question, long answer", 0.1, 20.0)]
    for y, (n, a, b) in zip((1, 0), rows):
        ax.barh(y, a, height=0.46, color=C["gold"])
        ax.barh(y, b, left=a + 0.06, height=0.46, color=C["blue"])
        note(ax, a + b + 0.3, y, f"{a + b:g} s", va="center")
    ax.set_yticks([1, 0], [r[0] for r in rows], color=C["text"])
    ax.set(xlim=(0, 22.5), ylim=(-0.5, 2.0), xticks=[])
    ax.grid(False)
    ax.spines["bottom"].set_visible(False)
    for x, c, t in ((0.0, "gold", "Reading the prompt"), (7.2, "blue", "Writing the answer")):
        ax.scatter(x + 0.25, 1.72, s=70, marker="s", color=C[c])
        note(ax, x + 0.75, 1.72, t, va="center")
    ax.set_title("Writing is the slow part")


@figure(9.4, 2.5, 5)
def noising(axes):
    y, x = np.mgrid[-1:1:64j, -1:1:64j]
    img = np.full((64, 64), -0.6)
    img[(x**2 + y**2) < 0.62] = 0.9
    img[((x - 0.28)**2 + (y + 0.25)**2) < 0.012] = -0.8
    img[((x + 0.28)**2 + (y + 0.25)**2) < 0.012] = -0.8
    r = np.sqrt(x**2 + (y - 0.05)**2)
    img[(np.abs(r - 0.45) < 0.055) & (y > 0.2)] = -0.8
    n = np.random.default_rng(0).normal(size=img.shape)
    for ax, k, t in zip(axes, (1, 0.9, 0.5, 0.15, 0), ("Image", "90% kept", "50% kept", "15% kept", "Pure noise")):
        ax.imshow(math.sqrt(k) * img + math.sqrt(1 - k) * n * 0.9, cmap=LinearSegmentedColormap.from_list("b", ["#152e7d", "#ffffff"]), vmin=-2, vmax=1.6)
        plain(ax)
        ax.set_title(t, loc="center", fontsize=12)


def _sales():
    d = np.arange(84)
    trend = 40 + 0.35 * d
    week = np.tile([-8, -7, -6, -3, 4, 12, 8], 12)
    return d, trend, week, np.random.default_rng(8).normal(0, 2.5, 84)


@figure(8.0, 5.0)
def sales_parts(ax):
    d, trend, week, noise = _sales()
    fig = ax.figure
    ax.remove()
    for i, (t, v, c) in enumerate([("Sales (simulated)", trend + week + noise, "text"), ("Trend", trend, "blue"),
                                   ("Weekly pattern", week, "gold"), ("Noise", noise, "red")]):
        a = fig.add_subplot(4, 1, i + 1)
        a.plot(d, v, color=C[c], lw=1.8)
        a.set(xticks=[], yticks=[], xlim=(0, 83))
        a.grid(False)
        a.set_ylabel("")
        a.set_title(t, fontsize=12)
        a.spines["left"].set_visible(False)
    a.set_xlabel("12 weeks")


@figure(7.2, 3.3)
def rank_discount(ax):
    k = np.arange(1, 11)
    ax.bar(k, 100 / np.log2(k + 1), width=0.5, color=C["blue"])
    for i in (1, 2, 5, 10):
        note(ax, i, 100 / math.log2(i + 1) + 2, f"{100 / math.log2(i + 1):.0f}%", ha="center")
    ax.set(xlabel="Position in the list", xticks=k, yticks=[], ylim=(0, 114))
    ax.grid(False)
    ax.spines["left"].set_visible(False)
    ax.set_title("How much a good result counts in NDCG")


@figure(7.6, 3.7)
def bandit(ax):
    rounds = 2000
    for eps, c, t in ((0.1, "blue", "Explore 10%"), (1.0, "gold", "Always explore"), (0.0, "red", "Never explore")):
        runs = []
        for s in range(60):
            rng = np.random.default_rng(s)
            w, n, hist = np.zeros(3), np.ones(3), []
            for _ in range(rounds):
                b = rng.integers(3) if rng.random() < eps else int(np.argmax(w / n))
                r = rng.random() < (0.2, 0.5, 0.7)[b]
                w[b] += r; n[b] += 1; hist.append(r)
            runs.append(np.cumsum(hist) / np.arange(1, rounds + 1))
        v = 100 * np.mean(runs, 0)
        ax.plot(np.arange(1, rounds + 1)[9:], v[9:], color=C[c])
        note(ax, rounds + 25, v[-1], t, va="center")
    ax.axhline(70, color=C["soft"], ls=(0, (5, 3)), lw=1.4)
    note(ax, 30, 72, "Best possible: 70%", "soft")
    ax.set(xlim=(0, rounds), ylim=(0, 80), xlabel="Tries", ylabel="Average reward, %", yticks=[0, 35, 70])
    ax.set_xticks([0, 1000, 2000], ["0", "1,000", "2,000"])
    ax.set_title("A little exploring wins (average of 60 runs)")


@figure(7.2, 2.6)
def fairness_groups(ax):
    bars(ax, ["Group A", "Group B"], [80, 50], ["blue", "red"], "{:g}%")
    ax.set_title("Good customers who were approved: same model, unequal chances")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "")
    print(f"{len(list(HERE.glob('*.svg')))} files in figures/")
