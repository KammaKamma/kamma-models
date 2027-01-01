# KammaSpin · `KAMMA-ROT-01`

**Picks the right rotation period from a Gaia light curve.**

Two stages. Boosted trees rate the 6 strongest peaks of a periodogram. A second stage (new in version 1.1) compares the suggestions from Gaia DR3 and DR4 and picks one.

## Training and test

**Version 1.1, both stages:** 3,073 asteroids with periods from Ďurech et al. (2026) that no stage had seen.

- 37.1 % within 2 % of the published period. First stage alone: 34.1 % with DR4, 19.8 % with DR3 (95 % range of the gain over DR4: 2.0 to 4.1 points)
- Confidence above 0.9 (17 % of cases): 97 % correct. Above 0.7 (26 %): 90 % correct
- At 90 % correct it delivers 824 periods, the first stage 563
- Upper limit: the right period is among the suggestions in 52 % of cases

**First stage** (`predict`, unchanged since version 1.0): Gaia DR3 photometry, periods from Ďurech et al. (2023), 8,596 asteroids, 20 % held back.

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
period_h, confidence = m.predict_curves(dr3=(time_days, mag, phase_angle), dr4=(time_days, mag, phase_angle))

# first stage alone, from a periodogram
period_h, confidence = m.predict(freq_per_day, power, median_power, magnitudes, time_span_days)
```

**Inputs.** `predict_curves`: for each data release the times in days, the magnitudes reduced to 1 au distance and the phase angles in degrees, at least 15 points. One release is enough, both are better. `predict`: Lomb-Scargle peaks between 0.3 and 30 cycles per day, strongest first, normalised so that power is chi-square reduction divided by twice the variance. Magnitudes reduced to 1 au distance, phase curve removed.

## Sources

- ESA Gaia DR3 and DR4 (Gaia Collaboration, DPAC)
- Ďurech & Hanuš (2023), Ďurech et al. (2026)
- [Minor Planet Center](https://www.minorplanetcenter.net/)

## Credit

> Found with the help of KammaSpin v1.1 (KAMMA-ROT-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
