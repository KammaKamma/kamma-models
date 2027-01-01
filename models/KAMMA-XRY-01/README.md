# KammaAccretor · `KAMMA-XRY-01`

**Tells what powers a hard X-ray source: black hole, neutron star, white dwarf or cluster.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs.

## Training and test

1,359 identified sources of the Swift-BAT 105-month survey, matched with WISE, radio, ROSAT and Fermi catalogues.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Plain version, cross-validation: 73 % averaged over classes, 77 % overall
- Published version: AUC 0.954 averaged over classes, 54 % found at 1 % false alarms (plain: 0.949, 50 %)
- When a part of the inputs is missing or noisier, the AUC drops to 0.927 (plain version of the same model: 0.884).
- Jets pointing at us: 66 % found at 1 % false alarms (plain version)

## Limits

- Galaxy clusters (26) and pulsars (32) are rare in training, 65 and 56 % correct.
- The position in the Galaxy is an input, so unusual places lead to wrong answers.

## Use

```python
from kamma_models import load
m = load("KAMMA-XRY-01")
p = m.predict([{"flux": 25, "snr": 12, "spectral_index": 2.0, "spectral_index_lower": 1.8, "spectral_index_upper": 2.2,
                "chi_squared": 5, "l_deg": 120, "b_deg": 40, "w1mpro": 11.0, "w2mpro": 10.2, "w3mpro": 7.5, "w4mpro": 5.0, "ext_flg": 0}])
```

**Inputs.** BAT flux (10⁻¹² erg/cm²/s), signal-to-noise, photon index with limits, chi-squared, Galactic coordinates, WISE magnitudes with `ext_flg`. Optional: `radio_mjy` at 1.4 GHz within 30″, `rosat_likelihood` (2RXS) within 60″, `gamma_energy_flux` (Fermi, erg/cm²/s) within 0.15°.

## Sources

- Swift-BAT 105-month survey (Oh et al. 2018) via [HEASARC](https://heasarc.gsfc.nasa.gov/)
- AllWISE (NASA/JPL-Caltech/UCLA)
- NVSS (Condon et al. 1998) and SUMSS (Mauch et al. 2003)
- 2RXS (Boller et al. 2016)
- Fermi LAT 4FGL-DR4 (Ballet et al. 2023)

## Credit

> Found with the help of KammaAccretor v1.0 (KAMMA-XRY-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
