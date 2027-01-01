# KammaBiosphere · `KAMMA-BIO-01`

**Reads a planet's transmission spectrum: dead world, life-like gases or traces of industry.**

One-dimensional convolutional network (289,000 weights).

## Training and test

Simulated spectra with simple absorption bands, 0.6 to 12 µm.

- Correct in 7 classes: 51 % at signal-to-noise 1, 76 % at 2, 86 % at 3, 93 % at 5, 98 % at 10
- Life-like spectra found at 1 % false alarms: 10 % at signal-to-noise 1, 75 % at 3, 95 % at 5

## Limits

- **Simulation only. It has not been tested on a real spectrum.** The bands are strongly simplified.
- No known habitable-zone planet has a spectrum of this quality yet.
- A life-like result only means that the gas mixture resembles the simulated one. It is no evidence of life.

## Use

```python
from kamma_models import load
m = load("KAMMA-BIO-01")
p = m.predict(wavelength_um, depth, error)
print(m.cfg["classes"][p.argmax()])
```

**Inputs.** One spectrum from 0.6 to 12 µm: wavelength, transit depth and its error in the same unit.

## Sources

- Own simulation, no external training data

## Credit

> Found with the help of KammaBiosphere v1.0 (KAMMA-BIO-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
