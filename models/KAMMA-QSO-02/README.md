# KammaRedshift · `KAMMA-QSO-02`

**Estimates the redshift of a quasar without a spectrum from the ground.**

Gradient-boosted trees over redshift ranges. They combine colours with the redshift from Gaia's own low-resolution spectra and its known confusions.

## Training and test

Quasars with SDSS or DESI redshifts, tested on 33,870 held-back ones.

- Normalised spread 0.022, 26 % off by more than 0.1. Colours alone: 0.11 and 39 %
- Where Gaia gives a redshift (24,688): 18 % off by more than 0.1, Gaia's own value 36 %
- In a sample of 787 test quasars, confidence above 0.9 (38 % of them): 2 % off by more than 0.1

## Limits

- Without a Gaia redshift it is a colour estimate with 45 % outliers.
- It assumes that the object is a quasar. Use KammaQuasar first.

## Use

```python
from kamma_models import load
m = load("KAMMA-QSO-02")
z, confidence = m.predict(table)
```

**Inputs.** The inputs of KammaQuasar and from Gaia's `qso_candidates`: `redshift_qsoc`, its limits, `flags_qsoc`, `zscore_qsoc`, `ccfratio_qsoc`.

## Sources

- ESA Gaia DR3 (Gaia Collaboration, DPAC)
- CatWISE2020 (Marocco et al. 2021)
- AllWISE (NASA/JPL-Caltech/UCLA)
- [Sloan Digital Sky Survey](https://www.sdss.org/), CC BY 4.0
- [DESI](https://data.desi.lbl.gov/doc/acknowledgments/) Data Release 1, CC BY 4.0

## Credit

> Found with the help of KammaRedshift v1.0 (KAMMA-QSO-02) by KammaKamma, https://github.com/KammaKamma/kamma-models
