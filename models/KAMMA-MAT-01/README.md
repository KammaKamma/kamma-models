# KammaMaterial · `KAMMA-MAT-01`

**Estimates an asteroid's material from colours, albedo and orbit.**

LightGBM, 27 features, 8 classes: S, C, PD, M, E, V, A, KL.

## Training and test

About 164,000 asteroids with a taxonomy in SsODNet. 5-fold cross-validation, rated only on objects with real spectra.

- 6,414 asteroids with spectra: 73.0 % correct, always the most common class 42.9 %
- 1,628 near-Earth asteroids with spectra: 73.4 % against 71.1 %

## Limits

- **Little use for near-Earth asteroids.** There, metal-rich (M), E and A types were never recognised (0 of 44, 9 and 23).
- The probabilities are off by 10 percentage points on average.
- From the orbit alone it is worse than always guessing S for near-Earth asteroids.

## Use

```python
from kamma_models import load
m = load("KAMMA-MAT-01")
p = m.predict([{"g-r": 0.6, "i-z": -0.3, "log_pV": -0.42, "a": 2.36, "e": 0.09, "i": 6.5, "H": 12, "ist_neo_f": 0}])
print(dict(zip(m.cfg["classes"], p[0])))
```

**Inputs.** AB colours `u-g`, `g-r`, `r-i`, `i-z`, `c-o` (ATLAS), Vega colours `Y-J`, `J-H`, `J-K`, `H-K`, `V-R`, `V-I`, `BV`, phase parameters `G1_V`, `G2_V`, `G1_o`, `G2_o`, `log_pV` (log10 albedo), `pIR_pV`, orbit `a`, `e`, `i`, `q`, `tj`, `H`, `ist_neo_f` (1 = near-Earth), `log_radar_alb`, `sc_oc`. Missing values are allowed.

## Sources

- [SsODNet](https://ssp.imcce.fr/webservices/ssodnet/), IMCCE (Berthier et al. 2023)
- NEOWISE diameters and albedos (NASA/JPL-Caltech)
- JPL Small-Body Database

## Credit

> Found with the help of KammaMaterial v1.0 (KAMMA-MAT-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
