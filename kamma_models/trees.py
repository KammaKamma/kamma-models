"""NumPy evaluation of exported scikit-learn HistGradientBoosting trees (no pickle needed)."""
import numpy as np


class Trees:
    def __init__(self, path):
        z = np.load(path, allow_pickle=False)
        self.z = {k: z[k] for k in z.files}

    def raw(self, X):
        """Raw score (log-odds for classifiers, prediction for regressors). NaN marks a missing value."""
        X = np.atleast_2d(np.asarray(X, dtype=np.float64))
        z, rows = self.z, np.arange(len(X))
        out = np.full(len(X), z["baseline"][0])
        for o in z["offset"]:
            n = np.full(len(X), o)
            while True:
                go = z["leaf"][n] == 0
                if not go.any():
                    break
                m = n[go]
                v = X[rows[go], z["feature"][m]]
                left = np.where(np.isnan(v), z["nan_left"][m] == 1, v <= z["threshold"][m])
                n[go] = o + np.where(left, z["left"][m], z["right"][m])
            out += z["value"][n]
        return out

    def proba(self, X):
        return sigmoid(self.raw(X))


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-np.clip(x, -500, 500)))


def softmax(x):
    e = np.exp(x - x.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)
