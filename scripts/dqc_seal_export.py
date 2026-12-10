"""Export Periastron Seal orbits (and absolute body positions for the box view) (6 sealed runs) for the /dqc animation.
Usage: python scripts/dqc_seal_export.py <dqc-finale>/04_results/v5/pecat src/dqc/observations.json
Relative position C - A in the xy plane, sampled every 25 time units, plus periastron
times and the official per-interval advances (precesia_intervaly) from the sealed JSONs."""
import json, os, sys
import numpy as np
src, dst = sys.argv[1], sys.argv[2]
runs = {}
for s in range(6):
    v = json.load(open(os.path.join(src, "semeno_%d.json" % s)))["vysledok"]; c = v["c"]
    r = (np.array(v["C_t"]) - np.array(v["A_t"]))[:, :2]; t = np.array(v["t"])
    ang = []
    for tp in v["t_peri"]:
        x = np.interp(tp, t, r[:, 0]); y = np.interp(tp, t, r[:, 1]); ang.append(np.arctan2(y, x))
    da = np.angle(np.exp(1j * np.diff(ang)))  # check only
    print(s, c["g"], c["rez"], "angle-from-positions", np.round(da, 4), "official", np.round(v["precesia_intervaly"], 4))
    runs.setdefault(str(c["g"]), {})[c["rez"]] = dict(
        t0=round(float(t[0]), 3), dt=round(float(t[1] - t[0]), 3),
        xy=[[round(float(a), 3), round(float(b), 3)] for a, b in r],
        peri=[round(float(x), 2) for x in v["t_peri"]],
        prec=[round(float(x), 5) for x in v["precesia_intervaly"]],
        Pr=round(float(v["P_r"]), 1))
seal = dict(runs=runs, D1=0.1142, D1err=0.0065, D2=-0.0067, ref=0.111, band=0.15,
            Dmid={"0.5": 0.05384, "1.0": 0.10907, "1.5": 0.15564}, sigmaMid=0.00287)
# absolute positions of both bodies in the box (g = 1, V5, seed 0) for the 3D box view
v0 = json.load(open(os.path.join(src, "semeno_0.json")))["vysledok"]
seal["box"] = dict(L=80, N=64, cav=39, dt=25.0,
                   A=[[round(float(x), 2) for x in p[:3]] for p in v0["A_t"]],
                   C=[[round(float(x), 2) for x in p[:3]] for p in v0["C_t"]])
o = json.load(open(dst, encoding="utf-8")); o.pop("paths", None); o["seal"] = seal
json.dump(o, open(dst, "w", encoding="utf-8", newline="\n"), separators=(",", ":"))
for g, d in runs.items():
    print(g, "D per interval", [round(a - b, 5) for a, b in zip(d["V5"]["prec"], d["V4e"]["prec"])])
