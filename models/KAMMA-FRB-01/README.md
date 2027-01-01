# KammaBurst · `KAMMA-FRB-01`

**Finds single fast radio bursts that look like repeaters.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs.

## Training and test

4,539 bursts of the second CHIME/FRB catalogue, 981 of them from 83 repeating sources.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation by source: AUC 0.915 per burst, 63 % of repeater bursts at 5 % false alarms
- When a part of the inputs is missing or noisier, the AUC drops to 0.862 (plain version of the same model: 0.802).
- A plain version reached AUC 0.84 per source, which is the fairer figure

## Limits

- At strict false-alarm limits few repeaters are found (20 % of bursts at 1 %).
- A few very active repeaters dominate the bursts.
- Some one-off sources in the training data may be repeaters that have not repeated yet.

## Use

```python
from kamma_models import load
m = load("KAMMA-FRB-01")
m.predict([{"width_fitb": 0.002, "bc_width": 0.008, "scat_time": 0.0005, "high_freq": 550, "low_freq": 420, "peak_freq": 480, "sp_idx": 20,
            "sp_run": -90, "n_sub_bursts": 2, "bonsai_snr": 15, "fluence": 4, "flux": 1, "dm_exc_ne2001": 300, "gb": 45}])
```

**Inputs.** Columns of the CHIME/FRB catalogue (seconds, MHz, Jy ms, Jy, pc/cm³, degrees). `n_sub_bursts`: number of sub-bursts.

## Sources

- CHIME/FRB Catalog 2 ([DOI 10.11570/25.0066](https://doi.org/10.11570/25.0066), [arXiv 2601.09399](https://arxiv.org/abs/2601.09399))

## Credit

> Found with the help of KammaBurst v1.0 (KAMMA-FRB-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
