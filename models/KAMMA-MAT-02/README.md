# KammaSpectra · `KAMMA-MAT-02`

**Reads an asteroid's class from its Gaia spectrum.**

1D convolutional network on 16 wavelengths, 9 classes: A, B, C, D, K, L, S, V, X.

## Training and test

Gaia DR3 reflectance spectra. Pre-trained on SsODNet classes, refined on Mahlke et al. (2022).

- 5-fold cross-validation on 2,875 asteroids of Mahlke et al.: 72.3 % correct, averaged over the classes 49.5 %
- With added noise and missing bands: 65 to 71 %

## Limits

- On other asteroids with classes from SsODNet it was right in 59.5 % of cases.
- Rare classes are often missed, as the lower class average shows.
- The published network was trained on all Mahlke objects after the cross-validation. Testing it on them again gives a figure that is too good.
- Gaia ends at 1034 nm. The 2 µm band is missing, so metal-rich and other X types cannot be told apart.

## Use

```python
from kamma_models import load
m = load("KAMMA-MAT-02")
p = m.predict(reflectance, error, flag)   # each (n, 16), 374 to 1034 nm
```

**Inputs.** `reflectance_spectrum`, `reflectance_spectrum_err` and `reflectance_spectrum_flag` from the Gaia DR3 table `sso_reflectance_spectrum`, sorted by wavelength

## Sources

- ESA Gaia DR3 (Gaia Collaboration, DPAC)
- [SsODNet](https://ssp.imcce.fr/webservices/ssodnet/), IMCCE (Berthier et al. 2023)
- Mahlke, Carry & Mattei (2022)

## Credit

> Found with the help of KammaSpectra v1.0 (KAMMA-MAT-02) by KammaKamma, https://github.com/KammaKamma/kamma-models
