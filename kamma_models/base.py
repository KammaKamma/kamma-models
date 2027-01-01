"""Shared base classes."""
import json

import numpy as np

N = float("nan")


def net(module, path):
    """Loads a safetensors file into a PyTorch module."""
    from safetensors.torch import load_file
    module.load_state_dict(load_file(str(path)))
    return module.eval()


class Base:
    def __init__(self, folder):
        self.dir = folder
        self.cfg = json.loads((folder / "config.json").read_text(encoding="utf-8"))
        self.setup()

    def table(self, rows):
        """List of dicts -> feature matrix in the trained order. Missing keys or None become NaN."""
        f = self.cfg["features"]
        unknown = set().union(*rows) - set(f)
        if unknown:
            raise KeyError(f"unknown features: {sorted(unknown)}; expected {f}")
        return np.array([[N if r.get(k) is None else float(r[k]) for k in f] for r in rows])


class Catalogue(Base):
    """Models that read catalogue values. ``data`` is a list of dicts, a dict of arrays or a pandas DataFrame with the
    columns listed under "inputs" in config.json. Values that were not measured are left out or set to NaN."""
    text = ()

    def columns(self, data):
        names = self.cfg["inputs"]
        if isinstance(data, (list, tuple)):
            data = {k: [r.get(k) for r in data] for k in set().union(*data)}
        keys = list(data.keys())
        unknown = set(keys) - set(names)
        if unknown:
            raise KeyError(f"unknown inputs: {sorted(unknown)}; expected {list(names)}")
        n = len(data[keys[0]])
        out = {}
        for k in names:
            if k in self.text:
                out[k] = np.array([str(v) for v in data[k]]) if k in keys else np.full(n, "", dtype=object)
            else:
                out[k] = np.array([N if v is None else float(v) for v in data[k]], float) if k in keys else np.full(n, N)
        return out

    def derive(self, c):
        return c

    def matrix(self, data, features=None):
        """Feature matrix in the trained order."""
        with np.errstate(all="ignore"):
            d = self.derive(self.columns(data))
            X = np.stack([np.asarray(d[k], float) for k in features or self.cfg["features"]], 1)
        X[~np.isfinite(X)] = np.nan
        return X
