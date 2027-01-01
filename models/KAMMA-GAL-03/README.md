# KammaSubhalo · `KAMMA-GAL-03`

**Tells dwarf galaxies with dark matter from globular clusters.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs.

## Training and test

729 dwarf galaxies and 383 globular clusters.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation: AUC above 0.999 overall, which is easy because most differ in size
- Borderline sizes of 10 to 60 pc (81 objects), plain version: 95 % correct, simple rule at 30 pc 83 %
- When a part of the inputs is missing or noisier, the AUC drops to 0.963 (plain version of the same model: 0.858).

## Limits

- It does not measure dark matter. It learned which objects have which catalogue label.
- Very small dwarfs such as Bootes V are taken for clusters.

## Use

```python
from kamma_models import load
m = load("KAMMA-GAL-03")
m.predict([{"abs_mag_v": -4.2, "half_light_radius_pc": 35, "ellipticity": 0.3, "surface_brightness": 27.5}])
```

**Inputs.** Absolute V magnitude, half-light radius in parsec, ellipticity, mean surface brightness within that radius (mag/arcsec²).

## Sources

- [Local Volume Database](https://github.com/apace7/local_volume_database) (Pace 2024), CC0

## Credit

> Found with the help of KammaSubhalo v1.0 (KAMMA-GAL-03) by KammaKamma, https://github.com/KammaKamma/kamma-models
