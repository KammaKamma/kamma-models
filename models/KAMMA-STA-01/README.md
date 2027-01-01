# KammaDwarf · `KAMMA-STA-01`

**Finds brown dwarfs and ultracool stars and estimates their spectral type.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs. The spectral type comes from one gradient-boosted regression.

## Training and test

3,621 ultracool dwarfs and 54,187 field sources.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation: AUC 0.960, 63 % found at 1 % and 84 % at 5 % false alarms
- When a part of the inputs is missing or noisier, the AUC drops to 0.908 (plain version of the same model: 0.875).
- A plain version found 76 % of T dwarfs and 55 % of L dwarfs at 1 % false alarms
- Spectral type: median error 0.95 subclasses, 76 % within 2

## Limits

- Late M and L dwarfs are hard to tell from ordinary red stars.
- Giants, galaxies and reddened stars can look similar. Check proper motion.
- Only 48 Y dwarfs were available, their type is uncertain by more than 2 subclasses.
- The output orders objects well, but it is not a calibrated probability. Set a threshold on your own sample.

## Use

```python
from kamma_models import load
m = load("KAMMA-STA-01")
score, subtype = m.predict([{"j": 15.4, "h": 15.5, "k": 15.6, "w1": 15.1, "w2": 13.2}])
# subtype: 0 = M0, 10 = L0, 20 = T0, 30 = Y0
```

**Inputs.** 2MASS J, H, K and WISE W1, W2 (Vega). Missing J, H, K are allowed.

## Sources

- [UltracoolSheet](https://doi.org/10.5281/zenodo.15802304), CC BY 4.0
- AllWISE (NASA/JPL-Caltech/UCLA)
- 2MASS (University of Massachusetts, IPAC/Caltech, NASA, NSF)
- CatWISE2020 (Marocco et al. 2021)

## Credit

> Found with the help of KammaDwarf v1.0 (KAMMA-STA-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
