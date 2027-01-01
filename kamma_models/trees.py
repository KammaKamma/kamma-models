"""NumPy evaluation of exported scikit-learn tree models (no pickle needed)."""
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


class Ensemble:
    """One or several exported tree models that answer together (boosted trees and random forests, any number of classes).

    The left child always follows its parent, ``skip`` leads to the right child, 0 marks a leaf.
    ``mode``: "one" (single model), "mean" (average of the probabilities), "logmean" (average of their logarithms)."""

    def __init__(self, path):
        z = np.load(path, allow_pickle=False)
        self.z = {k: z[k] for k in z.files}
        self.mode = str(self.z["mode"])
        o = np.r_[self.z["offset"], len(self.z["skip"])]
        self.root = o[:-1]
        self.single = self.z["threshold"].dtype == np.float32

    def _leaves(self, X, roots):
        """Index of the leaf each row reaches in each tree, shape (rows, trees)."""
        z = self.z
        n = np.broadcast_to(roots, (len(X), len(roots))).ravel().astype(np.int64)
        row = np.repeat(np.arange(len(X)), len(roots))
        act = np.flatnonzero(z["skip"][n])
        while act.size:
            m = n[act]
            v = X[row[act], z["feature"][m]]
            left = np.where(np.isnan(v), z["nan_left"][m] == 1, v <= z["threshold"][m])
            m = m + np.where(left, 1, z["skip"][m])
            n[act] = m
            act = act[z["skip"][m] != 0]
        return n.reshape(len(X), len(roots))

    def members(self, X):
        """List with the raw score (boosted trees) or class probability (forest) of every member."""
        X = np.atleast_2d(np.asarray(X, dtype=np.float32 if self.single else np.float64)).copy()
        X[~np.isfinite(X)] = np.nan
        z = self.z
        out = []
        for k in range(len(z["base"])):
            t = np.flatnonzero(z["member"] == k)
            part = []
            for a in range(0, len(X), max(1, 3_000_000 // len(t))):
                x = X[a:a + max(1, 3_000_000 // len(t))]
                if z["forest"][k]:
                    n = self._leaves(np.where(np.isnan(x), z["fill"], x), self.root[t])
                    part.append(z["leaf_p"][z["value"][n].astype(np.int64)].astype(np.float64).mean(1))
                else:
                    v = z["value"][self._leaves(x, self.root[t])].astype(np.float64)
                    c = z["out"][t]
                    part.append(np.stack([v[:, c == j].sum(1) for j in range(c.max() + 1)], 1) + z["base"][k][:c.max() + 1])
            out.append(np.concatenate(part) if part else np.zeros((0, z["base"].shape[1])))
        return out

    def raw(self, X):
        """Prediction of a single regression model."""
        return self.members(X)[0][:, 0]

    def proba(self, X):
        """Class probabilities, shape (rows, classes)."""
        P = []
        for k, r in enumerate(self.members(X)):
            if self.z["forest"][k]:
                P.append(r)
            else:
                P.append(softmax(r) if r.shape[1] > 1 else np.stack([1 - sigmoid(r[:, 0]), sigmoid(r[:, 0])], 1))
        if self.mode == "one":
            return P[0]
        if self.mode == "mean":
            return np.average(P, axis=0, weights=self.z["weight"])
        return softmax(np.mean([np.log(np.clip(p, 1e-7, 1)) for p in P], 0))


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-np.clip(x, -500, 500)))


def softmax(x):
    e = np.exp(x - x.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)
