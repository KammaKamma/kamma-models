# KammaRadarfall · `KAMMA-MET-03`

**Searches weather radar for echoes of falling stones.**

Boosted trees on 19 numbers plus a small convolutional network on radar cutouts. The output is the mean of both logits.

## Training and test

Simulated meteorite falls placed in real sweeps of the German weather radars. Tested on events that were held back.

- Unfiltered radar data (the kind in current use), 730 falls and 362 runs without one: 30 % found at 4.4 % false alarms. The earlier fixed rule: 15 % at 5.5 %
- Radar closer than 60 km: 57 % against 16 %
- Filtered radar data, 801 falls: 41 % against 16 %, both at 5.0 % false alarms

## Limits

- **Tested on simulated falls only.** No real fall with radar data was available. The echo strength is calculated, not measured.
- The unfiltered test covers one winter day and eight radars.
- The model rates single radar cells. A detection also needs the predicted fall path and a comparison with rotated control positions. That search is not part of this repository.

## Use

```python
from kamma_models import load
m = load("KAMMA-MET-03")
logit = m.predict(x, patches)   # x: (n, 19), patches: (n, 3, 7, 11) uint8
```

**Inputs.** `x`, one row per cell with an echo (dBZ, `now` / `before` / `after` are successive sweeps, background = the larger of before and after, no echo = -32):
0 now, 1 before, 2 after, 3 now minus background, 4 maximum of the cutout, 5 cells in the inner 3x5 window at least 6 dB above background, 6 largest excess there, 7 share of cutout cells with echo, 8 the same for the background, 9 share of the range ring with echo, 10 distance (km), 11 beam height (km), 12 elevation (deg), 13 log10 of the expected share of the fall mass in this cell, 14 margin above the noise level, 15 margin above the echo of a single 100 g stone, 16 Doppler value present (0/1), 17 difference to the predicted radial speed (m/s), 18 predicted radial speed (absolute).
`patches`: before, now, after, 7 rays x 11 range cells, value (dBZ + 32) * 3 clipped to 0..255

## Sources

- [Deutscher Wetterdienst](https://opendata.dwd.de/) radar sweeps, CC BY 4.0

## Credit

> Found with the help of KammaRadarfall v1.0 (KAMMA-MET-03) by KammaKamma, https://github.com/KammaKamma/kamma-models
