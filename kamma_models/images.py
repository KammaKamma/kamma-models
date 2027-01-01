"""Models that read pictures, spectra and particle lists (new in 1.1.0)."""
import numpy as np

from .base import Base, net


class _Picture(Base):
    """RGB pictures as (n, size, size, 3) uint8. The answer is the average over four rotations."""
    kind = "plain"

    def setup(self):
        from .nets import image_net
        self.n = net(image_net(self.kind, len(self.cfg["classes"])), self.dir / "net.safetensors")

    def predict(self, pictures, batch=256):
        import torch
        x = np.asarray(pictures)
        s = self.cfg["size"]
        if x.ndim != 4 or x.shape[1:] != (s, s, 3) or x.dtype != np.uint8:
            raise ValueError(f"expected uint8 pictures of shape (n, {s}, {s}, 3)")
        out = []
        for a in range(0, len(x), batch):
            t = torch.from_numpy(x[a:a + batch].copy()).permute(0, 3, 1, 2).float() / 255
            with torch.no_grad():
                out.append(sum(torch.softmax(self.n(torch.rot90(t, k, (2, 3))), 1) for k in range(4)) / 4)
        return torch.cat(out).numpy()


class Galaxy(_Picture):
    """KAMMA-GAL-01"""
    kind = "galaxy"


class Tidal(_Picture):
    """KAMMA-GAL-02"""


class Bubble(_Picture):
    """KAMMA-NEB-01"""


class Vortex(_Picture):
    """KAMMA-JUP-01"""


class Streak(Base):
    """KAMMA-AST-03"""
    def setup(self):
        from .nets import image_net
        self.n = net(image_net("streak", len(self.cfg["classes"])), self.dir / "net.safetensors")

    def predict(self, stamps, batch=256):
        """stamps: (n, 3, 63, 63) ZTF cutouts in the order science, reference, difference. Returns (n, 5) class probabilities."""
        import torch
        out = []
        for a in range(0, len(stamps), batch):
            s = np.nan_to_num(np.asarray(stamps[a:a + batch], np.float32))
            b = torch.zeros((len(s), 3, 64, 64))
            b[:, :, :63, :63] = torch.from_numpy(np.sign(s) * np.log1p(np.abs(s)))
            with torch.no_grad():
                out.append(torch.softmax(self.n(b.clamp(-12, 12) / 4), 1))
        return torch.cat(out).numpy()


class Biosphere(Base):
    """KAMMA-BIO-01"""
    def setup(self):
        from .nets import BiosphereNet
        self.n = net(BiosphereNet(), self.dir / "net.safetensors")
        a, b = self.cfg["wavelength_range_um"]
        self.grid = np.exp(np.linspace(np.log(a), np.log(b), self.cfg["points"])).astype(np.float32)

    def predict_grid(self, x):
        """x: (n, 160) transit depth divided by its noise on self.grid, median removed."""
        import torch
        with torch.no_grad():
            return torch.softmax(self.n(torch.from_numpy(np.asarray(x, np.float32))[:, None]), 1).numpy()

    def predict(self, wavelength_um, depth, error):
        """One transmission spectrum that covers 0.6 to 12 micrometres (larger depth = more absorption). Returns 7 class probabilities."""
        w, d, e = (np.asarray(v, float) for v in (wavelength_um, depth, error))
        o = np.argsort(w)
        if w.min() > self.grid[0] * 1.02 or w.max() < self.grid[-1] * .98:
            raise ValueError("the spectrum has to cover 0.6 to 12 micrometres")
        x = np.interp(self.grid, w[o], d[o]) / np.interp(self.grid, w[o], e[o])
        return self.predict_grid((x - np.sort(x)[(len(x) - 1) // 2])[None])[0]


class Jet(Base):
    """KAMMA-JET-01"""
    def setup(self):
        from .nets import JetNet
        self.n = net(JetNet(), self.dir / "net.safetensors")

    def predict(self, jets, batch=2048):
        """jets: (n, particles, 4) with transverse momentum in GeV, rapidity, azimuth (unwrapped) and PDG particle number, unused rows 0.
        Returns the probability that a light quark (not a gluon) started the jet."""
        import torch
        X = np.asarray(jets, np.float32)
        pt = X[..., 0]
        m = pt > 0
        z = pt / pt.sum(1, keepdims=True)
        y, p = (np.where(m, X[..., k] - (z * X[..., k]).sum(1, keepdims=True), 0) for k in (1, 2))
        a = np.abs(X[..., 3])
        charge = np.sign(X[..., 3]) * np.isin(a, [211, 321, 2212, 11, 13])
        kinds = [a == 22, a == 211, a == 321, a == 2212, (a == 130) | (a == 2112), a == 11, a == 13]
        t = np.stack([np.where(m, np.log(z + 1e-6) / 5 + 1, 0), y / .4, p / .4, charge, *kinds], -1).astype(np.float32)
        with torch.no_grad():
            return torch.cat([torch.sigmoid(self.n(torch.from_numpy(t[i:i + batch]), torch.from_numpy(m[i:i + batch, :, None].astype(np.float32))))
                              for i in range(0, len(t), batch)]).numpy()
