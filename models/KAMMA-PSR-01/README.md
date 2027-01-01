# KammaPulsar · `KAMMA-PSR-01`

**Sorts neutron stars by their clock: ordinary, binary, RRAT, magnetar, XDINS.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs.

## Training and test

2,898 pulsars with period and period derivative.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation: AUC 0.927 averaged over classes
- When a part of the inputs is missing or noisier, the AUC drops to 0.874 (plain version of the same model: 0.827).
- Plain version, found at 1 % false alarms: magnetars 91 %, XDINS 86 %, binaries 19 %, RRATs 12.5 %

## Limits

- Only 22 magnetars and 7 XDINS in training.
- Magnetars with a weak field (such as J0418+5732) are missed.
- RRATs differ from ordinary pulsars in their emission, not in their clock.

## Use

```python
from kamma_models import load
m = load("KAMMA-PSR-01")
p = m.predict([{"period_s": 5.54, "period_derivative": 1.1e-10}])
dict(zip(m.cfg["classes"], p[0]))
```

**Inputs.** Period in seconds and its derivative.

## Sources

- [ATNF Pulsar Catalogue](https://www.atnf.csiro.au/research/pulsar/psrcat/) (Manchester et al. 2005)

## Credit

> Found with the help of KammaPulsar v1.0 (KAMMA-PSR-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
