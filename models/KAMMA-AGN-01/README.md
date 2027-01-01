# KammaNucleus · `KAMMA-AGN-01`

**Finds active black holes in galaxies from colours and shape.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs. One file for each type.

## Training and test

80,994 galaxies below redshift 0.45 with DESI spectra and Legacy Survey photometry: 1,468 with broad lines, 1,887 Seyfert 2, the rest star-forming or quiet.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation, broad lines: AUC 0.962, 72 % found at 1 % false alarms
- When a part of the inputs is missing or noisier, the AUC drops to 0.938 (plain version of the same model: 0.905).
- Seyfert 2: AUC 0.917, 40 % found at 1 % false alarms
- When a part of the inputs is missing or noisier, the AUC drops to 0.843 (plain version of the same model: 0.777).
- On a separate test part the plain Seyfert 2 version found 38 % at 1 % false alarms, an earlier reference model 25 %

## Limits

- The class "star-forming or quiet" in training comes from optical lines, so deeply hidden nuclei may be counted as false alarms.
- The output orders objects well, but it is not a calibrated probability. Set a threshold on your own sample.
- Bright nearby galaxies with poor Legacy photometry are not covered.

## Use

```python
from kamma_models import load
m = load("KAMMA-AGN-01")
p = m.predict([{"flux_g": 20, "flux_r": 45, "flux_z": 80, "flux_w1": 120, "flux_w2": 110, "flux_w3": 400,
                "flux_ivar_g": 400, "flux_ivar_r": 200, "flux_ivar_z": 80, "flux_ivar_w1": 4, "flux_ivar_w2": 1, "flux_ivar_w3": 0.002,
                "ebv": 0.03, "morphtype": "DEV", "shape_r": 2.1, "sersic": 4}])
```

**Inputs.** Legacy Survey tractor columns: fluxes in nanomaggies, inverse variances, `ebv`, `morphtype`, `shape_r` in arcseconds, `sersic`.

## Sources

- [DESI Legacy Imaging Surveys](https://www.legacysurvey.org/acknowledgment/), CC BY 4.0
- [DESI](https://data.desi.lbl.gov/doc/acknowledgments/) Data Release 1, CC BY 4.0
- unWISE (Schlafly et al. 2019)

## Credit

> Found with the help of KammaNucleus v1.0 (KAMMA-AGN-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
