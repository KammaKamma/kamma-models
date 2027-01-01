# KammaTransient · `KAMMA-TRA-01`

**Sorts bright flashes in the sky by their light curve: supernova types, nova, torn star.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs. One file with redshift, one without.

## Training and test

2,336 transients with a spectrum from the ZTF Bright Transient Survey, 9 classes.

- With redshift: AUC 0.944 averaged over classes, 55 % found at 1 % false alarms
- When a part of the inputs is missing or noisier, the AUC drops to 0.920 (plain version of the same model: 0.881).
- Without redshift: AUC 0.922, 40 % found at 1 %
- Plain version, average over classes: 65 % correct with redshift, 49 % without
- Torn stars (tidal disruption events), plain version: 65 to 70 % found at 1 % false alarms

## Limits

- Only 40 torn stars, 15 novae and 10 "other" objects in training.
- Ordinary types were thinned out, so the output does not reflect how common they are in the sky.
- The survey covers objects brighter than about 19 mag.

## Use

```python
from kamma_models import load
m = load("KAMMA-TRA-01")
p = m.predict([[(60000.2, 1, 18.9), (60003.2, 2, 18.5), (60006.2, 1, 18.1), (60012.3, 1, 18.4), (60020.2, 2, 18.6)]],
              [{"duration_d": 30, "rise_d": 10, "fade_d": 20, "peak_mag": 18.1, "peak_band": "g", "b_deg": 40, "a_v": 0.1}])
```

**Inputs.** Light curve as (day, band, magnitude) with band 1 = g and 2 = r, plus survey values: `duration_d`, `rise_d`, `fade_d` (and `..._is_limit` = 1 if only a limit), `peak_mag`, `peak_band`, `b_deg`, `a_v`. Optional: `redshift`, `peak_abs_mag`.

## Sources

- ZTF Bright Transient Survey (Fremling et al. 2020, Perley et al. 2020)
- [ALeRCE](https://alerce.science/) light curves (Förster et al. 2021)
- [Zwicky Transient Facility](https://www.ztf.caltech.edu/)

## Credit

> Found with the help of KammaTransient v1.0 (KAMMA-TRA-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
