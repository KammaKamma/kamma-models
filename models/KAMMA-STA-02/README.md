# KammaDisk · `KAMMA-STA-02`

**Finds young stars with a dust disc.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs.

## Training and test

498 young stars with discs (Herbig-Bell catalogue) and 16,194 neighbouring sources.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation by sky region: AUC 0.984, 82 % found at 1 % and 93 % at 5 % false alarms
- When a part of the inputs is missing or noisier, the AUC drops to 0.953 (plain version of the same model: 0.879).

## Limits

- Active galaxies and dusty giants can look the same.
- Brightness is an input, and the known stars are brighter than the comparison sources.
- The output orders objects well, but it is not a calibrated probability. Set a threshold on your own sample.

## Use

```python
from kamma_models import load
m = load("KAMMA-STA-02")
m.predict([{"j": 9.5, "h": 8.6, "k": 7.9, "w1": 7.0, "w2": 6.4, "w3": 4.2, "w4": 2.1, "w3_snr": 60, "w4_snr": 40}])
```

**Inputs.** 2MASS and WISE magnitudes, `w3_snr` and `w4_snr`. W3 and W4 below signal-to-noise 3 are ignored.

## Sources

- Herbig-Bell Catalog (Herbig & Bell 1988) via [HEASARC](https://heasarc.gsfc.nasa.gov/)
- 2MASS (University of Massachusetts, IPAC/Caltech, NASA, NSF)
- AllWISE (NASA/JPL-Caltech/UCLA)

## Credit

> Found with the help of KammaDisk v1.0 (KAMMA-STA-02) by KammaKamma, https://github.com/KammaKamma/kamma-models
