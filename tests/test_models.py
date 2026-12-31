"""Loads every model, checks the file checksums and compares outputs with stored reference values.
Run: python tests/test_models.py        (--write stores new reference values)"""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from kamma_models import load  # noqa: E402


def outputs():
    r = np.random.default_rng(0)
    yield "KAMMA-MET-01", load("KAMMA-MET-01").predict([{"utc": "2026-10-21T01:12:00", "shower": "ORI", "vinit": 66.1, "vavg": 65.0, "h_beg": 112.0, "h_end": 92.0,
          "peak_h": 97.0, "duration": 0.6, "mass_kg": 5e-5, "elev": 48.0, "azim": 120.0, "lat_beg": 48.9, "lon_beg": 11.4}])
    yield "KAMMA-MET-02", load("KAMMA-MET-02").predict([{"v_init_kms": 18, "neigung_grad": 45, "ln_m0": math.log(0.01), "h_anf_km": 88, "peak_mag": -3, "sporadisch": 1}])
    m = load("KAMMA-MET-03")
    yield m.dir.name, m.predict(np.array(m.cfg["mean"]) + r.normal(size=(4, 19)) * m.cfg["std"], r.integers(0, 255, (4, 3, 7, 11), dtype=np.uint8))
    y, x = np.mgrid[0:64, 0:64] - 31.5
    q = np.hypot(x, y) / 16
    bowl = np.where(q < 1, -150 * (1 - q ** 2) + 40, 40 * q.clip(1) ** -3)
    hills = 60 * np.sin(x / 9) + 40 * np.cos(y / 7)
    p = load("KAMMA-CRA-01").predict(np.stack([hills, hills + bowl]), [1500, 1500])
    assert p[1] > p[0], "crater should score higher than plain hills"
    yield "KAMMA-CRA-01", p
    m = load("KAMMA-AST-01")
    alert = dict(magpsf=19.1, sigmapsf=0.12, fwhm=2.4, elong=1.1, sharpnr=0.02, chinr=0.6, scorr=9.5, classtar=0.98, distpsnr1=14.0, sgscore1=0.9,
                 nbad=0, diffmaglim=20.4, distnr=12.0, magnr=21.0, fid=2)
    yy, xx = np.mgrid[0:63, 0:63] - 31
    star = 300 * np.exp(-(xx ** 2 + yy ** 2) / 4)
    yield m.dir.name, m.predict([np.stack([star, 0 * star, star]) + r.normal(0, 5, (3, 63, 63))], [alert])
    yield "KAMMA-AST-02", load("KAMMA-AST-02").predict([{"score": 7.2, "n_bilder": 4, "snr_med": 6.1}])
    yield "KAMMA-MAT-01", load("KAMMA-MAT-01").predict([{"g-r": 0.6, "i-z": -0.3, "log_pV": -0.42, "a": 2.36, "e": 0.09, "i": 6.5, "H": 12, "ist_neo_f": 0}])
    yield "KAMMA-MAT-02", load("KAMMA-MAT-02").predict([np.linspace(0.8, 1.2, 16)], [np.full(16, 0.02)], [np.zeros(16)])
    yield "KAMMA-MAT-03", load("KAMMA-MAT-03").predict([{"r374": 0.86, "r418": 0.90, "r462": 0.95, "r506": 0.98, "r550": 1.0, "a": 2.7, "e": 0.1, "i": 5, "H": 13}])
    yield "KAMMA-ROT-01", list(load("KAMMA-ROT-01").predict([8.1, 16.2, 4.1], [9.0, 4.0, 3.0], 0.5, np.sin(np.arange(60)) * 0.2, 900))
    m = load("KAMMA-FAM-01")
    p = m.predict([{"a": 2.3615, "e": 0.0988, "sinI": 0.1113, "H": 15.5, "n": 99.19, "g": 36.87, "s": -39.6, "lLCE": 0.2}])
    assert m.cfg["classes"][p[0].argmax()] == "fam_4", "Vesta family expected"
    yield m.dir.name, p


def flat(o):
    return [float(v) for k in sorted(o) for v in np.ravel(o[k])] if isinstance(o, dict) else [float(v) for v in np.ravel(o)]


def test_models():
    for e in json.loads((HERE.parent / "models.json").read_text(encoding="utf-8"))["models"]:
        for f, h in e["sha256"].items():
            assert hashlib.sha256((HERE.parent / "models" / e["id"] / f).read_bytes()).hexdigest() == h, f"checksum {e['id']}/{f}"
    ref = json.loads((HERE / "reference.json").read_text())
    for i, o in outputs():
        assert np.allclose(flat(o), ref[i], rtol=2e-3, atol=2e-4), f"{i}: {flat(o)[:5]} != {ref[i][:5]}"
        print("ok", i)


if __name__ == "__main__":
    if "--write" in sys.argv:
        (HERE / "reference.json").write_text(json.dumps({i: flat(o) for i, o in outputs()}, indent=1))
    test_models()
