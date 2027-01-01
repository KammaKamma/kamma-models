# KammaGamma · `KAMMA-GAM-01`

**Sorts Fermi gamma-ray sources: pulsar, blazar types and others.**

Five gradient-boosted tree models (weight 0.8) and a small neural network (0.2).

## Training and test

About 3,000 identified sources of the Fermi LAT catalogue 4FGL-DR4.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation: 84 % correct, 67 % averaged over classes (previous version 65 %, 95 % range of the gain 0.6 to 3.0 points)
- AUC: BL Lac 0.96, flat-spectrum quasars 0.95, other galactic 0.97, pulsars 0.98, other extragalactic 0.75

## Limits

- Other extragalactic sources are almost never recognised (6 of 95).
- Unidentified sources are fainter than the known ones, so expect lower accuracy there.
- The 48 inputs have to be prepared from the 4FGL-DR4 table. Names are in `config.json`, partly German.

## Use

```python
from kamma_models import load
m = load("KAMMA-GAM-01")
print(m.cfg["inputs"])            # 48 names
p = m.predict(table)              # dict of arrays or DataFrame
```

**Inputs.** Values from the 4FGL-DR4 table and derived ratios, see `inputs` in `config.json`.

## Sources

- [Fermi LAT 4FGL-DR4](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/) (Abdollahi et al. 2022, Ballet et al. 2023), NASA

## Credit

> Found with the help of KammaGamma v1.0 (KAMMA-GAM-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
