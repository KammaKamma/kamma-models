"""Models that read catalogue values (new in 1.1.0)."""
import numpy as np

from .base import Catalogue, N
from .trees import Ensemble

log = np.log10


def _clip(x, lo=None, hi=None):
    """np.clip that keeps NaN."""
    return np.clip(x, lo, hi)


class _One(Catalogue):
    """One tree file, one answer: the probability of cfg["classes"][1], or all class probabilities if there are more than two."""
    def setup(self):
        self.t = Ensemble(self.dir / "trees.npz")

    def predict(self, data):
        p = self.t.proba(self.matrix(data))
        return p[:, 1] if p.shape[1] == 2 else p


class Transit(Catalogue):
    """KAMMA-PLA-01"""
    def setup(self):
        self.t = {k: Ensemble(self.dir / f"{k}.npz") for k in ("kepler", "tess")}

    def derive(self, c):
        rs = c["radius_sun"]
        d = {"dauer_h": c["duration_h"], "tiefe_ppm": c["depth_ppm"], "teq": c["teq_k"], "teff": c["teff_k"], "logg": c["logg"], "srad": rs}
        d["dauer_form"] = c["duration_h"] / (13.0 * (c["period_d"] / 365.25) ** (1 / 3) * _clip(rs, .1, 50))
        expected = (c["radius_earth"] / (109.2 * _clip(rs, .05, 100))) ** 2 * 1e6
        d["tiefe_stimmig"] = log(_clip(c["depth_ppm"] / expected, 1e-3, 1e3))
        d["log_tiefe"] = log(_clip(c["depth_ppm"], 1, 1e6))
        for a, b in (("periode", "period_d"), ("insol", "insolation"), ("prad", "radius_earth")):
            d[a] = log(_clip(c[b], 1e-3, 1e7))
        return d

    def predict(self, data, mission="kepler"):
        """Probability that the transit signal is a real planet. mission: "kepler" or "tess"."""
        return self.t[mission].proba(self.matrix(data))[:, 1]


class Dyson(_One):
    """KAMMA-TEC-01"""
    def derive(self, c):
        m = c
        return {"M_G": m["g"] - (5 * log(1000.0 / m["parallax_mas"]) - 5), "bp_rp": m["bp"] - m["rp"], "g_rp": m["g"] - m["rp"], "g_j": m["g"] - m["j"],
                "j_h": m["j"] - m["h"], "h_ks": m["h"] - m["ks"], "ks_w1": m["ks"] - m["w1"], "w1_w2": m["w1"] - m["w2"],
                "w2_w3": m["w2"] - m["w3"], "w3_w4": m["w3"] - m["w4"]}


def _gaia_wise(c):
    """Colours and quality measures from Gaia DR3, CatWISE2020 (cw1, cw2) and AllWISE (w1mpro ...)."""
    d = dict(c)
    d["G"], d["BP"], d["RP"] = c["phot_g_mean_mag"], c["phot_bp_mean_mag"], c["phot_rp_mean_mag"]
    G, BP, RP = d["G"], d["BP"], d["RP"]
    W1 = d["W1"] = np.where(np.isfinite(c["cw1"]), c["cw1"], c["w1mpro"])
    W2 = d["W2"] = np.where(np.isfinite(c["cw2"]), c["cw2"], c["w2mpro"])
    W3 = c["w3mpro"]
    d["bp_rp"], d["bp_g"], d["g_rp"] = BP - RP, BP - G, G - RP
    d["g_w1"], d["w1_w2"], d["w2_w3"] = G - W1, W1 - W2, np.where(np.isfinite(c["w3sigmpro"]), W2 - W3, N)   # upper limits in W3 give no colour
    r0 = c["pmra_pmdec_corr"]
    a, b = c["pmra"] / c["pmra_error"], c["pmdec"] / c["pmdec_error"]
    d["pm_sig"] = np.sqrt((a * a + b * b - 2 * r0 * a * b) / (1 - r0 * r0))
    r = _clip(np.where(np.isfinite(r0), r0, 0), -.99, .99)
    d["pm_chi2"] = (a * a + b * b - 2 * r * a * b) / (1 - r * r)
    d["plx_sig"] = (c["parallax"] + .021) / c["parallax_error"]
    d["g_w2"], d["bp_w1"], d["rp_w1"], d["rp_w2"], d["w1_w3"] = G - W2, BP - W1, RP - W1, RP - W2, W1 - W3
    d["kruemmung"] = d["bp_g"] - d["g_rp"]
    d["kruemmung_ir"] = d["g_rp"] - (RP - W1) / 3
    d["exz_korr"] = c["phot_bp_rp_excess_factor"] - (1.16 + .04 * d["bp_rp"] ** 2)
    d["hat_wise"], d["hat_w3"], d["hat_farbe"] = (np.isfinite(x).astype(float) for x in (W1, W3, d["bp_rp"]))
    d["plx_pm"] = np.abs(d["plx_sig"]) + np.sqrt(_clip(d["pm_chi2"], 0))
    d["aen_rel"] = c["astrometric_excess_noise"] / (c["parallax_error"] + 1e-3)
    d["w1_sn"] = 1 / (c["cw1e"] + 1e-3)
    d["n_obs"] = c["phot_g_n_obs"]
    d["g_rauschen"] = log(_clip(c["phot_g_mean_flux_over_error"], 1)) + .4 * (G - 19) / 2
    return d


class Quasar(Catalogue):
    """KAMMA-QSO-01"""
    def setup(self):
        self.t = {k: Ensemble(self.dir / f"{k}.npz") for k in ("gaia_wise", "gaia_only")}

    def derive(self, c):
        return _gaia_wise(c)

    def predict(self, data):
        """Probability of a quasar. Sources without a WISE W1 value are judged by the Gaia-only version."""
        X = self.matrix(data)
        p = self.t["gaia_wise"].proba(X)[:, 1]
        k = np.isnan(X[:, self.cfg["features"].index("W1")])
        if k.any():
            p[k] = self.t["gaia_only"].proba(X[k][:, [self.cfg["features"].index(f) for f in self.cfg["features_gaia_only"]]])[:, 1]
        return p


class Redshift(_One):
    """KAMMA-QSO-02"""
    def derive(self, c):
        d = _gaia_wise(c)
        z = d["redshift_qsoc"] = np.where(c["redshift_qsoc"] < 0, N, c["redshift_qsoc"])
        d["breite_qsoc"] = c["redshift_qsoc_upper"] - c["redshift_qsoc_lower"]
        d["hat_gaia_z"] = np.isfinite(z).astype(float)
        line = self.cfg["lines_angstrom"]
        for f in self.cfg["features"]:
            if f.startswith("alt_"):
                _, a, b = f.split("_")
                d[f] = (1 + z) * line[a] / line[b] - 1
        return d

    def predict(self, data):
        """Returns (redshift, confidence). The confidence is the share of probability in the chosen redshift range."""
        p = self.t.proba(self.matrix(data))
        e = np.array(self.cfg["log1p_z_edges"])
        centre = ((e[:-1] + e[1:]) / 2)[self.cfg["bins"]]
        b, k = p.argmax(1), np.arange(len(p))
        w = np.zeros_like(p)
        for o in (-1, 0, 1):
            j = np.clip(b + o, 0, p.shape[1] - 1)
            w[k, j] = p[k, j]
        return np.expm1((w * centre).sum(1) / w.sum(1)), w.sum(1)


class Nucleus(Catalogue):
    """KAMMA-AGN-01"""
    text = ("morphtype",)

    def setup(self):
        self.t = {k: Ensemble(self.dir / f"{k}.npz") for k in ("seyfert2", "broad")}

    def derive(self, c):
        d, f = dict(c), lambda b, k: c["flux_" + b]
        zero = {"g": (0, 3.214), "r": (0, 2.165), "z": (0, 1.211), "w1": (2.699, 0), "w2": (3.339, 0), "w3": (5.174, 0)}
        for b, (vega, ext) in zero.items():
            sn = d["sn_" + b] = c["flux_" + b] * np.sqrt(_clip(c["flux_ivar_" + b], 0))
            x = c["flux_" + b]
            x = np.where(x > 0, x, N)
            if b.startswith("w"):
                x = np.where(sn > self.cfg["min_snr_wise"], x, N)
            d["m" + b] = 22.5 - 2.5 * log(x) - vega - ext * c["ebv"]
        m = {b: d["m" + b] for b in zero}
        d["gr"], d["rz"], d["zw1"], d["w12"], d["w23"] = m["g"] - m["r"], m["r"] - m["z"], m["z"] - m["w1"], m["w1"] - m["w2"], m["w2"] - m["w3"]
        d["gz"], d["rw1"], d["w13"], d["rw2"], d["zw2"] = m["g"] - m["z"], m["r"] - m["w1"], m["w1"] - m["w3"], m["r"] - m["w2"], m["z"] - m["w2"]
        d["ser"] = c["sersic"]
        for k, v in (("psf", "PSF"), ("m_DEV", "DEV"), ("m_EXP", "EXP"), ("m_SER", "SER"), ("m_REX", "REX")):
            d[k] = (c["morphtype"] == v).astype(float)
        d["flaechenhell"] = m["r"] + 2.5 * log(2 * np.pi * _clip(c["shape_r"], .05) ** 2)
        d["kruemm"], d["ir_kruemm"] = d["gr"] - d["rz"], d["w12"] - d["zw1"] / 3
        return d

    def predict(self, data):
        """Probabilities {"seyfert2": hidden nucleus with narrow lines, "broad": nucleus with broad lines}."""
        X = self.matrix(data)
        return {k: t.proba(X)[:, 1] for k, t in self.t.items()}


class Accretor(_One):
    """KAMMA-XRY-01"""
    def derive(self, c):
        d = {k: c[k] for k in ("spectral_index", "chi_squared", "w1mpro", "ext_flg")}
        f = d["lflux"] = log(c["flux"])
        d["idx_breite"] = c["spectral_index_upper"] - c["spectral_index_lower"]
        d["lsnr"] = log(c["snr"])
        l, b = np.radians(c["l_deg"]), c["b_deg"]
        d["absb"], d["zur_mitte"], d["sinb"] = np.abs(b), np.cos(l), np.sin(np.radians(b))
        d["w12"], d["w23"], d["w34"] = c["w1mpro"] - c["w2mpro"], c["w2mpro"] - c["w3mpro"], c["w3mpro"] - c["w4mpro"]
        d["x_zu_ir"] = f + .4 * c["w3mpro"]
        for k, v in (("wise_da", "w1mpro"), ("radio_da", "radio_mjy"), ("weich_da", "rosat_likelihood"), ("gamma_da", "gamma_energy_flux")):
            d[k] = np.isfinite(c[v]).astype(float)
        d["l_radio"] = np.where(d["radio_da"] == 1, log(c["radio_mjy"]), .9)
        d["radio_zu_x"] = d["l_radio"] - f
        d["l_weich"] = np.where(d["weich_da"] == 1, log(_clip(c["rosat_likelihood"], 1)), 0.)
        d["weich_zu_hart"] = d["l_weich"] - f
        d["l_gamma_zu_x"] = np.where(d["gamma_da"] == 1, log(_clip(c["gamma_energy_flux"], 1e-14)) - f, -4)
        return d


class Gamma(Catalogue):
    """KAMMA-GAM-01"""
    def setup(self):
        self.t = Ensemble(self.dir / "trees.npz")
        self.w = np.load(self.dir / "net.npz", allow_pickle=False)

    def matrix(self, data, features=None):
        c = self.columns(data)   # infinite values stay as they are, as in training
        return np.stack([c[k] for k in features or self.cfg["features"]], 1)

    def predict(self, data):
        """Probabilities of the five classes in cfg["classes"]: boosted trees (weight 0.8) and a small network (0.2)."""
        from .trees import softmax
        X, w = self.matrix(data), self.w
        a = np.clip(X, -1e6, 1e6)
        a = (np.where(np.isnan(a), w["median"], a) - w["centre"]) / w["scale"]
        a = np.maximum(a @ w["W0"] + w["b0"], 0)
        a = np.maximum(a @ w["W1"] + w["b1"], 0)
        return .8 * self.t.proba(X) + .2 * softmax(a @ w["W2"] + w["b2"])


class Pulsar(_One):
    """KAMMA-PSR-01"""
    def derive(self, c):
        P, D = c["period_s"], np.where(c["period_derivative"] > 0, c["period_derivative"], N)
        return {"lP": log(P), "lPdot": log(D), "lB": log(3.2e19 * np.sqrt(P * D)), "lAlter": log(P / (2 * D) / 3.156e7), "lEdot": log(3.95e46 * D / P ** 3)}


class Burst(_One):
    """KAMMA-FRB-01"""
    def derive(self, c):
        g = lambda k, lo: log(_clip(c[k], lo))
        return {"l_breite": g("width_fitb", 1e-5), "l_kasten": g("bc_width", 1e-4), "l_streu": g("scat_time", 1e-5), "streu_null": (c["scat_time"] <= 0).astype(float),
                "band": (c["high_freq"] - c["low_freq"]) / 400., "peak_freq": c["peak_freq"], "sp_idx": c["sp_idx"], "sp_run": c["sp_run"],
                "n_teilblitze": c["n_sub_bursts"], "l_snr": g("bonsai_snr", 1), "l_fluenz": g("fluence", 1e-2), "l_fluss": g("flux", 1e-2),
                "l_dmexc": g("dm_exc_ne2001", 5), "absb": np.abs(c["gb"])}


def _light_curve(det):
    """Measures of one ZTF light curve. det: rows (time in days, band 1 = g or 2 = r, magnitude)."""
    a = np.array([[float(x[0]), float(x[1]), float(x[2])] for x in det if x[2] is not None and x[1] in (1, 2)], float).reshape(-1, 3)
    r = {"n_det": len(a)}
    if len(a) < 4:
        return r

    def at(t, m, x):
        return np.interp(x, t, m) if len(t) >= 2 and t.min() <= x <= t.max() else N
    tp = a[a[:, 2].argmin(), 0]
    a = a[(a[:, 0] > tp - 120) & (a[:, 0] < tp + 250)]
    r["spanne"] = np.ptp(a[:, 0])
    B = {}
    for fid, nm in ((1, "g"), (2, "r")):
        b = a[a[:, 1] == fid]
        b = b[np.argsort(b[:, 0])]
        r["n_" + nm] = len(b)
        if len(b) < 3:
            continue
        i = b[:, 2].argmin()
        t0, m0 = b[i, 0], b[i, 2]
        B[nm] = (b[:, 0], b[:, 2], t0)
        r["max_" + nm] = m0
        for dt in (15, 30, 60):
            r[f"ab{dt}_{nm}"] = at(b[:, 0], b[:, 2], t0 + dt) - m0
        for dt in (7, 15):
            r[f"an{dt}_{nm}"] = at(b[:, 0], b[:, 2], t0 - dt) - m0
        r["anstieg_tage_" + nm] = t0 - b[0, 0]
        before, after = b[b[:, 0] <= t0], b[b[:, 0] >= t0]
        if len(before) >= 3:
            r["anstieg_rate_" + nm] = np.polyfit(before[:, 0], before[:, 2], 1)[0]
        if len(after) >= 3:
            r["abfall_rate_" + nm] = np.polyfit(after[:, 0], after[:, 2], 1)[0]
            r["abfall_kruemmung_" + nm] = np.polyfit(after[:, 0] - t0, after[:, 2], 2)[0] if len(after) >= 4 else N
        r["dauer_1mag_" + nm] = np.ptp(b[b[:, 2] < m0 + 1.0][:, 0])
        r["streu_" + nm] = np.std(np.diff(b[:, 2])) if len(b) > 3 else N
    if len(B) == 2:
        (tg, mg, g0), (tr, mr, r0) = B["g"], B["r"]
        r["versatz_max"] = r0 - g0
        t0 = min(g0, r0)
        for dt in (-7, 0, 10, 20, 40, 70):
            r[f"farbe_{dt}".replace("-", "m")] = at(tg, mg, t0 + dt) - at(tr, mr, t0 + dt)
        r["farbe_aenderung_20"] = r["farbe_20"] - r["farbe_0"]
        r["farbe_aenderung_40"] = r["farbe_40"] - r["farbe_0"]
    return r


class Transient(Catalogue):
    """KAMMA-TRA-01"""
    text = ("peak_band",)

    def setup(self):
        self.t = {k: Ensemble(self.dir / f"{k}.npz") for k in ("with_z", "without_z")}

    def derive(self, c):
        d = {"ldauer": log(_clip(c["duration_d"], .5)), "lrise": log(_clip(c["rise_d"], .2)), "lfade": log(_clip(c["fade_d"], .2)), "peakmag": c["peak_mag"],
             "filt_r": (c["peak_band"] == "r").astype(float), "absb": np.abs(c["b_deg"]), "A_V": c["a_v"], "lz": log(_clip(c["redshift"], 1e-4)), "peakabs": c["peak_abs_mag"]}
        d["asym"] = d["lfade"] - d["lrise"]
        for k in ("duration", "rise", "fade"):
            d[k + "_grenze"] = np.where(np.isfinite(c[k + "_is_limit"]), c[k + "_is_limit"], 0)
        return d

    def matrix(self, light_curves, data, features=None):
        with np.errstate(all="ignore"):
            d = self.derive(self.columns(data))
            L = [_light_curve(x) for x in light_curves]
            for k in self.cfg["features"]:
                if k not in d and not k.startswith("abs_"):
                    d[k] = np.array([r.get(k, N) for r in L], float)
            for b in "gr":
                d["abs_" + b] = d["max_" + b] - (d["peakmag"] - d["peakabs"])
            X = np.stack([np.asarray(d[k], float) for k in features or self.cfg["features"]], 1)
        X[~np.isfinite(X)] = np.nan
        return X

    def predict(self, light_curves, data):
        """light_curves: one list of (time in days, band, magnitude) per object, band 1 = g, 2 = r. data: the values named in
        config.json. Objects without a redshift are judged by the version that needs none."""
        X = self.matrix(light_curves, data)
        f = self.cfg["features"]
        p = self.t["with_z"].proba(X)
        k = np.isnan(X[:, f.index("lz")])
        if k.any():
            p[k] = self.t["without_z"].proba(X[k][:, [f.index(x) for x in self.cfg["features_without_z"]]])
        return p


class Dwarf(Catalogue):
    """KAMMA-STA-01"""
    def setup(self):
        self.f, self.r = Ensemble(self.dir / "find.npz"), Ensemble(self.dir / "type.npz")

    def derive(self, c):
        J, H, K, W1, W2 = (c[k] for k in ("j", "h", "k", "w1", "w2"))
        return {"J_H": J - H, "H_K": H - K, "K_W1": K - W1, "W1_W2": W1 - W2, "J_W2": J - W2, "J_K": J - K, "hat_J": np.isfinite(J).astype(float)}

    def predict(self, data):
        """Returns (probability of an ultracool dwarf, spectral type as a number: 0 = M0, 10 = L0, 20 = T0, 30 = Y0).
        The type only means something for sources that are ultracool dwarfs."""
        X = self.matrix(data)
        return self.f.proba(X)[:, 1], self.r.raw(X)


class Disk(_One):
    """KAMMA-STA-02"""
    def derive(self, c):
        J, H, K, a, b = (c[k] for k in ("j", "h", "k", "w1", "w2"))
        w3, w4 = np.where(c["w3_snr"] < 3, N, c["w3"]), np.where(c["w4_snr"] < 3, N, c["w4"])
        return {"J_H": J - H, "H_K": H - K, "K_w1": K - a, "w1_w2": a - b, "w2_w3": b - w3, "w3_w4": w3 - w4, "K_w3": K - w3, "K_w4": K - w4, "w1mpro": a}


class Subhalo(_One):
    """KAMMA-GAL-03"""
    def derive(self, c):
        return {"M_V": c["abs_mag_v"], "lr": log(_clip(c["half_light_radius_pc"], .1)), "ellipticity": c["ellipticity"], "sb": c["surface_brightness"]}


class Dim(_One):
    """KAMMA-GAL-04"""
    def derive(self, c):
        w = _clip(c["w50"], 5)
        d = {"lflux": log(_clip(c["hi_flux"], .01)), "lw": log(w), "form": c["w20"] / w, "lsnr": log(_clip(c["snr"], 1)), "wfehler": c["w50_error"] / w,
             "logMH": c["log_mhi"], "Dist": c["distance_mpc"], "Vhelio": c["v_helio"], "RMS": c["rms"]}
        d["nachbar1_mpc"], d["nachbar5_mpc"] = log(c["neighbour1_mpc"] + 1e-3), log(c["neighbour5_mpc"] + 1e-3)
        d["nachbar1_masse"], d["nachbar1_dv"] = c["neighbour1_log_mhi"], np.abs(c["neighbour1_dv"])
        d["masse_max_nachbarn"] = c["max_neighbour_log_mhi"] - c["log_mhi"]
        return d


class Comet(_One):
    """KAMMA-AST-04"""
    def derive(self, c):
        a, e, i = c["a_au"], c["e"], c["i_deg"]
        return {"a": a, "e": e, "i": i, "q": a * (1 - e), "Q": a * (1 + e), "inv_a": 1 / a,
                "TJ": 5.2044 / a + 2 * np.cos(np.radians(i)) * np.sqrt(a / 5.2044 * (1 - e ** 2))}


def _unit(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    return np.c_[np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)]


class Cluster(Catalogue):
    """KAMMA-LSS-01"""
    def setup(self):
        self.t = Ensemble(self.dir / "trees.npz")

    def survey(self, ra, dec, cz, k_mag, morph):
        """Environment measures for every galaxy of a redshift survey (needs scipy and the whole survey, not single galaxies)."""
        from scipy.spatial import cKDTree
        cz = np.asarray(cz, float)
        r, U, n = cz / 70.0, _unit(np.asarray(ra, float), np.asarray(dec, float)), len(cz)
        P = U * r[:, None]
        tree, sky = cKDTree(P), cKDTree(U)
        d, idx = tree.query(P, k=31)
        F = {f"ld{k}": log(k / (4 / 3 * np.pi * d[:, k] ** 3)) for k in (3, 10, 30)}
        F["n_5mpc"] = np.array([len(x) - 1 for x in tree.query_ball_point(P, 5.0)], float)
        Q = P[idx[:, :21]]
        Q = Q - Q.mean(1, keepdims=True)
        w, v = np.linalg.eigh(np.einsum("nki,nkj->nij", Q, Q) / 21)
        F["linear"], F["flach"], F["rund"] = (w[:, 2] - w[:, 1]) / w[:, 2], (w[:, 1] - w[:, 0]) / w[:, 2], w[:, 0] / w[:, 2]
        F["zur_sichtlinie"] = np.abs(np.einsum("ni,ni->n", v[:, :, 2], U))
        b = np.digitize(r, [0, 50, 80, 110, 140, 175, 220], right=True)
        F["rel10"] = F["ld10"] - np.array([np.median(F["ld10"][b == k]) if (b == k).any() else N for k in range(8)])[b]
        F["r"] = r
        MK = F["MK"] = np.asarray(k_mag, float) - 5 * log(np.maximum(r, 1)) - 25
        morph = F["morph"] = np.asarray(morph, float)
        nz, edges = np.histogram(cz, bins=np.arange(1500, 15001, 500))
        dens = (nz / 500.0 / (4 * np.pi * (1 - np.sin(np.radians(10)))))[np.clip(np.digitize(cz, edges) - 1, 0, len(nz) - 1)]
        for R, dv in ((.5, 800), (1., 1000), (2., 1500), (4., 1500)):
            num, sig, lum, early = np.zeros(n), np.full(n, N), np.zeros(n), np.full(n, N)
            for i, nb in enumerate(sky.query_ball_point(U, 2 * np.sin(np.minimum(R / r, 1.0) / 2))):
                nb = np.array(nb)
                nb = nb[np.abs(cz[nb] - cz[i]) < dv]
                num[i] = len(nb) - 1
                if len(nb) >= 4:
                    sig[i], early[i] = cz[nb].std(), np.mean(morph[nb] <= 0)
                lum[i] = (10 ** (-.4 * (MK[nb] + 24))).sum()
            t = str(R).replace(".", "_")
            F[f"zyl_n_{t}"], F[f"zyl_sig_{t}"], F[f"zyl_licht_{t}"], F[f"zyl_fruh_{t}"] = num, sig, log(lum + 1e-3), early
            F[f"zyl_ueber_{t}"] = log((num + .5) / (dens * 2 * dv * np.pi * (R / r) ** 2 + .5))
        return np.stack([F[k] for k in self.cfg["features"]], 1)

    def predict(self, ra, dec, cz, k_mag, morph):
        """Probability that each galaxy belongs to an X-ray cluster. Inputs: degrees, km/s (1500 to 15000), 2MASS K magnitude, morphological type."""
        return self.t.proba(self.survey(ra, dec, cz, k_mag, morph))[:, 1]


class Web(Catalogue):
    """KAMMA-LSS-02"""
    def setup(self):
        self.t = {k: Ensemble(self.dir / f"{k}.npz") for k in ("supercluster", "filament", "void")}

    def survey(self, xyz, weight):
        """Density on several scales and shape of the surroundings of every galaxy (needs scipy and the whole survey)."""
        from scipy.spatial import cKDTree
        xyz, weight = np.asarray(xyz), np.asarray(weight)
        tr = cKDTree(xyz)
        dd, ii = tr.query(xyz, k=65)
        dd, ii = dd[:, 1:], ii[:, 1:]
        F = [log(dd[:, k - 1] + .05) for k in (1, 4, 8, 16, 32, 64)] + [log((weight[ii] * (dd < r)).sum(1) + .5) for r in (2, 4, 8)]
        F += [log(tr.query_ball_point(xyz, r, return_length=True) * weight + 1.) for r in (16, 32)]
        for k in (16, 64):
            v = xyz[ii[:, :k]] - xyz[:, None, :]
            e = np.clip(np.linalg.eigvalsh(np.einsum("nki,nkj->nij", v, v) / k), 1e-6, None)
            F += [1 - e[:, 1] / e[:, 2], 1 - e[:, 0] / e[:, 1]]
        F += [np.linalg.norm((xyz[ii] - xyz[:, None, :]).mean(1), axis=1) / (dd[:, -1] + .05)]
        return np.stack(F, 1).astype(np.float32)

    def predict(self, xyz, weight):
        """xyz: galaxy positions in Mpc/h, weight: 1 / completeness at that distance. Returns three probabilities per galaxy."""
        X = self.survey(xyz, weight)
        return {k: t.proba(X)[:, 1] for k, t in self.t.items()}
