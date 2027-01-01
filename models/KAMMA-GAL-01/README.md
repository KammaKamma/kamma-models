# KammaGalaxy · `KAMMA-GAL-01`

**Recognises the shape of a galaxy, including Einstein rings.**

Convolutional network (892,000 weights), averaged over four rotations.

## Training and test

21,785 SDSS pictures of Galaxy10, 4,357 of them held back. Rings were drawn into smooth galaxies.

- Held-back pictures: 91 % correct, most common class alone 63 %
- Smooth 96 %, edge-on disc 97 %, spiral 84 %, face-on disc without arms 74 %
- Simulated rings: 97 % found at 1 %, 95 % at 0.1 % false alarms

## Limits

- **The ring class has never seen a real ring.** 31 real pictures scored above 0.5, mostly ordinary discs.
- Only pictures prepared like Galaxy10 SDSS were tested.

## Use

```python
from kamma_models import load
m = load("KAMMA-GAL-01")
p = m.predict(pictures)          # uint8, (n, 69, 69, 3)
```

**Inputs.** RGB pictures of 69 × 69 pixels, SDSS g, r, i.

## Sources

- [Galaxy10 SDSS](https://doi.org/10.5281/zenodo.10844811) (Leung & Bovy), CC BY 4.0
- Galaxy Zoo (Lintott et al. 2008, 2011)
- [Sloan Digital Sky Survey](https://www.sdss.org/), CC BY 4.0

## Credit

> Found with the help of KammaGalaxy v1.0 (KAMMA-GAL-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
