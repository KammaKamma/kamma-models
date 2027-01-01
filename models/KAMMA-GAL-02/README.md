# KammaTidal · `KAMMA-GAL-02`

**Finds disturbed and merging galaxies.**

Small convolutional network, averaged over four rotations.

## Training and test

3,200 galaxies of Galaxy Zoo DECaLS, 800 per class.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation by sky region: 63 % correct. Mergers 75 %, undisturbed 71 %, major disturbance 65 %, minor disturbance 41 %
- Without shape (colours only): 40 %

## Limits

- Minor disturbances are often missed.
- Labels are volunteer majorities.
- All classes were equally common in the test. In the sky most galaxies are undisturbed.

## Use

```python
from kamma_models import load
m = load("KAMMA-GAL-02")
p = m.predict(pictures)          # uint8, (n, 96, 96, 3)
```

**Inputs.** DESI Legacy Survey DR10 colour cutouts, 96 × 96 pixels, width 0.0009/z degrees (0.012 to 0.06).

## Sources

- [Galaxy Zoo DECaLS](https://doi.org/10.5281/zenodo.4573248) (Walmsley et al. 2022), CC BY 4.0
- [DESI Legacy Imaging Surveys](https://www.legacysurvey.org/acknowledgment/), CC BY 4.0

## Credit

> Found with the help of KammaTidal v1.0 (KAMMA-GAL-02) by KammaKamma, https://github.com/KammaKamma/kamma-models
