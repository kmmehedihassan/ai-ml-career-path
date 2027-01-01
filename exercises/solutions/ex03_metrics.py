"""Exercise 03: classification metrics. Labels are 0 or 1. No scikit-learn."""


def confusion_counts(y_true, y_pred):
    """Return the tuple (tp, fp, fn, tn)."""
    pairs = list(zip(y_true, y_pred))
    tp = sum(t == 1 and p == 1 for t, p in pairs)
    fp = sum(t == 0 and p == 1 for t, p in pairs)
    fn = sum(t == 1 and p == 0 for t, p in pairs)
    tn = sum(t == 0 and p == 0 for t, p in pairs)
    return tp, fp, fn, tn


def precision_recall_f1(y_true, y_pred):
    """Return (precision, recall, f1). Use 0.0 wherever you would divide by 0."""
    tp, fp, fn, _ = confusion_counts(y_true, y_pred)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    total = precision + recall
    f1 = 2 * precision * recall / total if total else 0.0
    return precision, recall, f1


def roc_auc(y_true, scores):
    """Return ROC AUC.

    Use the ranking definition: the chance that a random positive scores
    higher than a random negative, where a tie counts as half a win.
    An O(positives * negatives) double loop is fine. Raise ValueError if
    either class is missing.
    """
    pos = [s for t, s in zip(y_true, scores) if t == 1]
    neg = [s for t, s in zip(y_true, scores) if t == 0]
    if not pos or not neg:
        raise ValueError("ROC AUC needs both classes")
    wins = sum(1.0 if p > n else 0.5 if p == n else 0.0 for p in pos for n in neg)
    return wins / (len(pos) * len(neg))
