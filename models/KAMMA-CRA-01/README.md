# KammaCrater · `KAMMA-CRA-01`

**Looks for impact structures in elevation data (experimental).**

Five convolutional networks (about 2.8 million parameters each), one per cross-validation fold. `predict` averages them.

## Training and test

Synthetic, partly eroded craters inserted into real German terrain, plus real craters. Every real crater was tested with the network that had not seen it.

- Search mode (best of 3 radii and 9 positions), 41 confirmed craters worldwide against 4,379 random places in eastern Germany: AUC 0.81, simple ring rule 0.72
- At 1 % false alarms 15 of 41 found (ring rule 14), at 0.1 % 10 of 41 (ring rule 9)
- Only the 28 craters that still have a surface shape: AUC 0.91 (ring rule 0.77)

## Limits

- **Experimental.** At strict false-alarm limits the gain over the simple rule is one crater, which is within chance.
- With a single cutout at the known position the ring rule is better overall (AUC 0.71 against 0.65). Use the search mode.
- No new crater has been found with it. The average of the five networks was not tested separately.

## Use

```python
from kamma_models import load
m = load("KAMMA-CRA-01")
p = m.predict(heights_m, radius_m)   # (n, 64, 64) metres, (n,) metres
```

**Inputs.** Elevation cutouts without gaps, 64 x 64 pixels, four suspected radii wide, centred on the suspected structure. Trained for radii of 1 to 16 km on 90 m data.

## Sources

- Copernicus DEM GLO-90, © DLR and Airbus, provided by the European Union and ESA

## Credit

> Found with the help of KammaCrater v1.0 (KAMMA-CRA-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
