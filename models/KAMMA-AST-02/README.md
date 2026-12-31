# KammaTrack · `KAMMA-AST-02`

**Separates real faint asteroids from chance hits in a multi-image search.**

Boosted trees, 22 features per candidate, motion not used.

## Training and test

135 ZTF quadrant-nights from 6 nights in March and April 2021: 514 known asteroids, 121,383 chance hits from a self-test with shifted images. Always tested on nights not used for training.

- At 5 false alarms per 100 fields: 94.0 % of the real candidates kept, fixed rule 51.6 %
- At 1 per 100: 91.4 % against 38.9 %
- By brightness at 5 per 100: 100 % (brighter than V 19.5), 97 % (19.5 to 20.5), 86 % (20.5 to 21.0), 59 % (fainter)

## Limits

- The rates refer to candidates the search had already found. Many faint asteroids are missed before this step: 73 of 277 known objects at V 20.5 to 21.0 were found in total.
- Only 6 nights of one season.

## Use

```python
from kamma_models import load
m = load("KAMMA-AST-02")
p = m.predict([{"score": 7.2, "n_bilder": 4, "snr_med": 6.1}])   # thresholds are in config.json
```

**Inputs.** `score` search statistic, `n_bilder` images with a measurement, `n_gruppen` separate epochs, `snr_min/med/max/sum`, `psf_min/med` similarity to a star image (1 = perfect), `neg_min` deepest negative residual, `elong_max`, `groesse_med` size relative to the star image, `fluss_chi2` brightness consistency, `pos_rms`, `pos_max` deviation from a straight line (arcsec), `statisch_med/max` other epochs with a star at the same place, `hell_abstand` (arcsec) and `hell_mag` nearest bright star, `im_katalog` share found in the image catalogue, `seeing`, `dichte` star density

## Sources

- [Zwicky Transient Facility](https://www.ztf.caltech.edu/) (Palomar Observatory, Caltech/IPAC)
- SkyBoT, IMCCE

## Credit

> Found with the help of KammaTrack v1.0 (KAMMA-AST-02) by KammaKamma, https://github.com/KammaKamma/kamma-models
