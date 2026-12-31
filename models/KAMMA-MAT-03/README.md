# KammaAlbedo · `KAMMA-MAT-03`

**Estimates how dark or bright an asteroid's surface is.**

Boosted trees: middle value and 10/90 % limits.

## Training and test

71,242 asteroids with an albedo in SsODNet (mostly infrared measurements by NEOWISE).

- 4,230 held-back asteroids: median relative error 19 %, rank correlation 0.82
- 61 % are within 25 % of the measured value

## Limits

- The 10 to 90 % range is too narrow: it holds 77 % of the cases, not 80 %.
- Near-Earth asteroids: only 10 in the test, median error 48 %.
- The infrared albedos used as truth have errors of their own.

## Use

```python
from kamma_models import load
m = load("KAMMA-MAT-03")
m.predict([{"r374": 0.86, "r418": 0.90, "r462": 0.95, "r506": 0.98, "r550": 1.0, "a": 2.7, "e": 0.1, "i": 5, "H": 13}])
```

**Inputs.** Gaia reflectances `r374` to `r1034` in steps of 44 nm (1 at 550 nm), `a`, `e`, `i`, `H`, optional SDSS colours `ug`, `gr`, `ri`, `iz` and `n_beob` (number of SDSS observations). Missing values are allowed. `steigung` and `band1` are calculated if the bands are given.

## Sources

- ESA Gaia DR3 (Gaia Collaboration, DPAC)
- [SsODNet](https://ssp.imcce.fr/webservices/ssodnet/), IMCCE (Berthier et al. 2023)
- Sloan Digital Sky Survey

## Credit

> Found with the help of KammaAlbedo v1.0 (KAMMA-MAT-03) by KammaKamma, https://github.com/KammaKamma/kamma-models
