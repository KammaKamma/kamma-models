# KammaTransit · `KAMMA-PLA-01`

**Separates real planets from false alarms in Kepler and TESS transit signals.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs. One file for Kepler, one for TESS.

## Training and test

Kepler: 7,587 signals with a final verdict. TESS: 10,476 rows, which include the Kepler signals.

- Kepler, grouped by star: AUC 0.970, 49 % of planets at 1 % and 84 % at 5 % false alarms
- When a part of the inputs is missing or noisier, the AUC drops to 0.890 (plain version of the same model: 0.807).
- TESS: AUC 0.957, 75 % at 5 % false alarms. The gain over the plain version is not significant here
- A model trained on Kepler alone reached only AUC 0.81 on TESS

## Limits

- It uses catalogue values, not the light curve.
- The verdicts used as truth were partly made from the same values.
- The output orders objects well, but it is not a calibrated probability. Set a threshold on your own sample.

## Use

```python
from kamma_models import load
m = load("KAMMA-PLA-01")
m.predict([{"period_d": 129.9, "duration_h": 5.6, "depth_ppm": 410, "radius_earth": 1.17, "insolation": 0.3,
            "teq_k": 180, "teff_k": 3755, "logg": 4.74, "radius_sun": 0.52}], mission="kepler")
```

**Inputs.** Period in days, transit duration in hours, depth in ppm, planet radius in Earth radii, insolation in units of Earth's, equilibrium temperature, temperature, log g and radius of the star.

## Sources

- [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) (Kepler KOI and TESS TOI tables)

## Credit

> Found with the help of KammaTransit v1.0 (KAMMA-PLA-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
