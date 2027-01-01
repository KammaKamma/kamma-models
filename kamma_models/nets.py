"""PyTorch network definitions. Layer names match the weight files."""
import torch
from torch import nn
import torch.nn.functional as F


class RadarNet(nn.Module):
    def __init__(self, nx=19):
        super().__init__()
        c = lambda a, b: nn.Sequential(nn.Conv2d(a, b, 3, padding=1), nn.BatchNorm2d(b), nn.GELU())
        self.f = nn.Sequential(c(3, 32), c(32, 48), c(48, 48), nn.MaxPool2d(2), c(48, 64), c(64, 64))
        self.k = nn.Sequential(nn.Linear(64 * 3 + nx, 96), nn.GELU(), nn.Dropout(.2), nn.Linear(96, 1))

    def forward(self, b, x):
        h = self.f(b)
        return self.k(torch.cat([h.mean((2, 3)), h.amax((2, 3)), h[:, :, h.shape[2] // 2, h.shape[3] // 2], x], 1))[:, 0]


class _Block(nn.Module):
    def __init__(self, a, b, s):
        super().__init__()
        self.c1 = nn.Conv2d(a, b, 3, s, 1, bias=False); self.b1 = nn.BatchNorm2d(b)
        self.c2 = nn.Conv2d(b, b, 3, 1, 1, bias=False); self.b2 = nn.BatchNorm2d(b)
        self.kurz = nn.Sequential() if (a == b and s == 1) else nn.Sequential(nn.Conv2d(a, b, 1, s, bias=False), nn.BatchNorm2d(b))

    def forward(self, x):
        y = F.relu(self.b1(self.c1(x)))
        return F.relu(self.b2(self.c2(y)) + self.kurz(x))


class CraterNet(nn.Module):
    def __init__(self, b=32):
        super().__init__()
        self.start = nn.Sequential(nn.Conv2d(2, b, 3, 1, 1, bias=False), nn.BatchNorm2d(b), nn.ReLU())
        self.stufen = nn.Sequential(_Block(b, b, 1), _Block(b, 2 * b, 2), _Block(2 * b, 2 * b, 1), _Block(2 * b, 4 * b, 2),
                                    _Block(4 * b, 4 * b, 1), _Block(4 * b, 8 * b, 2), _Block(8 * b, 8 * b, 1))
        self.kopf = nn.Sequential(nn.Dropout(0.2), nn.Linear(8 * b, 1))

    def forward(self, x):
        return self.kopf(self.stufen(self.start(x)).mean((2, 3)))[:, 0]


class _Branch(nn.Module):
    def __init__(self, i=3, b=32):
        super().__init__()
        def blk(a, c): return nn.Sequential(nn.Conv2d(a, c, 3, padding=1), nn.BatchNorm2d(c), nn.ReLU(), nn.Conv2d(c, c, 3, padding=1), nn.BatchNorm2d(c), nn.ReLU())
        self.n = nn.Sequential(blk(i, b), nn.MaxPool2d(2), blk(b, 2 * b), nn.MaxPool2d(2), blk(2 * b, 4 * b), nn.MaxPool2d(2), blk(4 * b, 8 * b))

    def forward(self, x):
        y = self.n(x)
        return torch.cat([y.mean((2, 3)), y.amax((2, 3))], 1)


class MoverNet(nn.Module):
    def __init__(self, n_mess=30, b=32):
        super().__init__()
        self.bild = _Branch(3, b)
        self.mess = nn.Sequential(nn.Linear(n_mess, 128), nn.ReLU(), nn.Linear(128, 128), nn.ReLU())
        self.gemein = nn.Sequential(nn.Linear(16 * b + 128, 256), nn.ReLU(), nn.Dropout(0.2), nn.Linear(256, 64), nn.ReLU())
        self.kopf = nn.Linear(64, 1)

    def forward(self, bild, mess):
        return self.kopf(self.gemein(torch.cat([self.bild(bild), self.mess(mess)], 1)))[:, 0]


class SpectraNet(nn.Module):
    def __init__(self, out=9, b=48):
        super().__init__()
        self.f = nn.Sequential(nn.Conv1d(3, b, 3, padding=1), nn.GroupNorm(4, b), nn.SiLU(),
                               nn.Conv1d(b, b, 3, padding=1), nn.GroupNorm(4, b), nn.SiLU(),
                               nn.Conv1d(b, b, 3, padding=2, dilation=2), nn.GroupNorm(4, b), nn.SiLU())
        self.k = nn.Sequential(nn.Flatten(), nn.Dropout(0.2), nn.Linear(b * 16, 128), nn.SiLU(), nn.Linear(128, out))

    def forward(self, x):
        return self.k(self.f(x))


class FamilyNet(nn.Module):
    def __init__(self, i=19, out=27, b=256):
        super().__init__()
        self.n = nn.Sequential(nn.Linear(i, b), nn.SiLU(), nn.Linear(b, b), nn.SiLU(), nn.Linear(b, b // 2), nn.SiLU(), nn.Linear(b // 2, out))

    def forward(self, x):
        return self.n(x)


class ImageNet(nn.Module):
    """Small image classifier used by KammaGalaxy, KammaTidal, KammaBubble, KammaVortex and KammaStreak."""
    def __init__(self, steps, head):
        super().__init__()
        c = lambda a, b, s: nn.Sequential(nn.Conv2d(a, b, 3, s, 1), nn.GroupNorm(4, b), nn.SiLU())
        self.f = nn.Sequential(*[c(*t) for t in steps])
        self.k = head

    def forward(self, x):
        h = self.f(x)
        return self.k(torch.cat([h.mean((2, 3)), h.amax((2, 3))], 1))


def image_net(kind, classes):
    if kind == "galaxy":
        b = 32
        return ImageNet([(3, b, 1), (b, b, 1), (b, 2 * b, 2), (2 * b, 2 * b, 1), (2 * b, 4 * b, 2), (4 * b, 4 * b, 1), (4 * b, 6 * b, 2), (6 * b, 6 * b, 2)],
                        nn.Sequential(nn.Linear(12 * b, 128), nn.SiLU(), nn.Dropout(.3), nn.Linear(128, classes)))
    b = 24
    if kind == "streak":
        return ImageNet([(3, b, 1), (b, 2 * b, 2), (2 * b, 2 * b, 1), (2 * b, 4 * b, 2), (4 * b, 4 * b, 1), (4 * b, 4 * b, 2), (4 * b, 4 * b, 2)],
                        nn.Sequential(nn.Linear(8 * b, 96), nn.SiLU(), nn.Dropout(.2), nn.Linear(96, classes)))
    return ImageNet([(3, b, 1), (b, 2 * b, 2), (2 * b, 2 * b, 1), (2 * b, 4 * b, 2), (4 * b, 4 * b, 1), (4 * b, 6 * b, 2), (6 * b, 6 * b, 2)],
                    nn.Sequential(nn.Dropout(.3), nn.Linear(12 * b, classes)))


class BiosphereNet(nn.Module):
    def __init__(self):
        super().__init__()
        def bl(a, b, k, p): return nn.Sequential(nn.Conv1d(a, b, k, padding=k // 2), nn.BatchNorm1d(b), nn.GELU(), nn.MaxPool1d(p))
        self.k = nn.Sequential(bl(1, 32, 5, 1), bl(32, 48, 5, 2), bl(48, 64, 5, 2), bl(64, 96, 3, 2))
        self.kopf = nn.Sequential(nn.Flatten(), nn.Linear(96 * 20, 128), nn.GELU(), nn.Dropout(.2), nn.Linear(128, 7))

    def forward(self, x):
        return self.kopf(self.k(torch.asinh(x / 3)))


class JetNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.phi = nn.Sequential(nn.Linear(11, 128), nn.SiLU(), nn.Linear(128, 128), nn.SiLU(), nn.Linear(128, 96), nn.SiLU())
        self.f = nn.Sequential(nn.Linear(192, 128), nn.SiLU(), nn.Dropout(.1), nn.Linear(128, 128), nn.SiLU(), nn.Linear(128, 1))

    def forward(self, x, m):
        h = self.phi(x) * m
        return self.f(torch.cat([h.sum(1) / 20, h.amax(1)], 1))[:, 0]
