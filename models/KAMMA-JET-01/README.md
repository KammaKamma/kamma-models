# KammaJet · `KAMMA-JET-01`

**Tells whether a quark or a gluon started a particle jet.**

Permutation-invariant particle network (deep sets, 72,000 weights).

## Training and test

200,000 simulated jets (Pythia 8, 14 TeV, 500 to 550 GeV), 40,000 held back.

- Held-back jets: AUC 0.902, 74 % of quarks at 10 % gluons
- Another file that includes charm and bottom: AUC 0.894
- Number of particles alone: AUC 0.84

## Limits

- **Simulation only.** Real CMS jets of 2011 have no truth label, their average score (0.60) is plausible but proves nothing.
- Trained for 500 to 550 GeV and jet radius 0.4.

## Use

```python
from kamma_models import load
m = load("KAMMA-JET-01")
p = m.predict(jets)              # (n, particles, 4): pt, rapidity, azimuth, particle number
```

**Inputs.** Transverse momentum in GeV, rapidity, azimuth and PDG particle number, unused rows 0 (format of the EnergyFlow quark and gluon files).

## Sources

- [Pythia 8 quark and gluon jets](https://doi.org/10.5281/zenodo.3164691) (Komiske, Metodiev, Thaler), CC BY 4.0

## Credit

> Found with the help of KammaJet v1.0 (KAMMA-JET-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
