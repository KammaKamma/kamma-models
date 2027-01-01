"""KAMMA-ROT-01: rotation periods from Gaia light curves."""
import numpy as np

from .base import Base, N
from .trees import Ensemble, Trees

FIRST = ["rang", "log_f", "staerke", "staerke_rel", "staerke_median", "alias_abstand", "amp", "n", "zeitbasis"]


def prepare(t, mag, alpha, seed=0):
    """Removes the phase curve and outliers. Returns (time from the first point, magnitude around 0) or None if fewer than 15 points are left."""
    t, mag, alpha = (np.asarray(v, float) for v in (t, mag, alpha))
    o = np.argsort(t, kind="stable")
    t, mag, alpha = t[o], mag[o], alpha[o]
    if len(t) < 15:
        return None
    A = np.c_[np.ones(len(t)), alpha, np.exp(-alpha / 2)]
    m = mag - A @ np.linalg.lstsq(A, mag, rcond=None)[0]
    dev = np.abs(m - np.median(m))
    ok = dev < 3 * max(1.4826 * np.median(dev), .01)
    t, m = t[ok], m[ok]
    if len(m) < 15:
        return None
    if len(m) > 400:
        j = np.sort(np.random.default_rng(seed).choice(len(m), 400, replace=False))
        t, m = t[j], m[j]
    return t - t.min(), (m - m.mean()).astype(np.float32).astype(float)


def peaks(t, y, f_min=.3, f_max=30., steps=60000):
    """Six strongest peaks of the Lomb-Scargle periodogram: (cycles per day, power, median power)."""
    f = np.linspace(f_min, f_max, steps)
    P = []
    for a in range(0, steps, 4000):
        ph = np.outer(2 * np.pi * f[a:a + 4000], t)
        tau = np.arctan2(np.sin(2 * ph).sum(1), np.cos(2 * ph).sum(1)) / 2
        ph -= tau[:, None]
        c, s = np.cos(ph), np.sin(ph)
        P.append(.5 * ((c @ y) ** 2 / np.maximum((c ** 2).sum(1), 1e-9) + (s @ y) ** 2 / np.maximum((s ** 2).sum(1), 1e-9)) / (y ** 2).mean())
    P = np.concatenate(P)
    k = np.flatnonzero((P[1:-1] > P[:-2]) & (P[1:-1] >= P[2:])) + 1
    k = k[np.argsort(-P[k], kind="stable")][:6]
    return f[k], P[k], np.sort(P)[(steps - 1) // 2]


def _fits(t, y, f):
    """How well one and two brightness waves per turn fit, and how smooth the folded curve is."""
    w = 2 * np.pi * f * t
    A1 = np.c_[np.ones_like(t), np.cos(w), np.sin(w)]
    A2 = np.c_[A1, np.cos(w / 2), np.sin(w / 2)]
    v, step = y.var() + 1e-12, np.abs(np.diff(y)).mean() + 1e-9
    r = [1 - (y - A @ np.linalg.lstsq(A, y, rcond=None)[0]).var() / v for A in (A1, A2)]
    return r + [np.abs(np.diff(y[np.argsort((t * f * q) % 1)])).mean() / step for q in (.5, 1)]


class Spin(Base):
    """KAMMA-ROT-01"""
    def setup(self):
        self.t = Trees(self.dir / "trees.npz")
        self.first = {k: Trees(self.dir / f"stage1_{k}.npz") for k in ("v1", "noise", "partner")}
        self.second = Ensemble(self.dir / "stage2.npz")

    def _first(self, f, p, median, amp, n, span):
        g = np.array([a * k for a in self.cfg["gaia_frequencies_per_day"] for k in (.5, 1, 2)])
        return np.column_stack([np.arange(len(f)), np.log10(f), p, p / max(p[0], 1e-9), p / max(median, 1e-9), np.abs(f[:, None] - g).min(1),
                                np.full(len(f), amp), np.full(len(f), n), np.full(len(f), span)])

    def predict(self, freq_per_day, power, median_power, magnitudes, time_span_days):
        """Version 1.0 interface, one Gaia data release. One asteroid: up to 6 strongest Lomb-Scargle peaks, strongest first.
        Returns (period in hours, confidence)."""
        f, p = np.asarray(freq_per_day, float), np.asarray(power, float)
        amp = np.percentile(magnitudes, 95) - np.percentile(magnitudes, 5)
        s = self.t.proba(self._first(f, p, median_power, amp, len(magnitudes), time_span_days))
        return 48 / f[s.argmax()], float(s.max())

    def candidates(self, t, mag, alpha, seed=0):
        """First stage: candidate periods of one data release with the scores of four models. None if there are too few points."""
        d = prepare(t, mag, alpha, seed)
        if d is None:
            return None
        t, y = d
        f, p, med = peaks(t, y)
        k = len(f)
        amp = np.percentile(y, 95) - np.percentile(y, 5)
        X = self._first(f, p, med, amp, len(y), t.max())
        r1, r2, turn, wave = np.array([_fits(t, y, q) for q in f]).T
        rest = [np.delete(f, i) for i in range(k)]
        half, double, day = (np.array([float(np.any(c(rest[i], f[i]))) for i in range(k)]) for c in (
            lambda r, q: np.abs(r / (q / 2) - 1) < .01, lambda r, q: np.abs(r / (q * 2) - 1) < .01, lambda r, q: np.abs(np.abs(r - q) - 1) < .02))
        rank = np.array([(r2 > v).sum() + ((r2 == v).sum() + 1) / 2 for v in r2])
        X3 = np.column_stack([X, r1, r2, r2 - r1, turn, wave, np.sqrt(np.clip(1 - r2, 0, 1)), r2 - r2.max(), turn - turn.min(), rank, half, double, day])
        s3 = self.t.proba(X)
        noise = np.std(np.diff(np.sort(y))) / max(amp, .01)
        S = np.column_stack([self.first["v1"].proba(X), s3, s3, self.first["noise"].proba(np.column_stack([X, np.full(k, noise)])), self.first["partner"].proba(X3)])
        return {"period": 48 / f, "rank": np.arange(k, dtype=float), "amp": amp, "n": len(y), "scores": S}

    def _second(self, sets):
        """Second stage features: every candidate together with its best partner in the other data release."""
        rows, periods = [], []
        for s, o in (("dr4", "dr3"), ("dr3", "dr4")):
            a, b = sets.get(s), sets.get(o)
            if a is None:
                continue
            k, S = len(a["period"]), a["scores"]
            M = [a["rank"], a["period"], np.full(k, a["amp"]), np.full(k, a["n"]), *S.T, -a["rank"], np.full(k, float(s == "dr4")), np.full(k, k), *(S - S.max(0)).T]
            for goal in (1., .5, 2.):
                P = np.full((k, 4), N)
                if b is not None:
                    for i in range(k):
                        q = np.abs(b["period"] / a["period"][i] / goal - 1) < .01
                        if q.any():
                            P[i] = np.r_[b["scores"][q][:, 2:].max(0), b["rank"][q].max()]
                M += list(P.T)
            M += [np.full(k, v) for v in (b["scores"][:, 2:].max(0) if b is not None else (N, N, N))]
            rows.append(np.column_stack(M))
            periods.append(a["period"])
        return np.concatenate(rows), np.concatenate(periods)

    def predict_curves(self, dr3=None, dr4=None, seed=0):
        """One asteroid, Gaia DR3 and/or DR4. Each is (time in days, magnitude reduced to 1 au distance, phase angle in degrees).
        Returns (period in hours, confidence): of answers with confidence above 0.9, 97 % were right in the test."""
        sets = {k: self.candidates(*v, seed=seed) for k, v in (("dr3", dr3), ("dr4", dr4)) if v is not None}
        if all(v is None for v in sets.values()):
            return N, 0.0
        X, period = self._second(sets)
        s = self.second.proba(np.nan_to_num(X, nan=-1.0))[:, 1]
        i = s.argmax()
        return float(period[i]), float(np.interp(s[i], self.cfg["calibration"]["score"], self.cfg["calibration"]["share_right"]))
