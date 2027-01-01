# KammaVortex · `KAMMA-JUP-01`

**Sorts JunoCam close-ups of Jupiter: vortex, turbulent, cloud bands, featureless.**

Small convolutional network, averaged over four rotations.

## Training and test

2,315 JunoCam cutouts from 24 flybys with volunteer classifications.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation by flyby: 87 % correct on average over the classes, chance 25 %
- Vortices: 79 % correct, 56 % found at 1 % false alarms

## Limits

- Labels are volunteer majorities.
- Only cutouts prepared like those of Jovian Vortex Hunter were tested.

## Use

```python
from kamma_models import load
m = load("KAMMA-JUP-01")
p = m.predict(pictures)          # uint8, (n, 96, 96, 3)
```

**Inputs.** RGB cutouts of 96 × 96 pixels.

## Sources

- [Jovian Vortex Hunter](https://doi.org/10.5281/zenodo.11659728) (Sankar et al., Zooniverse), CC BY 4.0
- JunoCam images: NASA/JPL-Caltech/SwRI/MSSS

## Credit

> Found with the help of KammaVortex v1.0 (KAMMA-JUP-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
