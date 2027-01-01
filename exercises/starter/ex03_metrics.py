"""Exercise 03: classification metrics. Labels are 0 or 1. No scikit-learn."""


def confusion_counts(y_true, y_pred):
    """Return the tuple (tp, fp, fn, tn)."""
    raise NotImplementedError("your turn")


def precision_recall_f1(y_true, y_pred):
    """Return (precision, recall, f1). Use 0.0 wherever you would divide by 0."""
    raise NotImplementedError("your turn")


def roc_auc(y_true, scores):
    """Return ROC AUC.

    Use the ranking definition: the chance that a random positive scores
    higher than a random negative, where a tie counts as half a win.
    An O(positives * negatives) double loop is fine. Raise ValueError if
    either class is missing.
    """
    raise NotImplementedError("your turn")
