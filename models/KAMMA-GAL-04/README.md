# KammaDim · `KAMMA-GAL-04`

**Finds gas clouds that may be galaxies without visible stars.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs.

## Training and test

25,434 radio sources of ALFALFA, 344 of them without an optical counterpart.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation by sky region: AUC 0.848, 23 % found at 1 % and 48 % at 5 % false alarms
- When a part of the inputs is missing or noisier, the AUC drops to 0.818 (plain version of the same model: 0.760).

## Limits

- **Weak.** Most suggestions are ordinary galaxies.
- Many sources without a counterpart are tidal gas near a neighbour, not dark galaxies (127 of 344 have one within 0.3 Mpc).

## Use

```python
from kamma_models import load
m = load("KAMMA-GAL-04")
m.predict([{"hi_flux": 0.9, "w50": 35, "w20": 55, "w50_error": 6, "snr": 7, "log_mhi": 7.9, "distance_mpc": 25, "v_helio": 1800, "rms": 2.3,
            "neighbour1_mpc": 0.4, "neighbour5_mpc": 1.5, "neighbour1_log_mhi": 9.2, "neighbour1_dv": 60, "max_neighbour_log_mhi": 9.6}])
```

**Inputs.** ALFALFA columns, and the distance, mass and velocity difference of the neighbours (nearest, fifth nearest, heaviest of five).

## Sources

- ALFALFA (Haynes et al. 2018)

## Credit

> Found with the help of KammaDim v1.0 (KAMMA-GAL-04) by KammaKamma, https://github.com/KammaKamma/kamma-models
