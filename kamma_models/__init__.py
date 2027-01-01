"""KAMMA models: load a model by its Credit ID, for example ``load("KAMMA-MET-01")``."""
import datetime as _dt
import gzip
import math
from pathlib import Path

import numpy as np

from . import catalogue as _c
from . import images as _i
from .base import N, Base as _Base, net as _net
from .spin import Spin
from .trees import Trees, sigmoid, softmax

ROOT = Path(__file__).resolve().parent.parent / "models"
__version__ = "1.1.0"


class Bolide(_Base):
    """KAMMA-MET-01"""
    def setup(self):
        self.w = np.load(self.dir / "weights.npz", allow_pickle=False)

    def features(self, events):
        """events: dicts with the fields listed in the model card (raw units). Missing fields may be left out."""
        out, showers = [], self.cfg["showers"]
        for r in events:
            g = lambda k: float(r[k]) if r.get(k) is not None else N
            t = _dt.datetime.fromisoformat(str(r["utc"]).replace("Z", "+00:00"))
            day = 2 * np.pi * t.timetuple().tm_yday / 365.25
            hour = 2 * np.pi * (t.hour + t.minute / 60 + t.second / 3600) / 24
            sol, az, ra, inc = (math.radians(g(k)) for k in ("sol_lon", "azim", "ra_geo", "i_deg"))
            v, he, m, el = g("vinit"), g("h_end"), g("mass_kg"), g("elev")
            pe = rest = N
            if all(map(math.isfinite, (v, he, m, el))) and v > 0 and m > 0 and he > 0:
                rho = 1.225e-3 * math.exp(-he / 7.16) if he < 25 else 3.946e-5 * math.exp(-(he - 25) / 6.6)
                pe = (math.log10(rho) - 0.42 * math.log10(max(m * 1000, 1e-3)) + 1.49 * math.log10(v)
                      - 1.29 * math.log10(max(math.sin(math.radians(el)), 0.05)))
            if math.isfinite(v) and math.isfinite(m) and m > 0:
                rest = m * 1000 * math.exp(-0.007 * (v * v - 16.0))
            s = (r.get("shower") or "").strip()
            s = "" if s in ("...", "-1") else s
            orbit_missing = not all(math.isfinite(g(k)) for k in ("a_au", "e", "i_deg", "q_au"))
            x = [np.sin(day), np.cos(day), np.sin(hour), np.cos(hour), (t.year - 2022.75) / 2.25,
                 (g("lat_beg") - 48.9) / 1.7, (g("lon_beg") - 11.4) / 2.5, (g("h_beg") - 90) / 15,
                 (g("lat_end") - 48.9) / 1.7, (g("lon_end") - 11.4) / 2.5, np.sin(az), np.cos(az), (el - 45) / 20,
                 np.sin(sol), np.cos(sol), (g("vgeo") - 30) / 15, (g("a_au") - 2.5) / 2, g("e"), np.sin(inc), np.cos(inc),
                 (g("q_au") - 0.9) / 0.5, g("tisserand") - 3, np.sin(ra), np.cos(ra), (g("dec_geo") - 40) / 20,
                 (g("n_stat") - 5) / 5, (g("qc") - 50) / 20, (v - 30) / 20, (g("vavg") - 30) / 20, (he - 55) / 25,
                 (g("duration") - 1) / 1.5, (g("peak_h") - 70) / 25, math.log10(max(m, 1e-9)) if math.isfinite(m) else N,
                 (pe + 5.5) / 1.5, math.log10(max(rest, 1e-6)) if math.isfinite(rest) else N,
                 float(orbit_missing), float(not math.isfinite(pe))]
            out.append(x + [float(s == q) for q in showers] + [float(bool(s) and s not in showers), float(not s)])
        return np.array(out, dtype=float)

    def predict_features(self, X):
        c = self.cfg
        X = np.where(np.isfinite(X), X, c["median"])
        sd = np.array(c["std"])
        a = (X - np.array(c["mean"])) / np.where(sd < 1e-9, 1, sd)
        a = np.maximum(a @ self.w["W0"] + self.w["b0"], 0)
        a = np.maximum(a @ self.w["W1"] + self.w["b1"], 0)
        a = a @ self.w["W2"] + self.w["b2"]
        out = {}
        for j, h in enumerate(c["heads"]):
            z = a @ self.w[f"K{j}W"] + self.w[f"K{j}b"]
            if h["type"] == "reg":
                mu, sd = c["target_norm"][h["name"]]
                out[h["name"]] = z[:, 0] * sd + mu
            else:
                out[h["name"]] = sigmoid(z[:, 0]) if h["type"] == "bin" else softmax(z)
        return out

    def predict(self, events, location="auto"):
        """location="auto": the model learned in Central Europe only. For meteors that began elsewhere the place is set to
        the centre of the training region, which keeps the accuracy. location="keep" uses the coordinates as given (version 1.0 behaviour)."""
        X = self.features(events)
        if location == "auto":
            la, lo = (np.array([N if r.get(k) is None else float(r[k]) for r in events]) for k in ("lat_beg", "lon_beg"))
            (a, b), (c, d) = self.cfg["trained_region"]["lat"], self.cfg["trained_region"]["lon"]
            away = np.isfinite(la) & np.isfinite(lo) & ~((la >= a) & (la <= b) & (lo >= c) & (lo <= d))
            X[np.ix_(away, [5, 6, 8, 9])] = 0
        return self.predict_features(X)


class Ablation(_Base):
    """KAMMA-MET-02"""
    def setup(self):
        import lightgbm as lgb
        self.m = {p.stem: lgb.Booster(model_file=str(p)) for p in sorted(self.dir.glob("*.txt"))}

    def predict(self, rows):
        X = self.table(rows)
        return {k: m.predict(X) for k, m in self.m.items()}


class Radarfall(_Base):
    """KAMMA-MET-03"""
    def setup(self):
        from .nets import RadarNet
        self.t, self.n = Trees(self.dir / "trees.npz"), _net(RadarNet(), self.dir / "net.safetensors")

    def predict(self, x, patches):
        """x: (n, 19) cell features, patches: (n, 3, 7, 11) uint8. Returns the combined logit per radar cell."""
        import torch
        x = np.asarray(x, np.float32)
        s = ((x - np.array(self.cfg["mean"])) / np.array(self.cfg["std"])).astype(np.float32)
        with torch.no_grad():
            b = self.n(torch.from_numpy(np.asarray(patches)).float() / 255, torch.from_numpy(s)).numpy()
        return (self.t.raw(x) + b) / 2


class Crater(_Base):
    """KAMMA-CRA-01"""
    def setup(self):
        from .nets import CraterNet
        self.n = [_net(CraterNet(), self.dir / f"net_fold{i}.safetensors") for i in range(self.cfg["folds"])]

    @staticmethod
    def normalise(z, radius_m):
        z = np.asarray(z, np.float32)
        yy, xx = np.mgrid[0:64, 0:64].astype(np.float32) / 64 - 0.5
        A = np.stack([np.ones(4096, np.float32), xx.ravel(), yy.ravel()], 1)
        v = z.reshape(len(z), -1)
        r = v - v @ np.linalg.pinv(A).T @ A.T
        med = np.median(r, 1, keepdims=True)
        s = np.maximum(1.4826 * np.median(np.abs(r - med), 1), 0.5)
        k0 = np.clip(r / s[:, None], -8, 8).reshape(-1, 64, 64)
        k1 = np.broadcast_to((np.log10(s / np.asarray(radius_m, np.float32)) + 2.5)[:, None, None], k0.shape)
        return np.stack([k0, k1], 1).astype(np.float32)

    def predict(self, heights_m, radius_m, fold=None):
        """heights_m: (n, 64, 64) terrain without gaps, 4 radii wide, centred on the suspected structure; radius_m: (n,)."""
        import torch
        x = torch.from_numpy(self.normalise(heights_m, radius_m))
        with torch.no_grad():
            p = [torch.sigmoid(n(x)).numpy() for i, n in enumerate(self.n) if fold in (None, i)]
        return np.mean(p, 0)


class Mover(_Base):
    """KAMMA-AST-01"""
    def setup(self):
        from .nets import MoverNet
        self.t, self.n = Trees(self.dir / "trees.npz"), _net(MoverNet(), self.dir / "net.safetensors")

    def predict(self, stamps, measurements, batch=256):
        """stamps: (n, 3, 63, 63) ZTF cutouts in the order science, reference, difference.
        measurements: dicts with the 15 ZTF alert fields named in config.json. Returns the probability of a moving object."""
        import torch
        f = self.cfg["measurements"]
        raw = np.array([[N if r.get(k) is None else float(r[k]) for k in f] for r in measurements], np.float32)
        ok = np.isfinite(raw)
        i = {k: f.index(k) for k in f}
        t, x = raw.copy(), np.where(ok, raw, 0)
        for k in ("distnr", "distpsnr1"):
            t[:, i[k]] = np.log10(np.clip(raw[:, i[k]], 0.05, 99))
            x[:, i[k]] = np.log10(np.clip(np.where(ok[:, i[k]], raw[:, i[k]], 99), 0.05, 99))
        t[:, i["scorr"]] = np.log10(np.clip(raw[:, i["scorr"]], 1, 1e4))
        x[:, i["scorr"]] = np.log10(np.clip(x[:, i["scorr"]], 1, 1e4))
        snr = np.float32(1.0857) / t[:, i["sigmapsf"]]
        t = np.column_stack([t, snr, t[:, i["magpsf"]] - t[:, i["magnr"]], 10 ** t[:, i["distnr"]] * snr])
        p = np.clip(self.t.proba(t), 1e-6, 1 - 1e-6)
        x = np.concatenate([x, ok], 1).astype(np.float32)
        x = ((x - np.array(self.cfg["mean"], np.float32)) / np.array(self.cfg["std"], np.float32)).astype(np.float32)
        out = []
        for a in range(0, len(x), batch):
            s = np.nan_to_num(np.asarray(stamps[a:a + batch], np.float32))
            b = torch.zeros((len(s), 3, 64, 64))
            b[:, :, :63, :63] = torch.from_numpy(np.sign(s) * np.log1p(np.abs(s)))
            m = torch.from_numpy(x[a:a + batch])
            with torch.no_grad():
                v = [self.n(torch.rot90(b.flip(-1) if q else b, r, (2, 3)), m) for q in (False, True) for r in range(4)]
            out.append(torch.stack(v, 1).mean(1).numpy())
        return sigmoid((np.concatenate(out) + np.log(p / (1 - p))) / 2)


class Track(_Base):
    """KAMMA-AST-02"""
    def setup(self):
        self.t = Trees(self.dir / "trees.npz")

    def predict(self, rows):
        return self.t.proba(self.table(rows))


class Material(_Base):
    """KAMMA-MAT-01"""
    def setup(self):
        import lightgbm as lgb
        self.m = lgb.Booster(model_str=gzip.open(self.dir / "model.txt.gz", "rt").read())

    def predict(self, rows):
        return self.m.predict(self.table(rows))


class Spectra(_Base):
    """KAMMA-MAT-02"""
    def setup(self):
        from .nets import SpectraNet
        self.n = _net(SpectraNet(), self.dir / "net.safetensors")

    def predict(self, reflectance, error, flag=None):
        """(n, 16) Gaia DR3 reflectance (1 at 550 nm), its error and flag (0 = good). Returns (n, 9) class probabilities."""
        import torch
        r, e = np.array(reflectance, np.float32), np.array(error, np.float32)
        good = np.isfinite(r) & (True if flag is None else np.asarray(flag) == 0)
        wl = np.array(self.cfg["wavelengths_nm"], float)
        for j in range(len(r)):
            r[j] = np.interp(wl, wl[good[j]], r[j][good[j]]) if good[j].sum() >= 2 else 1.0
        e = np.where(good, e, 1.0)
        x = np.stack([(r - 1) / 0.25, np.log10(np.clip(e, 1e-4, 1)) + 2, good], 1).astype(np.float32)
        with torch.no_grad():
            return torch.softmax(self.n(torch.from_numpy(x)), 1).numpy()


class Albedo(_Base):
    """KAMMA-MAT-03"""
    def setup(self):
        self.t = {q: Trees(self.dir / f"trees_{q}.npz") for q in ("mid", "q10", "q90")}

    def predict(self, rows):
        """Gaia reflectances r374..r1034, a, e, i, H and optional SDSS colours. steigung and band1 are filled in if absent."""
        rows = [dict(r) for r in rows]
        for r in rows:
            if "steigung" not in r and {"r814", "r462"} <= set(r):
                r["steigung"] = r["r814"] - r["r462"]
            b = ["r946", "r990", "r1034", "r770", "r814", "r858"]
            if "band1" not in r and set(b) <= set(r):
                r["band1"] = np.mean([r[k] for k in b[:3]]) - np.mean([r[k] for k in b[3:]])
        X = self.table(rows)
        return {q: 10 ** t.raw(X) for q, t in self.t.items()}


class Family(_Base):
    """KAMMA-FAM-01"""
    def setup(self):
        from .nets import FamilyNet
        self.n = {False: _net(FamilyNet(), self.dir / "net.safetensors"), True: _net(FamilyNet(), self.dir / "net_strict.safetensors")}

    def predict(self, rows, strict=False):
        """Material inputs that are left out are set to "unknown", as in training.
        strict=True uses the version that names a family only when it is fairly sure (fewer families found, fewer false members)."""
        import torch
        X = self.table([{**{k: 0.0 for k in self.cfg["features"] if k.startswith(("mat_", "lalb", "hat_"))}, **r} for r in rows])
        X = ((X.astype(np.float32) - np.array(self.cfg["mean"], np.float32)) / np.array(self.cfg["std"], np.float32)).astype(np.float32)
        with torch.no_grad():
            return torch.softmax(self.n[strict](torch.from_numpy(X)), 1).numpy()


_CLASSES = {"KAMMA-MET-01": Bolide, "KAMMA-MET-02": Ablation, "KAMMA-MET-03": Radarfall, "KAMMA-CRA-01": Crater,
            "KAMMA-AST-01": Mover, "KAMMA-AST-02": Track, "KAMMA-MAT-01": Material, "KAMMA-MAT-02": Spectra,
            "KAMMA-MAT-03": Albedo, "KAMMA-ROT-01": Spin, "KAMMA-FAM-01": Family,
            "KAMMA-AST-03": _i.Streak, "KAMMA-AST-04": _c.Comet, "KAMMA-PLA-01": _c.Transit, "KAMMA-BIO-01": _i.Biosphere,
            "KAMMA-TEC-01": _c.Dyson, "KAMMA-JUP-01": _i.Vortex, "KAMMA-STA-01": _c.Dwarf, "KAMMA-STA-02": _c.Disk,
            "KAMMA-PSR-01": _c.Pulsar, "KAMMA-XRY-01": _c.Accretor, "KAMMA-GAM-01": _c.Gamma, "KAMMA-FRB-01": _c.Burst,
            "KAMMA-TRA-01": _c.Transient, "KAMMA-NEB-01": _i.Bubble, "KAMMA-GAL-01": _i.Galaxy, "KAMMA-GAL-02": _i.Tidal,
            "KAMMA-GAL-03": _c.Subhalo, "KAMMA-GAL-04": _c.Dim, "KAMMA-AGN-01": _c.Nucleus, "KAMMA-QSO-01": _c.Quasar,
            "KAMMA-QSO-02": _c.Redshift, "KAMMA-LSS-01": _c.Cluster, "KAMMA-LSS-02": _c.Web, "KAMMA-JET-01": _i.Jet}
_NAMES = {"Kamma" + c.__name__: i for i, c in _CLASSES.items()}


def load(name, folder=None):
    """Load a model by Credit ID ("KAMMA-MET-01") or name ("KammaBolide").
    folder: where config.json and the weights are, if not in models/<ID> of this repository (for example a Hugging Face download)."""
    i = _NAMES.get(name, name)
    if i not in _CLASSES:
        raise KeyError(f"{name}: choose one of {sorted(_CLASSES)} or {sorted(_NAMES)}")
    return _CLASSES[i](Path(folder) if folder else ROOT / i)
