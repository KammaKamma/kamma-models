# KAMMA models

**English** · [Deutsch](README.de.md)

Eleven locally trained machine-learning models for meteors, meteorite falls, craters and asteroids. Each has a fixed name and a Credit ID, so a find can say exactly which model helped.

| Credit ID | Name | What it does | Test result |
|---|---|---|---|
| `KAMMA-MET-01` | [KammaBolide](models/KAMMA-MET-01) | Reads a finished meteor trajectory and rates brightness, fireball yes/no and type | Fireballs: AUC 0.995, average precision 0.89. Peak brightness within 0.19 mag on average |
| `KAMMA-MET-02` | [KammaAblation](models/KAMMA-MET-02) | Predicts at what height a meteor burns out, from its entry values | End height within 1.6 km on average (physics alone: 3.0 km) |
| `KAMMA-MET-03` | [KammaRadarfall](models/KAMMA-MET-03) | Searches weather radar for echoes of falling stones | Finds 30 % of simulated falls at 4.4 % false alarms (old rule: 15 % at 5.5 %) |
| `KAMMA-CRA-01` | [KammaCrater](models/KAMMA-CRA-01) | Looks for impact structures in elevation data (experimental) | 15 of 41 real craters found at 1 % false alarms (simple ring rule: 14) |
| `KAMMA-AST-01` | [KammaMover](models/KAMMA-AST-01) | Recognises moving small bodies in ZTF alerts | 93 % of known asteroids recognised at 0.1 % false alarms |
| `KAMMA-AST-02` | [KammaTrack](models/KAMMA-AST-02) | Separates real faint asteroids from chance hits in a multi-image search | Keeps 94 % of real asteroids at 5 false alarms per 100 fields (rule: 52 %) |
| `KAMMA-MAT-01` | [KammaMaterial](models/KAMMA-MAT-01) | Estimates an asteroid's material from colours, albedo and orbit | 73 % correct in 8 classes (always the most common class: 43 %). Near-Earth: hardly any gain |
| `KAMMA-MAT-02` | [KammaSpectra](models/KAMMA-MAT-02) | Reads an asteroid's class from its Gaia spectrum | 72 % correct in 9 classes (always the most common class: 42 %) |
| `KAMMA-MAT-03` | [KammaAlbedo](models/KAMMA-MAT-03) | Estimates how dark or bright an asteroid's surface is | Typical error 19 % |
| `KAMMA-ROT-01` | [KammaSpin](models/KAMMA-ROT-01) | Picks the right rotation period from a Gaia light curve | 56 % correct periods (strongest peak: 49 %), 87 % when it is confident |
| `KAMMA-FAM-01` | [KammaFamily](models/KAMMA-FAM-01) | Assigns an asteroid to a collisional family or the background | 85 % agreement with the AstDyS family list |

Every model page lists the training data, the test, the comparison with a simpler method where one was made, and the limits.

> These models suggest candidates. A suggestion becomes a find only after independent checks. As of 31 December 2026, no meteorite has been recovered with them.

## Naming a model in your credits

> Found with the help of KammaMover v1.0 (KAMMA-AST-01) by KammaKamma, https://github.com/KammaKamma/kamma-models

Name a model only if it took part in the search or the check, and say which part it had. An ID always stays with the same task. A better version keeps the ID and gets a new version number.

| Part | Meaning |
|---|---|
| `MET` | meteors and falls |
| `CRA` | craters |
| `AST` | asteroid detection |
| `MAT` | asteroid material |
| `ROT` | rotation |
| `FAM` | families |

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

Run this from the repository folder. No graphics card is needed. The weights are stored as `safetensors`, plain NumPy arrays and LightGBM text files, without pickle, so loading them runs no foreign code. Checksums are in [`models.json`](models.json). Some input and output names are German, each model page explains the inputs.

## What was left out

Only the best version for each task is published.

| Left out | Reason |
|---|---|
| Fireball forecast from the entry direction and time | no better than a logistic regression trained on the same region |
| Asteroid material from SDSS colours alone | 46 % correct in an independent test |
| Infrared albedo model | larger error (32 %), same question as KammaAlbedo |
| Novelty search in ZTF images | barely better than chance |
| Gamma-ray source classes | no trained model file was saved |
| Artefact filter for Roman images | tested only on artificial errors |
| Comet and near-Earth classifiers from volunteer labels | fewer correct answers than always choosing the most common one |
| Stamp filter for the image-stacking search | has to be retrained for every night |
| Older versions, copies in other frameworks and self-modified variants | weaker than, or no better than, the version published here |

## Licence

Code: [MIT](LICENSE). Model weights and texts: [CC BY 4.0](LICENSE-WEIGHTS.md), which means free use with credit. The training data belong to their providers, named on each model page, and are not included.

Models, code and texts were made with the help of AI (Claude).
