# KammaDyson · `KAMMA-TEC-01`

**Looks for stars with an infrared excess like a partial Dyson sphere.**

Gradient-boosted trees.

## Training and test

136,708 real stars with Gaia, 2MASS and WISE data. Simulated shells of 100 to 700 K were added to the star light.

- Found at 0.1 % false alarms, coverage 1 to 3 %: 42 % (100 to 200 K) to 89 % (450 to 700 K)
- Coverage 3 to 10 %: 77 to 99 %. Coverage 10 to 90 %: 96 to 100 %
- The threshold is stored as `m.cfg["threshold_0_1_percent_false_alarms"]`

## Limits

- **The shells are simulated.** No Dyson sphere is known.
- The top 0.1 % are false alarms by definition. Warm dust, young stars and background galaxies give the same signal.
- Use clean photometry only: W1 above 8.1 mag, W2 above 6.7 mag, no contamination flags.

## Use

```python
from kamma_models import load
m = load("KAMMA-TEC-01")
m.predict([{"g": 12.0, "bp": 12.5, "rp": 11.4, "j": 10.6, "h": 10.2, "ks": 10.1, "w1": 10.0, "w2": 10.0, "w3": 9.9, "parallax_mas": 5}])
```

**Inputs.** Gaia, 2MASS and WISE magnitudes (Vega) and the parallax in milliarcseconds. `w4` is optional.

## Sources

- ESA Gaia DR3 (Gaia Collaboration, DPAC)
- 2MASS (University of Massachusetts, IPAC/Caltech, NASA, NSF)
- AllWISE (NASA/JPL-Caltech/UCLA)

## Credit

> Found with the help of KammaDyson v1.0 (KAMMA-TEC-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
