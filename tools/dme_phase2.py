"""Phase-2 bench (portal 23-30 Nov 2026): 11 sellers, long games (120/300 turns), 4 scenario families.

The portal's configs are private. We only know names, starting cash and turn counts, so each family is a random
generator: `default120`, `gauntlet` (420k), `portfolio` (40k, many goods), `seasonal` (1.8M, dear goods, deep seasons,
one bottleneck material). Tune on draws k < 100; keep k >= 100 as held-out.
Opponents are only our own frozen versions and tools/rivals.py.

  uv run python tools/dme_phase2.py v20=v20 new=ours:val_prop=1 --draws 0-5
"""
from __future__ import annotations

import argparse
import copy
import math
import os
import random
import statistics as st
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]

from dme_bench import make  # noqa: E402
from dme_simulator.agents.base import Decision  # noqa: E402
from dme_simulator.config import GoodsConfig, RecipeConfig, SegmentConfig, load_config  # noqa: E402
from dme_simulator.runner import _validate_decision  # noqa: E402
from dme_simulator.simulation import DMESimulator  # noqa: E402

WORKERS = int(os.environ.get("DME_WORKERS", (os.cpu_count() or 2) // 2))  # at most half the cores: two sessions share the machine
FAMILIES = {"default120": (12000.0, 120), "gauntlet": (420000.0, 300), "portfolio": (40000.0, 300),
            "seasonal": (1800000.0, 300)}


def lu(r, a, b):
    return math.exp(r.uniform(math.log(a), math.log(b)))


def wide(family: str, k: int):
    """Very wide random prior, for calibration on the portal numbers (tools/dme_calib.py picks the k that fit)."""
    d = load_config(ROOT / "config/default.yaml")
    cap, turns = FAMILIES[family]
    r = random.Random(f"wide-{family}-{k}")
    tmpl = list(d.suppliers.values())
    nraw = r.randint(3, 8)
    nfin = r.randint(8, 16) if family == "portfolio" else r.randint(3, 9)
    raws, fins = [f"RAW{i}" for i in range(nraw)], [f"FIN{i}" for i in range(nfin)]
    scale, cust = lu(r, 0.3, 30), round(lu(r, 25, 500))
    recipes = {"R_" + g: RecipeConfig(g, {m: r.choice([1, 1, 1, 2, 3]) for m in r.sample(raws, r.randint(1, min(5, nraw)))})
               for g in fins}
    bott = family == "seasonal" or r.random() < 0.3
    if bott:
        for g in fins:
            ins = recipes["R_" + g].inputs
            if r.random() < 0.8:
                recipes["R_" + g] = RecipeConfig(g, {**ins, raws[0]: ins.get(raws[0], 1)})
    use = {m: sum(rc.inputs.get(m, 0) for rc in recipes.values()) / nfin for m in raws}
    sup, lvl_t, adapt, sf = {}, lu(r, 0.25, 3), r.random() < 0.8, r.uniform(0.05, 0.4)
    for i, m in enumerate(raws):
        b = r.choice(tmpl)
        tight, price = lvl_t * lu(r, 0.6, 1.6), lu(r, 5, 30) * scale
        if bott and i == 0:
            tight, price = tight * r.uniform(0.15, 0.5), price * r.uniform(1, 5)
        hi = max(2, round(cust * max(0.2, use[m]) * tight))
        sup[m] = replace(b, production_min=max(1, round(hi * r.uniform(0.5, 0.9))), production_max=hi,
                         base_price=round(price, 3), stock_capacity=hi * r.randint(2, 10),
                         price_stock_factor=round(sf, 3), adaptation=replace(b.adaptation, enabled=adapt))
    cost = {g: sum(sup[m].base_price * q for m, q in recipes["R_" + g].inputs.items()) for g in fins}
    sh = [r.uniform(0.3, 0.5), r.uniform(0.25, 0.4)]
    sh.append(1 - sum(sh))
    segs, w0, spread = {}, lu(r, 0.5, 4), r.uniform(1.2, 2.5)
    for i, n in enumerate(["BUDGET", "MAINSTREAM", "PREMIUM"]):
        want = r.sample(fins, max(2, round(nfin * r.uniform(0.4, 0.9))))
        if i == 1:
            want = list(dict.fromkeys(want + [g for g in fins if g not in segs["BUDGET"].preferences]))
        wtp = {}
        for g in want:
            lo = cost[g] * w0 * spread ** i * lu(r, 0.6, 1.7)
            wtp[g] = (round(lo, 3), round(lo * r.uniform(1.3, 2.2), 3))
        segs[n] = SegmentConfig(sh[i], {g: float(r.randint(1, 4)) for g in want}, wtp)
    lo, hi = (0.6, 1.0) if family == "seasonal" else (0.0, 0.8)
    cm = replace(d.consumer_market, base_customers=cust, amplitude=int(cust * r.uniform(lo, hi)),
                 period_divisor=round(lu(r, 3, 30), 1),
                 price_sensitivity_beta=round(0.01 / scale * lu(r, 0.2, 5), 6), segments=segs)
    cfg = replace(d, turns=turns, goods=GoodsConfig(raws, fins, recipes), suppliers=sup, consumer_market=cm,
                  production=replace(d.production, capacity_per_turn=None if r.random() < 0.8 else r.randint(10, 80)),
                  initial_state=replace(d.initial_state, starting_capital=cap, initial_inventory={}))
    cfg.validate()
    return cfg, turns


def scenario(family: str, k: int):
    """Random market of one family; same (family, k) = same market."""
    if family == "gen":  # short markets (20-60 turns); the team tuned on gen0-29, use k >= 30
        from dme_scenarios import generate
        return generate(k)
    if family.startswith("wide_"):
        return wide(family[5:], k)
    d = load_config(ROOT / "config/default.yaml")
    cap, turns = FAMILIES[family]
    if family == "default120":
        return d, turns
    r = random.Random(f"{family}-{k}")
    tmpl = list(d.suppliers.values())
    nraw, nfin = {"gauntlet": (r.randint(4, 7), r.randint(5, 8)), "portfolio": (r.randint(6, 9), r.randint(9, 14)),
                  "seasonal": (r.randint(4, 6), r.randint(4, 7))}[family]
    raws = [f"RAW{i}" for i in range(nraw)]
    fins = [f"FIN{i}" for i in range(nfin)]
    scale = {"gauntlet": lu(r, 4, 10), "portfolio": lu(r, 2, 5), "seasonal": lu(r, 12, 30)}[family]  # money level
    cust = {"gauntlet": r.randint(80, 200), "portfolio": r.randint(60, 150), "seasonal": r.randint(60, 150)}[family]
    recipes = {}
    for g in fins:
        ins = {m: r.choice([1, 1, 1, 2, 3]) for m in r.sample(raws, r.randint(2, min(5, nraw)))}
        recipes["R_" + g] = RecipeConfig(g, ins)
    if family == "seasonal":  # the bottleneck enters most recipes
        for g in fins:
            if r.random() < 0.8:
                ins = recipes["R_" + g].inputs
                recipes["R_" + g] = RecipeConfig(g, {**ins, raws[0]: ins.get(raws[0], 1)})
    use = {m: sum(rc.inputs.get(m, 0) for rc in recipes.values()) / nfin for m in raws}
    sup = {}
    for i, m in enumerate(raws):
        b = r.choice(tmpl)
        tight = r.uniform(0.5, 1.6)
        price = lu(r, 4, 30) * scale
        if family == "seasonal" and i == 0:
            tight, price = r.uniform(0.2, 0.45), price * r.uniform(1.5, 5)
        hi = max(2, round(cust * max(0.2, use[m]) * tight))
        sup[m] = replace(b, production_min=max(1, round(hi * 0.6)), production_max=hi, base_price=round(price, 2),
                         stock_capacity=hi * r.randint(3, 8), price_stock_factor=round(r.uniform(0.1, 0.35), 3))
    cost = {g: sum(sup[m].base_price * q for m, q in recipes["R_" + g].inputs.items()) for g in fins}
    names = ["BUDGET", "MAINSTREAM", "PREMIUM"]
    shares = [r.uniform(0.3, 0.5), r.uniform(0.25, 0.4)]
    shares.append(1 - sum(shares))
    segs = {}
    for i, n in enumerate(names):
        want = r.sample(fins, max(2, round(nfin * r.uniform(0.4, 0.8))))
        if i == 1:
            want = list(dict.fromkeys(want + [g for g in fins if g not in segs["BUDGET"].preferences]))
        wtp = {}
        for g in want:  # portfolio: products differ a lot in margin (some barely viable)
            lvl = [2.0, 4.0, 8.0][i] * (lu(r, 0.4, 2.0) if family == "portfolio" else lu(r, 0.7, 1.4))
            lo = cost[g] * lvl * r.uniform(0.6, 1.0)
            wtp[g] = (round(lo, 1), round(lo * r.uniform(1.3, 2.0), 1))
        segs[n] = SegmentConfig(shares[i], {g: float(r.randint(1, 4)) for g in want}, wtp)
    amp = {"gauntlet": r.uniform(0.3, 0.6), "portfolio": r.uniform(0.1, 0.4), "seasonal": r.uniform(0.85, 1.0)}[family]
    cm = replace(d.consumer_market, base_customers=cust, amplitude=int(cust * amp),
                 period_divisor=round({"gauntlet": r.uniform(15, 25), "portfolio": r.uniform(5, 25),
                                       "seasonal": r.uniform(8, 20)}[family], 1),
                 price_sensitivity_beta=round(0.01 / scale * lu(r, 0.5, 2.0), 6), segments=segs)
    cfg = replace(d, turns=turns, goods=GoodsConfig(raws, fins, recipes), suppliers=sup, consumer_market=cm,
                  initial_state=replace(d.initial_state, starting_capital=cap, initial_inventory={}))
    cfg.validate()
    return cfg, turns


# 8 teams + 3 baselines, like the portal on 24 Nov (the candidate is the 11th).
BASE = ["dummy", "pricewar", "patient"]
FIELDS = {
    "A": BASE + ["v13", "v7", "explorer", "explorer:bid=1.2,up=0.12", "learner:init=6,bid=2", "hoarder:mult=3.5", "sniper"],
    "B": BASE + ["v12", "v4", "explorer:init=6,spread=0.2", "explorer:init=3,bid=1.0", "learner:init=4,bid=1.3",
                 "learner:up=0.2,buffer=6", "under:markup=3"],
}
# C = hard: several strong versions at once. A change must hold in A/B (varied) AND not collapse here.
FIELDS["C"] = BASE + ["v13", "v12", "v20", "v13:bid_init=3,crowd_bid_init=3,cover=3", "v13:rich_max=4,down=0.2",
                      "v12:init_mult=8,up=0.2", "explorer"]

# D = arms race: rivals that already hold deep stock (the winning change itself) and bid from low to high
FIELDS["D"] = BASE + ["v13:cover=4", "v13:cover=6", "v12:cover=4", "v13:cover=8,rich_max=4", "v20:cover=4", "v13",
                      "explorer"]

# R = mix used for the first calibration (rejected, see ai/ITERATIONS.md).
# U1/U2 are FROZEN since 24 Nov 21:50: do not edit. DECLARED: they are not clean "never used" rivals, 4 of their specs
# (the `cover` / `m0` values of fit, raider, kit) were strengthened in the same edit that strengthened R, after looking
# at games against them. Never tune on them from here on.
FIELDS["R"] = BASE + ["fit:cover=8,m0=1.5", "fit:cover=14,m0=2", "kit:cover=14", "raider:cover=12", "v13", "v12", "frugal"]
FIELDS["U1"] = BASE + ["fit:up=0.1,goal=0.5,cover=12", "frugal:spend=0.2,lad=0.1", "raider:mup=1.3,share=0.5,cover=9", "v5", "v9",
                       "kit:spend=0.4,m0=1.5", "rule"]
FIELDS["U2"] = BASE + ["kit:cover=18,share=0.45", "raider:mmax=15,init=5", "fit:lad=0.25,cover=10,m0=1.3", "v1", "v10", "maxbid",
                       "frugal:cover=8,m0=1.3"]

FIELDS["U33"] = BASE + ["patient"] + (FIELDS["U1"][3:] + FIELDS["U2"][3:]) * 2 + ["naive:markup=4", "learner:up=0.15,down=0.08"]
FIELDS["U5"] = ["dummy", "patient", "raider", "fit:cover=10", "v6"]

POOL = ["fit:cover=8,m0=1.5", "fit:cover=14,m0=2", "fit:cover=5,m0=1.1,mmax=30", "kit:cover=14", "kit:cover=8,m0=4,share=0.8",
        "raider:cover=12", "raider:cover=8,share=0.95,mmax=60", "raider:cover=6,m0=3", "frugal", "frugal:cover=14,spend=0.3",
        "v13", "v12", "v7", "v20:cover=6", "v20:cover=4", "v13:cover=6", "learner:init=6,bid=2", "explorer", "cand-aggressiva"]


def random_field(k):
    """7 random rivals for calibration draw k (rosters are unknown too, so they vary with the market)."""
    return BASE + random.Random(f"roster-{k}").sample(POOL, 7)


def play(job):
    spec, field, fam, k, seed = job
    cfg, turns = scenario(fam, k)
    roster = [spec] + (random_field(k) if field == "RR" else FIELDS[field])
    ids = [f"t{i}" for i in range(len(roster))]
    agents = {t: make(s) for t, s in zip(ids, roster)}
    sim = DMESimulator(ids, cfg, seed=seed)
    path = []
    slow, frozen, last = 0.0, 0, cfg.initial_state.starting_capital
    for _ in range(turns):
        dec = {}
        for t, a in agents.items():
            if sim.teams_state[t].bankrupt:
                continue
            obs = sim.get_team_state(t)
            gc = copy.deepcopy(cfg.goods)
            t0 = time.perf_counter()
            try:
                dec[t] = a.decide(state=obs, goods_config=gc)
                _validate_decision(dec[t], obs, gc)
            except Exception:  # noqa: BLE001
                if t == "t0":
                    raise
                dec[t] = Decision()
            if t == "t0":
                slow = max(slow, time.perf_counter() - t0)
        sim.run_turn(dec)
        c = sim.teams_state["t0"].capital
        frozen += abs(c - last) < 1e-9
        last = c
        path.append(c)
    cash = [-1e9 if sim.teams_state[t].bankrupt else sim.teams_state[t].capital for t in ids]
    rank = 1 + sum(c > cash[0] for c in cash[1:]) + 0.5 * sum(c == cash[0] for c in cash[1:])
    return dict(rank=rank, cash=cash[0] / cfg.initial_state.starting_capital, slow=slow, frozen=frozen / turns,
                path=path,
                table=sorted(zip(cash, roster), reverse=True))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cands", nargs="+")
    ap.add_argument("--draws", default="0-3")
    ap.add_argument("--seeds", type=int, default=1)
    ap.add_argument("--fields", default="A,B,C,D")
    ap.add_argument("--fam", default=",".join(FAMILIES))
    ap.add_argument("--table", action="store_true", help="print the mean place of every bot (first candidate's games)")
    a = ap.parse_args()
    lo, hi = map(int, a.draws.split("-"))
    cands = [c.split("=", 1) for c in a.cands]
    keys = [(f, fam, k, 100 + s + 10 * k) for f in a.fields.split(",") for fam in a.fam.split(",")
            for k in range(lo, hi + 1) for s in range(a.seeds)]
    res = {}
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        for n, spec in cands:
            res[n] = dict(zip(keys, ex.map(play, [(spec, *k) for k in keys])))
    print("cells: mean rank | median final cash / start | % turns with no trade at all")
    print(f"{'':12s}" + "".join(f"{n:>26s}" for n, _ in cands))
    for lab, flt in [(f, lambda k, f=f: k[1] == f) for f in a.fam.split(",")] + [("ALL", lambda k: True)]:
        row = ""
        for n, _ in cands:
            v = [x for k, x in res[n].items() if flt(k)]
            row += f"{st.mean(x['rank'] for x in v):8.2f}rk {st.median(x['cash'] for x in v):7.2f}x {100 * st.mean(x['frozen'] for x in v):4.0f}%"
        print(f"{lab:12s}" + row)
    b = cands[0][0]
    for n, _ in cands[1:]:
        d = [res[b][k]["rank"] - res[n][k]["rank"] for k in keys]
        g = math.exp(st.mean(math.log(max(res[n][k]["cash"], 1e-3) / max(res[b][k]["cash"], 1e-3)) for k in keys))
        print(f"{n} vs {b}: cash x{g:.2f}; rank: better {sum(x > 0 for x in d)} worse {sum(x < 0 for x in d)} tie {sum(x == 0 for x in d)}")
    print("max ms", {n: round(1000 * max(x["slow"] for x in res[n].values()), 1) for n, _ in cands})
    if a.table:
        rk: dict = {}
        for x in res[b].values():
            for i, (_, s) in enumerate(x["table"]):
                rk.setdefault(s, []).append(i + 1)
        for s, v in sorted(rk.items(), key=lambda z: st.mean(z[1])):
            print(f"   {s:28s}{st.mean(v):6.2f}")


if __name__ == "__main__":
    main()
