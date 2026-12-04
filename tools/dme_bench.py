"""Bench on the OFFICIAL simulator (repo root: src/dme_simulator). Score = mean rank by final cash, like the hackathon.

Usage:
  uv run python tools/dme_bench.py A="ours" B="ours:split=1" [--seeds 6]
Each candidate is put into the same fields/scenarios/seeds (paired); we report its mean rank,
mean final cash, and win rate vs the other candidate.
"""

from __future__ import annotations

import argparse
import copy
from dataclasses import replace
import os
import statistics as st
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENT = "src/dme_simulator/agents/dme_bot/agent.py"  # OUR BOT (the file we submit)
DME = ROOT  # official simulator = repo root (fork of AIRIC-Polimi/pmds-pricing-hackathon)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(DME / "src"))

from dme_simulator.agents.base import Decision  # noqa: E402
from dme_simulator.config import load_config  # noqa: E402
from dme_simulator.runner import _validate_decision  # noqa: E402
from dme_simulator.simulation import DMESimulator  # noqa: E402


def make(spec: str):
    """'ours:split=1,up=0.2' | 'dummy' | 'pricewar' | 'patient' | 'naive:markup=4' | 'learner' | ..."""
    name, _, args = spec.partition(":")
    kw = {}
    for part in filter(None, args.split(",")):
        k, v = part.split("=")
        try:
            kw[k] = int(v)
        except ValueError:
            kw[k] = float(v)
    import rivals  # tools/rivals.py (practice opponents)
    import rivals2  # phase-2 rivals
    from dme_simulator.agents.dme_bot.agent import DMEAgent
    import importlib.util

    def builtin(n):
        path = DME / "src/dme_simulator/agents/builtin_bundles" / n / "agent.py"
        sp = importlib.util.spec_from_file_location(f"bi_{n}", path)
        mod = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(mod)
        return getattr(mod, n)

    def prev(**k):
        """our agent.py as committed at git HEAD (or $PREV_REF): the reference to beat."""
        import subprocess
        ref = os.environ.get("PREV_REF", "HEAD")
        out = ROOT / "runs" / f"prev_{ref.replace('/', '_')}.py"
        if not out.exists() or os.environ.get("_PREV_FRESH") != "1":
            out.parent.mkdir(exist_ok=True)
            src = subprocess.run(["git", "show", f"{ref}:{AGENT}"], cwd=ROOT, capture_output=True,
                                 text=True, check=True).stdout
            if not out.exists() or out.read_text() != src:
                out.write_text(src)
        sp = importlib.util.spec_from_file_location(f"prev_{ref}", out)
        mod = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(mod)
        return mod.DMEAgent(**k)

    table = {
        "ours": DMEAgent,
        "prev": prev,
        "dummy": lambda **k: builtin("DummyAgent")(),
        "pricewar": lambda **k: builtin("PriceWarAgent")(),
        "patient": lambda **k: builtin("PatientAgent")(),
        "naive": rivals.NaiveMarkup,
        "learner": rivals.Learner,
        "hoarder": rivals.Hoarder,
        "under": rivals.Undercutter,
        "maxbid": rivals.MaxBidder,
        "dumper": rivals.Dumper,
        "rule": rivals.RuleOfThumb,
        "sniper": rivals.Sniper,
        "explorer": rivals.Explorer,
        "fit": rivals2.DemandFit,
        "frugal": rivals2.Frugal,
        "kit": rivals2.KitBuyer,
        "raider": rivals2.Raider,
    }
    if name[:1] == "v" and name[1:].isdigit():  # frozen version: submissions/vN/agent.py (v13 = final upload)
        sp = importlib.util.spec_from_file_location(f"ver_{name}", ROOT / "submissions" / name / "agent.py")
        mod = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(mod)
        return mod.DMEAgent(**kw)
    if name.startswith("cand-"):  # frozen candidate: candidates/<name>/agent.py
        sp = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / "candidates" / name[5:] / "agent.py")
        mod = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(mod)
        return mod.DMEAgent(**kw)
    return table[name](**kw)


# Opponent fields (the candidate is added as one extra team).
FIELDS = {
    "official3": ["dummy", "pricewar", "patient"],
    "mix7": ["dummy", "pricewar", "naive", "naive:markup=5", "learner", "hoarder", "under"],
    "strong7": ["learner", "learner:init=6,bid=2", "hoarder", "hoarder:mult=3.5",
                "learner:up=0.2,buffer=6", "under", "SELF"],
    "crowd15": ["dummy", "pricewar", "naive", "naive:markup=5", "naive:markup=2", "learner",
                "learner:init=6,bid=2", "learner:up=0.2", "hoarder", "hoarder:mult=3.5", "under",
                "under:markup=3", "SELF", "SELF", "patient"],
}
FIELDS["crowd34"] = FIELDS["crowd15"] * 2 + ["hoarder:mult=5", "learner:init=3", "naive:markup=8", "SELF"]
# Modelled on the REAL portal tournament #89 (18 Nov 15:28, default scenario): 31 teams + 3 baselines in ONE market,
# most teams end ~11k (start 12k), 3 teams idle at exactly 12k, top ~14.6k, nobody bankrupt.
FIELDS["real34"] = ["dummy", "patient", "pricewar", "patient", "patient", "patient",
                    "naive:markup=3", "naive:markup=4", "naive:markup=5", "naive:markup=6", "naive:markup=3,batch=2",
                    "naive:markup=4,bid=1.5", "naive:markup=5,batch=2", "naive:markup=8",
                    "learner", "learner:init=3", "learner:init=6,bid=2", "learner:up=0.2", "learner:down=0.1",
                    "learner:bid=1.2", "learner:buffer=5", "learner:init=5,bid=2.5", "learner:cut_frac=0.3",
                    "learner:init=2.5", "under", "under:markup=3", "under:markup=1.5", "under:markup=2.5",
                    "hoarder:mult=2,share=0.3", "hoarder:mult=2.5,share=0.2", "SELF", "SELF", "SELF"]
# Harsher: real top teams are adaptive bots too. 8 strong rivals = our bot with other styles.
STRONG = ["ours:init_mult=3,crowd_init_mult=3", "ours:down=0.25,up=0.05", "ours:bid_init=5,crowd_bid_init=5,value_frac=1.0,dry_max=1.0",
          "ours:cover=3,raw_cover=1", "ours:floor_mult=1.1,crowd_init_mult=4", "ours:crowd_init_mult=10,down=0.08",
          "ours:split=0", "ours:demand_teams=0,crowd_supply=0"]
FIELDS["real34h"] = ["dummy", "patient", "pricewar", "patient", "patient",
                     "naive:markup=3", "naive:markup=5", "naive:markup=4,bid=1.5", "naive:markup=8",
                     "learner", "learner:init=3", "learner:init=6,bid=2", "learner:up=0.2", "learner:init=5,bid=3",
                     "learner:bid=1.2", "learner:init=2.5", "under", "under:markup=3", "under:markup=1.5",
                     "hoarder:mult=2,share=0.3", "hoarder:mult=2.5,share=0.2"] + STRONG + ["SELF", "SELF", "SELF", "SELF"]
# robustness field: crude archetypes (max-bid hoarders, at-cost dumpers, fixed 2x-cost rule bots, reserve snipers)
FIELDS["wild15"] = ["maxbid", "maxbid:mult=8,markup=4", "dumper", "dumper:markup=1.4,batch=4", "rule", "rule:bid=1.5,markup=3",
                    "sniper", "sniper:markup=4,dump_every=3", "learner", "hoarder", "under", "naive", "pricewar", "SELF", "SELF"]


def scenario(name: str):
    if name.startswith("gen") and name[3:].isdigit():  # procedural variants (tools/dme_scenarios.py)
        from dme_scenarios import generate
        return generate(int(name[3:]))
    if name == "default":
        return load_config(DME / "config/default.yaml"), None
    if name == "scaled":
        return load_config(DME / "config/scaled_market.yaml"), None
    if name == "extended":  # portal default_extended (guess): start 40k (seen in portal JSON), 240 turns, big market
        c = load_config(DME / "config/scaled_market.yaml")
        return replace(c, initial_state=replace(c.initial_state, starting_capital=40000.0)), 240
    if name == "extended_d":  # alternative guess: default market, start 40k, 240 turns
        c = load_config(DME / "config/default.yaml")
        return replace(c, initial_state=replace(c.initial_state, starting_capital=40000.0)), 240
    if name == "d120":  # portal 26 Nov: default market, 120 turns (12 sellers)
        return load_config(DME / "config/default.yaml"), 120
    if name.startswith("long_gen"):  # portal 26 Nov: unknown 300-turn scenarios -> generated markets run 300 turns
        c, _ = scenario(name[5:])
        return c, 300
    if name == "ext80":  # the REAL portal/final default_extended: default market, start 40k, 80 turns
        c = load_config(DME / "config/default.yaml")
        return replace(c, initial_state=replace(c.initial_state, starting_capital=40000.0)), 80
    if name == "short":   # private scenario guess: fewer turns
        return load_config(DME / "config/default.yaml"), 20
    if name == "lean":    # private guess: fewer customers, scarcer displays, pricier materials
        c = load_config(DME / "config/default.yaml")
        sup = {g: replace(s, base_price=s.base_price * 2) for g, s in c.suppliers.items()}
        sup["DISPLAY"] = replace(sup["DISPLAY"], production_min=10, production_max=15)
        cm = replace(c.consumer_market, base_customers=15, amplitude=5)
        return replace(c, suppliers=sup, consumer_market=cm), None
    if name == "sensitive":  # private guess: price-sensitive customers, more of them
        c = load_config(DME / "config/default.yaml")
        cm = replace(c.consumer_market, price_sensitivity_beta=0.03, base_customers=40)
        return replace(c, consumer_market=cm), None
    if name in ("tut_pricing", "tut_auction"):
        return load_config(DME / f"config/tutorial_{name[4:]}.yaml"), None
    if name == "pricey":  # private guess: materials 6x dearer (phone ~340 of materials)
        c = load_config(DME / "config/default.yaml")
        sup = {g: replace(s, base_price=s.base_price * 6) for g, s in c.suppliers.items()}
        return replace(c, suppliers=sup), None
    if name == "openbook":  # all transactions visible
        c = load_config(DME / "config/default.yaml")
        return replace(c, agents=replace(c.agents, observe_all_transactions=True)), None
    if name == "capacity":  # private guess: max 4 units built per team per turn
        c = load_config(DME / "config/default.yaml")
        return replace(c, production=replace(c.production, capacity_per_turn=4)), None
    if name == "stocked":  # private guess: everyone starts with materials + some finished goods
        c = load_config(DME / "config/default.yaml")
        inv = {"CHIP": 20, "DISPLAY": 10, "BATTERY": 10, "CASING": 10, "PHONE": 5, "LAPTOP": 2}
        return replace(c, initial_state=replace(c.initial_state, initial_inventory=inv)), None
    if name == "tiny":  # 10 turns
        return load_config(DME / "config/default.yaml"), 10
    if name == "poor":  # little starting cash
        c = load_config(DME / "config/default.yaml")
        return replace(c, initial_state=replace(c.initial_state, starting_capital=1500.0)), None
    # Extremes the judges said may appear in the private scenarios (18 Nov): very few materials, poor/rich customers.
    if name == "scarce":  # suppliers produce 1/5 of default (e.g. DISPLAY 3-5 per turn for the whole market)
        c = load_config(DME / "config/default.yaml")
        sup = {g: replace(s, production_min=max(1, s.production_min // 5), production_max=max(1, s.production_max // 5),
                          stock_capacity=max(1, (s.stock_capacity or 5 * s.production_max) // 5))
               for g, s in c.suppliers.items()}
        return replace(c, suppliers=sup), None
    if name == "fewcust":  # very few customers per turn (~6 instead of ~25)
        c = load_config(DME / "config/default.yaml")
        return replace(c, consumer_market=replace(c.consumer_market, base_customers=6, amplitude=2)), None
    if name in ("poorcust", "richcust"):  # willingness to pay x0.25 (below material cost for some goods) / x3
        k = 0.25 if name == "poorcust" else 3.0
        c = load_config(DME / "config/default.yaml")
        segs = {n: replace(s, willingness_to_pay={g: (lo * k, hi * k) for g, (lo, hi) in s.willingness_to_pay.items()})
                for n, s in c.consumer_market.segments.items()}
        return replace(c, consumer_market=replace(c.consumer_market, segments=segs)), None
    if name == "renamed":  # private guess: other goods/recipes (single-input good, 10-unit luxury good), capacity cap
        from dme_simulator.config import GoodsConfig, RecipeConfig, SegmentConfig
        c = load_config(DME / "config/default.yaml")
        S = c.suppliers
        sup = {"ORE": S["CHIP"], "GLASS": S["DISPLAY"], "CELL": S["BATTERY"]}
        goods = GoodsConfig(["ORE", "GLASS", "CELL"], ["KNIFE", "LAMP", "ROBOT"], {
            "R_KNIFE": RecipeConfig("KNIFE", {"ORE": 1}),
            "R_LAMP": RecipeConfig("LAMP", {"ORE": 1, "GLASS": 2}),
            "R_ROBOT": RecipeConfig("ROBOT", {"ORE": 4, "GLASS": 3, "CELL": 3})})
        seg = {"LOW": SegmentConfig(0.5, {"KNIFE": 3, "LAMP": 1}, {"KNIFE": (40.0, 90.0), "LAMP": (120.0, 220.0)}),
               "MID": SegmentConfig(0.35, {"LAMP": 2, "ROBOT": 1}, {"LAMP": (180.0, 300.0), "ROBOT": (700.0, 1200.0)}),
               "TOP": SegmentConfig(0.15, {"ROBOT": 3}, {"ROBOT": (1200.0, 2200.0)})}
        cm = replace(c.consumer_market, base_customers=30, amplitude=10, price_sensitivity_beta=0.015, segments=seg)
        return replace(c, suppliers=sup, goods=goods, consumer_market=cm,
                       production=replace(c.production, capacity_per_turn=6)), 30
    if name == "fewbuyers":  # private guess: thin demand (some turns ~2 customers), rich teams, 30 turns
        c = load_config(DME / "config/default.yaml")
        cm = replace(c.consumer_market, base_customers=10, amplitude=8)
        return replace(c, consumer_market=cm,
                       initial_state=replace(c.initial_state, starting_capital=20000.0)), 30
    custom = DME / "config/custom" / f"{name}.yaml"  # generated by tools/make_configs.py
    if custom.exists():
        return load_config(custom), None
    raise KeyError(name)


SCENARIOS = ["default", "scaled", "short", "lean", "sensitive"]
ROBUST = ["tut_pricing", "tut_auction", "pricey", "openbook"]
EXTRA = ["capacity", "stocked", "tiny", "poor"]  # more private-scenario guesses (added R18)
EXTREME = ["scarce", "fewcust", "poorcust", "richcust"]  # judges' hints, 18 Nov
GEN = [f"gen{k}" for k in range(30)]  # procedural secret-scenario guesses: --scen $(python -c ...) or make dme-gen
WILD = ["renamed", "fewbuyers"]  # other goods/recipes, thin demand
# Price-war field: real34 with the idle/naive half replaced by dumpers and undercutters (portal #219: default lost money)
FIELDS["war34"] = ["dummy", "patient", "pricewar", "dumper", "dumper:markup=1.4,batch=4", "dumper", "under:markup=1.5",
                   "under:markup=1.5", "under", "under:markup=2.5", "maxbid", "maxbid:mult=8,markup=4", "rule",
                   "rule:bid=1.5,markup=3", "sniper", "learner", "learner:init=3", "learner:up=0.2", "learner:init=2.5",
                   "naive:markup=3", "naive:markup=4", "hoarder:mult=2,share=0.3"] + STRONG + ["SELF", "SELF", "SELF"]
# Portal ~17:00: ~10 bots never trade and tie at exactly start capital; ending below it drops us under the whole block
FIELDS["block34"] = ["dummy", "pricewar", "patient"] + ["patient"] * 9 + ["learner", "learner:init=3", "under", "under:markup=1.5",
                     "dumper", "maxbid", "naive:markup=3", "naive:markup=5", "hoarder:mult=2,share=0.3"] + STRONG + ["SELF", "SELF"]
# Fewer real teams than the portal shows (multi-account uploads): final ~29 teams + 3 baselines, maybe fewer
FIELDS["h28"] = ["dummy", "patient", "pricewar", "patient", "patient", "naive:markup=3", "naive:markup=5",
                 "learner", "learner:init=3", "learner:init=6,bid=2", "learner:init=5,bid=3", "under", "under:markup=1.5",
                 "dumper", "maxbid", "hoarder:mult=2,share=0.3"] + STRONG + ["SELF", "SELF", "SELF"]
FIELDS["h20"] = ["dummy", "patient", "pricewar", "patient", "learner", "learner:init=3", "learner:init=5,bid=3",
                 "under", "dumper", "hoarder:mult=2,share=0.3"] + STRONG[:7] + ["SELF", "SELF"]
# Modelled on the REAL FINAL (18 Nov): ~33 sellers, 3 baselines, a few strong adaptive teams incl. winner-like
# explorers (low opening bids, price experiments), our own past versions as stand-ins for other good teams.
# SELF = fixed opponents for A/B (use --self v13). Scenarios: FINAL = default + ext80 + 4 unknown (GEN subset).
FIELDS["final33"] = ["dummy", "patient", "pricewar", "patient", "naive:markup=3", "naive:markup=5",
                     "learner", "learner:init=3", "learner:init=6,bid=2", "learner:init=5,bid=3", "under",
                     "under:markup=1.5", "dumper", "maxbid", "rule", "sniper", "hoarder:mult=2,share=0.3",
                     "explorer", "explorer:init=6,spread=0.2", "explorer:bid=1.2,up=0.12", "explorer:init=3,bid=1.0",
                     "v7", "v12", "ours:crowd_init_mult=4", "ours:split=0",
                     "explorer:init=5,spread=0.1", "explorer:bid=1.1,down=0.05", "learner:init=4,bid=1.3",
                     "learner:up=0.15,down=0.08", "naive:markup=4", "SELF", "SELF"]
# Lesson after the final: a field full of copies of our own bot escalates the auctions into a war nobody wins (the
# do-nothing Patient baseline ranked 1st in final33 v1 with 7 clones). Real fields are diverse: max 2 clones here.
# Medium field: in 33-seller markets with few customers NOBODY profits (6/12 GEN scenarios: do-nothing Patient wins),
# so also judge in a field where good play can make money: 3 baselines + 9 capable, varied teams (2 clones).
FIELDS["final12"] = ["dummy", "patient", "pricewar", "v7", "v12", "explorer", "explorer:init=6,spread=0.2",
                     "learner:init=4,bid=1.3", "learner:init=6,bid=2", "under", "SELF", "SELF"]
CUSTOM = sorted(p.stem for p in (DME / "config/custom").glob("x_*.yaml"))  # tools/make_configs.py


def run_game(args):
    roster, scen, seed = args
    cfg, turns = scenario(scen)
    turns = turns or cfg.turns
    ids = [f"t{i}" for i in range(len(roster))]
    agents = {t: make(sp) for t, sp in zip(ids, roster)}
    sim = DMESimulator(ids, cfg, seed=seed)
    slow = 0.0
    for _ in range(turns):
        dec = {}
        for t, a in agents.items():
            if sim.teams_state[t].bankrupt:
                continue
            obs = sim.get_team_state(t)
            gc = copy.deepcopy(cfg.goods)
            t0 = time.perf_counter()
            try:
                d = a.decide(state=obs, goods_config=gc)  # keyword call, like the official runner
                _validate_decision(d, obs, gc)
            except Exception as e:  # noqa: BLE001
                if t == "t0":
                    raise
                d = Decision()
            dt = time.perf_counter() - t0
            if t == "t0":
                slow = max(slow, dt)
            dec[t] = d
        sim.run_turn(dec)
    cash = [sim.teams_state[t].capital if not sim.teams_state[t].bankrupt else -1e9 for t in ids]
    rank = 1 + sum(c > cash[0] for c in cash[1:]) + 0.5 * sum(c == cash[0] for c in cash[1:])
    return dict(rank=rank, cash=cash[0], slow=slow, n=len(ids),
                best_rival=max(cash[1:]), cash_all=cash)


def evaluate(spec, fields, scens, seeds, pool, self_spec):
    jobs, keys = [], []
    for f in fields:
        for sc in scens:
            for sd in seeds:
                selfs = self_spec.split("|")  # several SELF specs -> SELF slots filled round-robin
                k = iter(range(10**6))
                roster = [spec] + [selfs[next(k) % len(selfs)] if r == "SELF" else r for r in FIELDS[f]]
                jobs.append((roster, sc, sd))
                keys.append((f, sc, sd))
    return dict(zip(keys, pool.map(run_game, jobs, chunksize=1)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cands", nargs="+", help="NAME=spec, e.g. A=ours B=ours:split=1")
    ap.add_argument("--seeds", type=int, default=6)
    ap.add_argument("--self", default="ours", help="spec(s) for SELF clones, 'a|b' = mixed population")
    ap.add_argument("--fields", default=",".join(f for f in FIELDS if f != "wild15"))  # wild15: opt-in
    ap.add_argument("--scen", default=",".join(SCENARIOS))
    a = ap.parse_args()
    cands = [c.split("=", 1) for c in a.cands]
    fields = [f for f in a.fields.split(",") if f]
    scens = []
    for x in filter(None, a.scen.split(",")):
        scens += {"GEN": GEN, "EXTREME": EXTREME, "CUSTOM": CUSTOM, "GEN12": GEN[:12],
                  "FINAL": ["default", "ext80"] + GEN[:12]}.get(x, [x])
    seeds = list(range(100, 100 + a.seeds))
    res = {}
    with ProcessPoolExecutor(max_workers=os.cpu_count()) as pool:
        for name, spec in cands:
            res[name] = evaluate(spec, fields, scens, seeds, pool, a.self)
    names = [n for n, _ in cands]
    print(f"{'':10s}" + "".join(f"{n:>22s}" for n in names))
    def row(label, keyfilter):
        cells = []
        for n in names:
            vals = [v for k, v in res[n].items() if keyfilter(k)]
            r = st.mean(v["rank"] for v in vals)
            c = st.mean(v["cash"] for v in vals)
            cells.append(f"{r:6.2f} rk {c:10.0f} $")
        print(f"{label:10s}" + "".join(f"{x:>22s}" for x in cells))
    for f in fields:
        row(f, lambda k, f=f: k[0] == f)
    for sc in scens:
        row(sc, lambda k, sc=sc: k[1] == sc)
    row("ALL", lambda k: True)
    gens = [sc for sc in scens if sc.startswith("gen")]
    if "default" in scens and "ext80" in scens and gens:
        # the final's score: mean rank over 6 equal-weight scenarios = default, default_extended, 4 unknown ones
        cells = []
        for n in names:
            m = lambda f: st.mean(v["rank"] for k, v in res[n].items() if f(k[1]))
            cells.append(f"{(m(lambda x: x == 'default') + m(lambda x: x == 'ext80') + 4 * m(lambda x: x in gens)) / 6:6.2f} rk")
        print(f"{'FINAL6':10s}" + "".join(f"{x:>22s}" for x in cells) + "   (default + ext80 + 4 x mean GEN) / 6")
    print("max decide ms:", {n: round(1000 * max(v["slow"] for v in res[n].values()), 1) for n in names})
    if len(names) >= 2:
        A, B = names[0], names[1]
        diffs = [res[A][k]["rank"] - res[B][k]["rank"] for k in res[A]]
        better = sum(d > 0 for d in diffs); worse = sum(d < 0 for d in diffs)
        print(f"{B} vs {A}: better rank in {better}, worse in {worse}, tie {len(diffs)-better-worse} of {len(diffs)} games;"
              f" mean rank delta {st.mean(diffs):+.3f}")


if __name__ == "__main__":
    main()
