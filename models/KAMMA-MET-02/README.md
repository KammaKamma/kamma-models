# KammaAblation · `KAMMA-MET-02`

**Predicts at what height a meteor burns out, from its entry values.**

LightGBM, 10/50/90 % quantiles for two targets: end height in km and ln of the effective ablation coefficient (s²/m²).

## Training and test

46,682 Global Meteor Network trajectories. Test: 11,653 randomly held-back ones.

- End height: mean error 1.63 km, against 3.04 km for the physical model with one fixed ablation coefficient (compared on 4,000 test meteors)
- ln ablation coefficient: mean error 0.31
- The 10 % and 90 % limits hold: 14 % of cases lie below and 14 % above

## Limits

- On worldwide meteors from October to December 2026 the error was 1.5 to 1.6 km, below 50 km 7.6 to 12.9 km.
- **Weak for the deep meteors that matter for meteorites:** below 50 km the mean error is 6.1 km (42 test cases).
- The test was a random split, so meteors of the same night can be in both parts.

## Use

```python
from kamma_models import load
import math
m = load("KAMMA-MET-02")
m.predict([{"v_init_kms": 18, "neigung_grad": 45, "ln_m0": math.log(0.01), "h_anf_km": 88, "peak_mag": -3, "sporadisch": 1}])
```

**Inputs.** `v_init_kms` entry speed, `neigung_grad` slope above the horizon in degrees, `ln_m0` natural log of the mass in kg, `h_anf_km` start height, `peak_mag`, `sporadisch` (1 = no shower)

## Sources

- [Global Meteor Network](https://globalmeteornetwork.org/data/), CC BY 4.0 (Vida et al. 2020, 2021)

## Credit

> Found with the help of KammaAblation v1.0 (KAMMA-MET-02) by KammaKamma, https://github.com/KammaKamma/kamma-models
