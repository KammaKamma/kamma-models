# KammaSpin · `KAMMA-ROT-01`

**Picks the right rotation period from a Gaia light curve.**

Boosted trees that choose among the 6 strongest peaks of a periodogram.

## Training and test

Gaia DR3 photometry, periods from Ďurech et al. (2023), 8,596 asteroids, 20 % held back.

- 1,718 held-back asteroids: 56.1 % within 2 % of the published period, strongest peak alone 49.4 %
- Confidence above 0.7 (45 % of cases): 87 % correct
- Upper limit: the right period is among the 6 peaks in 71 % of cases

## Limits

- The comparison periods come from the same Gaia measurements.
- With noisier or fewer measurements the rate drops quickly (30 % at the first artificial level, 12 % at the second).
- It assumes two brightness maxima per rotation.

## Use

```python
from kamma_models import load
m = load("KAMMA-ROT-01")
period_h, confidence = m.predict(freq_per_day, power, median_power, magnitudes, time_span_days)
```

**Inputs.** Lomb-Scargle peaks between 0.3 and 30 cycles per day, strongest first, normalised so that power is chi-square reduction divided by twice the variance. Magnitudes reduced to 1 au distance, phase curve removed.

## Sources

- ESA Gaia DR3 (Gaia Collaboration, DPAC)
- Ďurech & Hanuš (2023)
- [Minor Planet Center](https://www.minorplanetcenter.net/)

## Credit

> Found with the help of KammaSpin v1.0 (KAMMA-ROT-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
