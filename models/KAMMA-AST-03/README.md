# KammaStreak · `KAMMA-AST-03`

**Finds straight light trails in ZTF image cutouts.**

Convolutional network (343,000 weights) for cutouts of science, reference and difference image.

## Training and test

Real cutouts of four ZTF nights in November 2026 with artificial trails drawn in. Test: another night.

- At 0.1 % false alarms (1 - p(nothing) above 0.9612): long streaks 98 %, short streaks 96 %, one-sided jets 88 %
- At 1 % false alarms (above 0.6974): 99.6, 99.2 and 95 %

## Limits

- **The trails in training and test are simulated.** Real hits in two nights were satellites and image faults.
- A trail in one image is not a discovery. It needs a second detection or a known satellite track.

## Use

```python
from kamma_models import load
m = load("KAMMA-AST-03")
p = m.predict(stamps)          # (n, 3, 63, 63): science, reference, difference
score = 1 - p[:, 0]             # any trail or cross
```

**Inputs.** ZTF alert cutouts of 63 × 63 pixels in their original units.

## Sources

- [Zwicky Transient Facility](https://www.ztf.caltech.edu/) (Palomar Observatory, Caltech/IPAC)

## Credit

> Found with the help of KammaStreak v1.0 (KAMMA-AST-03) by KammaKamma, https://github.com/KammaKamma/kamma-models
