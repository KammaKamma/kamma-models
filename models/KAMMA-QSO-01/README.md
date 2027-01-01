# KammaQuasar · `KAMMA-QSO-01`

**Separates quasars from stars and galaxies with Gaia and WISE data.**

Gradient-boosted trees. A second file judges sources without WISE data.

## Training and test

513,907 sources with SDSS or DESI spectra, 97,521 held back by sky region, 33,883 of them quasars.

- Held-back sources: AUC 0.9988, 98.6 % at 1 %, 86 % at 0.1 % false alarms
- Fainter than G = 20: 96 % at 1 %. Redshift above 3.2: 95 % at 1 %
- Without WISE: 42.5 % at 1 %
- The gain over a simpler model at 0.1 % is within chance (84.4 to 86.0 %)

## Limits

- In the test 35 % of the sources were quasars, in the sky fewer than 1 %. Expect far more false alarms per quasar there. Dusty red quasars are mostly missing from the training data.
- The mix of stars also differs from the sky. Near the plane of the Milky Way expect more false alarms.
- The output orders objects well, but it is not a calibrated probability. Set a threshold on your own sample.

## Use

```python
from kamma_models import load
m = load("KAMMA-QSO-01")
p = m.predict(table)             # dict of arrays or DataFrame with the columns in m.cfg["inputs"]
```

**Inputs.** Columns of `gaia_source` (DR3), CatWISE2020 as `cw1`, `cw1e`, `cw2`, `cw2e`, AllWISE `w1mpro` to `w3sigmpro`. Missing columns are allowed.

## Sources

- ESA Gaia DR3 (Gaia Collaboration, DPAC)
- CatWISE2020 (Marocco et al. 2021)
- AllWISE (NASA/JPL-Caltech/UCLA)
- [Sloan Digital Sky Survey](https://www.sdss.org/), CC BY 4.0
- [DESI](https://data.desi.lbl.gov/doc/acknowledgments/) Data Release 1, CC BY 4.0

## Credit

> Found with the help of KammaQuasar v1.0 (KAMMA-QSO-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
