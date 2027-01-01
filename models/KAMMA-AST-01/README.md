# KammaMover · `KAMMA-AST-01`

**Recognises moving small bodies in ZTF alerts.**

Convolutional network on the three image cutouts plus boosted trees on 15 measurements. The network averages 8 rotations and flips.

## Training and test

ZTF alerts from nights in November 2026. Label: known small body from the alert's Minor Planet Center match, or fixed source. Tested on a night not used for training. ZTF's own real/bogus scores and the asteroid match are not inputs.

- AUC 0.9995. At 0.1 % false alarms 93.2 % of known asteroids are recognised (previous model 82.3 %)
- Hardest artificial level (fainter, on top of a star, measurements missing), at 1 % false alarms: 91.7 % (previous model 0 %)

## Limits

- On later nights (December 2026) the AUC was 0.998 or higher, but at 0.1 % false alarms it found between 47 and 95 % per night. Choose the threshold for each night.
- The test figures were measured with the mean of both probabilities. The nightly search and this code use the mean of both logits, which did at least as well in a separate test.
- **One alert is never a discovery.** Several detections must link to a plausible orbit and be checked against known objects.
- A later network of the same series was not compared on this test.

## Use

```python
from kamma_models import load
m = load("KAMMA-AST-01")
p = m.predict(stamps, measurements)   # (n, 3, 63, 63) science, reference, difference; list of dicts
```

**Inputs.** Fields as in the ZTF alert: `magpsf`, `sigmapsf`, `fwhm`, `elong`, `sharpnr`, `chinr`, `scorr`, `classtar`, `distpsnr1`, `sgscore1`, `nbad`, `diffmaglim`, `distnr`, `magnr`, `fid`. Missing values are allowed.

## Sources

- [Zwicky Transient Facility](https://www.ztf.caltech.edu/) (Palomar Observatory, Caltech/IPAC)
- [Minor Planet Center](https://www.minorplanetcenter.net/)

## Credit

> Found with the help of KammaMover v1.0 (KAMMA-AST-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
