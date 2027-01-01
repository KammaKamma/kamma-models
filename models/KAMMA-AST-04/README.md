# KammaComet · `KAMMA-AST-04`

**Finds comet-like orbits among asteroids.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs.

## Training and test

1,454 bound comets and about 297,000 asteroids (the hardest ones enriched).

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation: AUC 0.989, 93 % of comets found at 1 % false alarms
- When a part of the inputs is missing or noisier, the AUC drops to 0.980 (plain version of the same model: 0.949).
- An earlier plain version found 95.6 % at 0.1 % false alarms on 162,673 random asteroids it had not seen. The published version was not measured on that sample.

## Limits

- It sees only the orbit. A comet-like orbit does not show activity.
- The output orders objects well, but it is not a calibrated probability. Set a threshold on your own sample.
- Orbits from a single opposition are uncertain and often look unusual.

## Use

```python
from kamma_models import load
m = load("KAMMA-AST-04")
m.predict([{"a_au": 17.8, "e": 0.967, "i_deg": 162.3}])
```

**Inputs.** Osculating elements `a_au` (larger than 0), `e`, `i_deg`.

## Sources

- [Minor Planet Center](https://www.minorplanetcenter.net/) (MPCORB)
- [JPL Small-Body Database](https://ssd.jpl.nasa.gov/)

## Credit

> Found with the help of KammaComet v1.0 (KAMMA-AST-04) by KammaKamma, https://github.com/KammaKamma/kamma-models
