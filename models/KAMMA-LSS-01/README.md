# KammaCluster · `KAMMA-LSS-01`

**Finds galaxies that belong to a galaxy cluster.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs.

## Training and test

35,113 galaxies of the 2MASS Redshift Survey, 2,457 of them in X-ray clusters.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation by sky region: AUC 0.944, 41 % of members at 1 % false alarms
- When a part of the inputs is missing or noisier, the AUC drops to 0.919 (plain version of the same model: 0.880).
- Number of neighbours alone: AUC 0.905
- Plain version: 50 of 141 clusters with at least 5 galaxies recovered. 19 of 20 groups without X-ray cluster match a known Abell cluster

## Limits

- It needs the whole survey, not single galaxies, and is tuned to the depth of 2MRS (1,500 to 15,000 km/s).
- X-ray catalogues miss faint clusters, so some false alarms are real groups.

## Use

```python
from kamma_models import load
m = load("KAMMA-LSS-01")
p = m.predict(ra, dec, cz, k_mag, morph)      # arrays for the whole survey
```

**Inputs.** Position in degrees, `cz` in km/s, 2MASS K magnitude, morphological type (T type, NaN allowed). Galactic latitude above 10°. Needs scipy.

## Sources

- 2MASS Redshift Survey (Huchra et al. 2012)
- MCXC (Piffaretti et al. 2011) via [HEASARC](https://heasarc.gsfc.nasa.gov/)

## Credit

> Found with the help of KammaCluster v1.0 (KAMMA-LSS-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
