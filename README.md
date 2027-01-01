# KAMMA models

**English** · [Deutsch](README.de.md)

35 locally trained machine-learning models for astronomy, from meteors and asteroids to planets, stars, galaxies and the cosmic web. Each has a fixed name and a Credit ID, so a find can say exactly which model helped.

### Meteors, falls and craters

| Credit ID | Name | What it does | Test result |
|---|---|---|---|
| `KAMMA-MET-01` | [KammaBolide](models/KAMMA-MET-01) | Reads a finished meteor trajectory and rates brightness, fireball yes/no and type | Fireballs: AUC 0.995, average precision 0.89. Peak brightness within 0.19 mag on average |
| `KAMMA-MET-02` | [KammaAblation](models/KAMMA-MET-02) | Predicts at what height a meteor burns out, from its entry values | End height within 1.6 km on average (physics alone: 3.0 km) |
| `KAMMA-MET-03` | [KammaRadarfall](models/KAMMA-MET-03) | Searches weather radar for echoes of falling stones | Finds 30 % of simulated falls at 4.4 % false alarms (old rule: 15 % at 5.5 %) |
| `KAMMA-CRA-01` | [KammaCrater](models/KAMMA-CRA-01) | Looks for impact structures in elevation data (experimental) | 15 of 41 real craters found at 1 % false alarms (simple ring rule: 14) |

### Asteroids and comets

| Credit ID | Name | What it does | Test result |
|---|---|---|---|
| `KAMMA-AST-01` | [KammaMover](models/KAMMA-AST-01) | Recognises moving small bodies in ZTF alerts | 93 % of known asteroids recognised at 0.1 % false alarms |
| `KAMMA-AST-02` | [KammaTrack](models/KAMMA-AST-02) | Separates real faint asteroids from chance hits in a multi-image search | Keeps 94 % of real asteroids at 5 false alarms per 100 fields (rule: 52 %) |
| `KAMMA-AST-03` | [KammaStreak](models/KAMMA-AST-03) | Finds straight light trails in ZTF image cutouts | Simulated trails: 88 to 98 % found at 0.1 % false alarms |
| `KAMMA-AST-04` | [KammaComet](models/KAMMA-AST-04) | Finds comet-like orbits among asteroids | 93 % of known comets found at 1 % false alarms (orbit alone) |
| `KAMMA-MAT-01` | [KammaMaterial](models/KAMMA-MAT-01) | Estimates an asteroid's material from colours, albedo and orbit | 73 % correct in 8 classes (always the most common class: 43 %). Near-Earth: hardly any gain |
| `KAMMA-MAT-02` | [KammaSpectra](models/KAMMA-MAT-02) | Reads an asteroid's class from its Gaia spectrum | 72 % correct in 9 classes (always the most common class: 42 %) |
| `KAMMA-MAT-03` | [KammaAlbedo](models/KAMMA-MAT-03) | Estimates how dark or bright an asteroid's surface is | Typical error 19 % |
| `KAMMA-ROT-01` | [KammaSpin](models/KAMMA-ROT-01) | Finds the rotation period of an asteroid in Gaia light curves | Asteroids never seen before: 37 % correct (v1.0: 34 %), 97 % when it is very sure (17 % of cases) |
| `KAMMA-FAM-01` | [KammaFamily](models/KAMMA-FAM-01) | Assigns an asteroid to a collisional family or the background | 87 % agreement with the AstDyS family list, 98 % averaged over the classes |

### Planets and signs of life or technology

| Credit ID | Name | What it does | Test result |
|---|---|---|---|
| `KAMMA-PLA-01` | [KammaTransit](models/KAMMA-PLA-01) | Separates real planets from false alarms in Kepler and TESS transit signals | Kepler: AUC 0.970. TESS: AUC 0.957 |
| `KAMMA-BIO-01` | [KammaBiosphere](models/KAMMA-BIO-01) | Reads a planet's transmission spectrum: dead world, life-like gases or traces of industry | Simulation only: 86 % correct in 7 classes at signal-to-noise 3 |
| `KAMMA-TEC-01` | [KammaDyson](models/KAMMA-TEC-01) | Looks for stars with an infrared excess like a partial Dyson sphere | Simulated shells covering 10 % or more: over 96 % found at 0.1 % false alarms |
| `KAMMA-JUP-01` | [KammaVortex](models/KAMMA-JUP-01) | Sorts JunoCam close-ups of Jupiter: vortex, turbulent, cloud bands, featureless | 87 % correct in 4 classes (colour and latitude alone: 76 %) |

### Stars, pulsars and explosions

| Credit ID | Name | What it does | Test result |
|---|---|---|---|
| `KAMMA-STA-01` | [KammaDwarf](models/KAMMA-STA-01) | Finds brown dwarfs and ultracool stars and estimates their spectral type | AUC 0.960. Spectral type within 1 subclass in half of the cases |
| `KAMMA-STA-02` | [KammaDisk](models/KAMMA-STA-02) | Finds young stars with a dust disc | 82 % found at 1 % false alarms (K - W3 colour alone: 3 %) |
| `KAMMA-PSR-01` | [KammaPulsar](models/KAMMA-PSR-01) | Sorts neutron stars by their clock: ordinary, binary, RRAT, magnetar, XDINS | Magnetars: 91 % found at 1 % false alarms. RRATs: weak |
| `KAMMA-XRY-01` | [KammaAccretor](models/KAMMA-XRY-01) | Tells what powers a hard X-ray source: black hole, neutron star, white dwarf or cluster | 73 % average over 8 classes (chance 12.5 %) |
| `KAMMA-GAM-01` | [KammaGamma](models/KAMMA-GAM-01) | Sorts Fermi gamma-ray sources: pulsar, blazar types and others | Pulsars: AUC 0.984. 84 % correct in 5 classes |
| `KAMMA-FRB-01` | [KammaBurst](models/KAMMA-FRB-01) | Finds single fast radio bursts that look like repeaters | AUC 0.915 per burst, about 0.84 per source |
| `KAMMA-TRA-01` | [KammaTransient](models/KAMMA-TRA-01) | Sorts bright flashes in the sky by their light curve: supernova types, nova, torn star | Torn stars: 65 to 70 % found at 1 % false alarms |
| `KAMMA-NEB-01` | [KammaBubble](models/KAMMA-NEB-01) | Finds infrared bubbles around hot stars in WISE images | 91 % correct, half bubbles and half comparison fields (without shape: 82 %) |

### Galaxies, black holes and the cosmic web

| Credit ID | Name | What it does | Test result |
|---|---|---|---|
| `KAMMA-GAL-01` | [KammaGalaxy](models/KAMMA-GAL-01) | Recognises the shape of a galaxy, including Einstein rings | 91 % correct in 4 real classes. Rings were tested in simulation only |
| `KAMMA-GAL-02` | [KammaTidal](models/KAMMA-GAL-02) | Finds disturbed and merging galaxies | Disturbed or not: AUC 0.89. 63 % correct in 4 classes (chance 25 %) |
| `KAMMA-GAL-03` | [KammaSubhalo](models/KAMMA-GAL-03) | Tells dwarf galaxies with dark matter from globular clusters | Borderline sizes: 95 % correct (size rule: 83 %) |
| `KAMMA-GAL-04` | [KammaDim](models/KAMMA-GAL-04) | Finds gas clouds that may be galaxies without visible stars | AUC 0.848, 48 % found at 5 % false alarms |
| `KAMMA-AGN-01` | [KammaNucleus](models/KAMMA-AGN-01) | Finds active black holes in galaxies from colours and shape | Broad-line: AUC 0.962. Hidden (Seyfert 2): AUC 0.917 |
| `KAMMA-QSO-01` | [KammaQuasar](models/KAMMA-QSO-01) | Separates quasars from stars and galaxies with Gaia and WISE data | 98.6 % of quasars found at 1 % false alarms, 86 % at 0.1 % |
| `KAMMA-QSO-02` | [KammaRedshift](models/KAMMA-QSO-02) | Estimates the redshift of a quasar without a spectrum from the ground | Typical error 0.022 in Δz/(1+z), 26 % off by more than 0.1 |
| `KAMMA-LSS-01` | [KammaCluster](models/KAMMA-LSS-01) | Finds galaxies that belong to a galaxy cluster | AUC 0.944. 50 of 141 X-ray clusters recovered |
| `KAMMA-LSS-02` | [KammaWeb](models/KAMMA-LSS-02) | Maps the cosmic web: superclusters, filaments and voids | Superclusters AUC 0.920, filaments 0.864, voids 0.795 |

### Particle physics

| Credit ID | Name | What it does | Test result |
|---|---|---|---|
| `KAMMA-JET-01` | [KammaJet](models/KAMMA-JET-01) | Tells whether a quark or a gluon started a particle jet | Simulation: AUC 0.902 (jet shape values: 0.876) |

Every model page lists the training data, the test, the comparison with a simpler method where one was made, and the limits.

> These models suggest candidates. A suggestion becomes a find only after independent checks. As of 1 January 2027, no meteorite has been recovered with them, and none of them has found a sign of life or technology. Where a model was tested in simulation only, its page says so.

## Naming a model in your credits

> Found with the help of KammaMover v1.0 (KAMMA-AST-01) by KammaKamma, https://github.com/KammaKamma/kamma-models

Name a model only if it took part in the search or the check, and say which part it had. An ID always stays with the same task. A better version keeps the ID and gets a new version number.

| Part | Meaning |
|---|---|
| `MET` | meteors and falls |
| `CRA` | craters |
| `AST` | asteroids, comets, trails |
| `MAT` | asteroid material |
| `ROT` | rotation |
| `FAM` | families |
| `PLA` | exoplanets |
| `BIO` | signs of life |
| `TEC` | signs of technology |
| `JUP` | Jupiter |
| `STA` | stars |
| `PSR` | pulsars |
| `XRY` | X-ray sources |
| `GAM` | gamma-ray sources |
| `FRB` | fast radio bursts |
| `TRA` | transients |
| `NEB` | nebulae |
| `GAL` | galaxies |
| `AGN` | active galactic nuclei |
| `QSO` | quasars |
| `LSS` | large-scale structure |
| `JET` | particle jets |

## Quick start

```bash
git clone https://github.com/KammaKamma/kamma-models
cd kamma-models
pip install -r requirements.txt
python tests/test_models.py
```

```python
from kamma_models import load
m = load("KAMMA-MET-02")      # or load("KammaAblation")
```

Run this from the repository folder. No graphics card is needed. The weights are stored as `safetensors`, plain NumPy arrays and LightGBM text files, without pickle, so loading them runs no foreign code. Checksums are in [`models.json`](models.json). Some internal feature names are German, each model page explains the inputs. The models are also on [Hugging Face](https://huggingface.co/kammakamma), one page per model.

## What was left out

Only the best version for each task is published.

| Left out | Reason |
|---|---|
| Fireball forecast from the entry direction and time | no better than a logistic regression trained on the same region |
| Asteroid material from SDSS colours alone | 46 % correct in an independent test |
| Infrared albedo model | larger error (32 %), same question as KammaAlbedo |
| Novelty search in ZTF images | barely better than chance |
| Gravitational microlensing, masers, optical nebula images | the data providers' terms do not clearly allow sharing |
| Odd X-ray flashes, unusual building shapes in transits, cosmic strings, red excess, white dwarfs | no better than a simple rule, or too few real examples |
| Exotic hadron masses | too few measured particles for a fair test |
| Artefact filter for Roman images | tested only on artificial errors |
| Comet and near-Earth classifiers from volunteer labels | fewer correct answers than always choosing the most common one |
| Stamp filter for the image-stacking search | has to be retrained for every night |
| Older versions, copies in other frameworks and self-modified variants | weaker than, or no better than, the version published here |

## Licence

Code: [MIT](LICENSE). Model weights and texts: [CC BY 4.0](LICENSE-WEIGHTS.md), which means free use with credit. The training data belong to their providers, named on each model page, and are not included.

Models, code and texts were made with the help of AI (Claude).
