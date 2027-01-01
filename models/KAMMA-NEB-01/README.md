# KammaBubble · `KAMMA-NEB-01`

**Finds infrared bubbles around hot stars in WISE images.**

Small convolutional network, averaged over four rotations.

## Training and test

1,500 bubbles and 1,500 comparison fields in the plane of the Milky Way.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation by sky region: 91.4 % correct, AUC 0.969, 64 % of bubbles found at 1 % false alarms

## Limits

- Labels come from volunteers.
- Cutouts have to be centred and about four times as wide as the bubble's radius.
- Real sky has far fewer bubbles than the test.

## Use

```python
from kamma_models import load
m = load("KAMMA-NEB-01")
p = m.predict(pictures)[:, 0]    # uint8, (n, 96, 96, 3)
```

**Inputs.** AllWISE colour cutouts (HiPS `CDS/P/allWISE/color`), 96 × 96 pixels.

## Sources

- Milky Way Project bubbles (Simpson et al. 2012) via [HEASARC](https://heasarc.gsfc.nasa.gov/)
- AllWISE (NASA/JPL-Caltech/UCLA) images via CDS hips2fits

## Credit

> Found with the help of KammaBubble v1.0 (KAMMA-NEB-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
