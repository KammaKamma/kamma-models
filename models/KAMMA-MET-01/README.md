# KammaBolide · `KAMMA-MET-01`

**Reads a finished meteor trajectory and rates brightness, fireball yes/no and type.**

Multi-head neural network, 51 inputs, layers 72-40-24, 11 outputs, 7,973 parameters (NumPy only).

## Training and test

29,357 meteors over Bavaria and surroundings from the Global Meteor Network, October 2019 to November 2026. Test: all 3,443 meteors from 1 September 2026 on, never used for training.

- Peak magnitude: mean error 0.185 mag
- Fireball (magnitude -3 or brighter), 95 in the test: AUC 0.995, average precision 0.895, F1 0.80
- Ceplecha-McCrosky type: 98.6 % correct
- Second test on 24,395 meteors from September 2026 on, most of them outside Bavaria: fireball AUC 0.997, average precision 0.89, magnitude error 0.20 mag

## Limits

- **Trained in Central Europe.** With coordinates from other continents version 1.0 failed (AUC 0.54 to 0.69 on worldwide meteors from October to December 2026). Version 1.1 sets foreign places to the centre of the training region and reaches 0.994 to 0.996 there. The weights are unchanged. `location="keep"` gives the old behaviour.
- **A simple method is almost as good.** The network was compared with simple models trained on the same region. A linear fit reaches 0.192 mag (network 0.186), boosted trees reach 0.165 mag. For fireballs, a logistic regression has average precision 0.92. Sorting by the network's own magnitude output gives 0.93, its fireball output 0.89.
- The input mass is itself derived from the measured light. Recognising a fireball is therefore an easy task here, not a forecast.
- `h_end`, `vinit`, `dauer`, `log_masse` and `log_rest_g` mostly repeat inputs. They are kept for completeness.
- `log_rest_g` and `meteorit` follow a rough physical rule (at least 1 g left, end height 45 km or lower), not recovered stones. The test contained a single positive case. **Do not use `meteorit` to claim a fall.**
- `typ` is computed from inputs the network can see.

## Use

```python
from kamma_models import load
m = load("KAMMA-MET-01")
out = m.predict([{"utc": "2026-10-21T01:12:00", "shower": "ORI", "vinit": 66.1, "vavg": 65.0, "h_beg": 112.0, "h_end": 92.0,
                  "peak_h": 97.0, "duration": 0.6, "mass_kg": 5e-5, "elev": 48.0, "azim": 120.0, "lat_beg": 48.9, "lon_beg": 11.4}])
print(out["mag"], out["feuerball"])
```

**Inputs.** `utc`, `shower` (IAU code, empty for sporadic), `lat_beg`, `lon_beg`, `h_beg`, `lat_end`, `lon_end`, `h_end`, `peak_h` (degrees, km), `azim`, `elev`, `sol_lon`, `ra_geo`, `dec_geo`, `i_deg` (degrees), `vinit`, `vavg`, `vgeo` (km/s), `a_au`, `e`, `q_au`, `tisserand`, `n_stat`, `qc`, `duration` (s), `mass_kg`. Missing values are replaced by the training median.

## Sources

- [Global Meteor Network](https://globalmeteornetwork.org/data/), CC BY 4.0 (Vida et al. 2020, 2021)

## Credit

> Found with the help of KammaBolide v1.1 (KAMMA-MET-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
