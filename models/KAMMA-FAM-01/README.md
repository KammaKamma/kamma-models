# KammaFamily · `KAMMA-FAM-01`

**Assigns an asteroid to a collisional family or the background.**

Neural network 19-256-256-128-27, output: 25 largest families, other family, background.

## Training and test

921,686 asteroids with AstDyS proper elements. Test: 230,522 held-back ones.

- 84.6 % agree with the AstDyS list. The same network without material data: 84.0 %

## Limits

- **It imitates an existing list.** AstDyS derived the families from the same proper elements. Agreement does not show that the assignment is physically right.
- Interesting are confident disagreements. They are suggestions for a check, not new family members.
- Material inputs help little and may be left out.

## Use

```python
from kamma_models import load
m = load("KAMMA-FAM-01")
p = m.predict([{"a": 2.3615, "e": 0.0988, "sinI": 0.1113, "H": 15.5, "n": 99.19, "g": 36.87, "s": -39.6, "lLCE": 0.2}])
print(m.cfg["classes"][p[0].argmax()])   # fam_4 = Vesta family
```

**Inputs.** AstDyS synthetic proper elements: `a` (au), `e`, `sinI`, `n` (deg/yr), `g`, `s` (arcsec/yr), `H`, `lLCE` (log10 of the Lyapunov exponent column, at least 0.01). Optional: `mat_A` to `mat_X` class probabilities, `lalb` (log10 albedo, -1 if unknown), `hat_material` (1 if given).

## Sources

- [AstDyS-2](https://newton.spacedys.com/astdys/) proper elements and families
- ESA Gaia DR3 (Gaia Collaboration, DPAC)
- [SsODNet](https://ssp.imcce.fr/webservices/ssodnet/), IMCCE (Berthier et al. 2023)

## Credit

> Found with the help of KammaFamily v1.0 (KAMMA-FAM-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
