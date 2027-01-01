# KammaWeb · `KAMMA-LSS-02`

**Maps the cosmic web: superclusters, filaments and voids.**

Average of several differently trained gradient-boosted tree ensembles, also trained on copies with missing and noisy inputs. One file for each structure.

## Training and test

576,493 SDSS galaxies with catalogue superclusters, filaments and voids.

Figures come from cross-validation with all training steps inside the folds. The published file was then trained on all objects.

- Cross-validation by region: superclusters AUC 0.920, filaments 0.864, voids 0.795
- Plain version on a separate region: 0.866, 0.861 and 0.861, best single density measure 0.80, 0.78 and 0.83

## Limits

- It imitates existing catalogues. Agreement does not prove a structure. Superclusters were marked as spheres of equal volume, a filament as the space within 0.5 Mpc/h of its axis.
- Few objects are found at strict limits (1 %): 22, 11 and 10 %.
- At the edge of a survey densities are too low.

## Use

```python
from kamma_models import load
m = load("KAMMA-LSS-02")
p = m.predict(xyz, weight)       # {"supercluster": ..., "filament": ..., "void": ...}
```

**Inputs.** Galaxy positions in Mpc/h (redshift distance) as (n, 3) and the weight 1/completeness at that distance (1 to 9 in training). Needs scipy.

## Sources

- [Sloan Digital Sky Survey](https://www.sdss.org/), CC BY 4.0
- Galaxies and filaments: Tempel et al. (2014). Superclusters: Liivamägi et al. (2012). Voids: Varela et al. (2012), all via [VizieR](https://vizier.cds.unistra.fr/)

## Credit

> Found with the help of KammaWeb v1.0 (KAMMA-LSS-02) by KammaKamma, https://github.com/KammaKamma/kamma-models
