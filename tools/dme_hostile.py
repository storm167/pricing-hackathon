"""Hostile stress test of a submitted agent.py: extreme configs + fuzzed observations. Counts hidden exceptions,
invalid decisions, and the slowest decision."""
import copy
import importlib.util
import math
import os
import random
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace

sys.path.insert(0, "tools")
import dme_bench as b  # noqa: E402
from dme_simulator.agents.base import AuctionLot, Decision, Observation  # noqa: E402
from dme_simulator.config import load_config  # noqa: E402
from dme_simulator.runner import _validate_decision  # noqa: E402
from dme_simulator.simulation import DMESimulator  # noqa: E402

FILE = sys.argv[1] if len(sys.argv) > 1 else "runs/agent_v13/agent.py"
DEF = b.DME / "config/default.yaml"


def load():
    sp = importlib.util.spec_from_file_location("submitted", FILE)
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod.DMEAgent


def cfg_case(name):
    c = load_config(DEF)
    sup, cm, ist = c.suppliers, c.consumer_market, c.initial_state
    if name == "cash0":
        return replace(c, initial_state=replace(ist, starting_capital=0.0)), 40, 32
    if name == "cash1":
        return replace(c, initial_state=replace(ist, starting_capital=1.0)), 40, 32
    if name == "cash50":
        return replace(c, initial_state=replace(ist, starting_capital=50.0)), 40, 32
    if name == "cash1e9":
        return replace(c, initial_state=replace(ist, starting_capital=1e9)), 60, 32
    if name == "nosupply":
        s2 = {g: replace(s, production_min=0, production_max=0, stock_capacity=1) for g, s in sup.items()}
        return replace(c, suppliers=s2), 30, 32
    if name == "penny_materials":
        return replace(c, suppliers={g: replace(s, base_price=0.001) for g, s in sup.items()}), 40, 32
    if name == "million_materials":
        return replace(c, suppliers={g: replace(s, base_price=1e6) for g, s in sup.items()}), 40, 32
    if name in ("wtp_div100", "wtp_x100"):
        k = 0.01 if name == "wtp_div100" else 100.0
        segs = {n: replace(sg, willingness_to_pay={g: (a * k, bb * k) for g, (a, bb) in sg.willingness_to_pay.items()})
                for n, sg in cm.segments.items()}
        return replace(c, consumer_market=replace(cm, segments=segs)), 40, 32
    if name == "no_customers":
        return replace(c, consumer_market=replace(cm, base_customers=0, amplitude=0)), 30, 32
    if name == "alone":
        return c, 40, 1
    if name == "teams120":
        return c, 30, 120
    if name == "long300_openbook":
        return replace(c, agents=replace(c.agents, observe_all_transactions=True)), 300, 40
    if name == "cap1":
        return replace(c, production=replace(c.production, capacity_per_turn=1)), 40, 32
    if name == "stock5000":
        inv = {g: 1000 for g in c.goods.finished_goods}
        return replace(c, initial_state=replace(ist, initial_inventory=inv)), 40, 32
    raise KeyError(name)


CASES = ["cash0", "cash1", "cash50", "cash1e9", "nosupply", "penny_materials", "million_materials", "wtp_div100",
         "wtp_x100", "no_customers", "alone", "teams120", "long300_openbook", "cap1", "stock5000"]


def play(name):
    cls = load()
    cfg, turns, n = cfg_case(name)
    pool = ["dummy", "pricewar", "learner", "under", "dumper", "maxbid", "naive:markup=3"] + b.STRONG
    rivals = [pool[i % len(pool)] for i in range(n - 1)]
    ids = [f"t{i}" for i in range(n)]
    agents = {"t0": cls()}
    agents.update({t: b.make(s) for t, s in zip(ids[1:], rivals)})
    sim = DMESimulator(ids, cfg, seed=7)
    errs, invalid, worst = [], 0, 0.0
    for _ in range(turns):
        dec = {}
        for t, a in agents.items():
            if sim.teams_state[t].bankrupt:
                continue
            obs = sim.get_team_state(t)
            gc = copy.deepcopy(cfg.goods)
            if t == "t0":
                t0 = time.perf_counter()
                try:
                    d = a._decide(obs, gc)
                except Exception:  # noqa: BLE001
                    errs.append(traceback.format_exc().strip().splitlines()[-1])
                    d = a.decide(state=obs, goods_config=gc)
                worst = max(worst, time.perf_counter() - t0)
                try:
                    _validate_decision(d, obs, gc)
                    bad = [x for x in d.bids if not math.isfinite(x.price_per_unit)] + \
                          [x for x in d.listings if not math.isfinite(x.price)]
                    if bad:
                        raise ValueError("non-finite price")
                except Exception as e:  # noqa: BLE001
                    invalid += 1
                    errs.append(f"INVALID: {e}")
                    d = Decision()
            else:
                try:
                    d = a.decide(state=obs, goods_config=gc)
                    _validate_decision(d, obs, gc)
                except Exception:  # noqa: BLE001
                    d = Decision()
            dec[t] = d
        sim.run_turn(dec)
    me = sim.teams_state["t0"]
    start = cfg.initial_state.starting_capital
    return name, turns, n, errs, invalid, worst, me.bankrupt, me.capital, start


def fuzz(seed):
    """Random malformed-but-legal observations straight into _decide."""
    r = random.Random(seed)
    cls = load()
    c = load_config(DEF)
    gc = c.goods
    a = cls()
    errs, worst = [], 0.0
    teams = [f"t{i}" for i in range(r.choice([1, 2, 32, 80]))]
    for turn in range(1, 30):
        lots = [AuctionLot(m, r.choice([0, 0, 1, 5, 500]), r.choice([0.0, 0.001, 10.0, 1e7]))
                for m in gc.raw_materials if r.random() > 0.3]
        inv = {g: r.choice([0, 0, 1, 3, 10000]) for g in gc.raw_materials + gc.finished_goods if r.random() > 0.4}
        cap = r.choice([0.0, 0.5, 12000.0, 1e12])
        pub_inv = {t: dict(inv) if i == 0 else {} for i, t in enumerate(teams)}
        pub_cap = {t: cap if i == 0 else r.choice([0.0, 12000.0]) for i, t in enumerate(teams)}
        obs = Observation(turn=turn, capital=cap, inventory=inv, bankrupt=False, auction_lots=lots,
                          public_inventories=pub_inv, public_capital=pub_cap)
        t0 = time.perf_counter()
        try:
            d = a._decide(obs, copy.deepcopy(gc))
            _validate_decision(d, obs, gc)
        except Exception:  # noqa: BLE001
            errs.append(traceback.format_exc().strip().splitlines()[-1])
        worst = max(worst, time.perf_counter() - t0)
    return seed, errs, worst


def main():
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        res = list(ex.map(play, CASES))
        fz = list(ex.map(fuzz, range(200)))
    print(f"file: {FILE}\n")
    print(f"{'hostile case':20s}{'turns':>6s}{'teams':>6s}{'hidden exc':>11s}{'invalid':>8s}{'slowest ms':>11s}{'bankrupt':>9s}{'final cash':>16s}")
    for name, turns, n, errs, invalid, worst, bk, cap, start in res:
        print(f"{name:20s}{turns:6d}{n:6d}{len([e for e in errs if not e.startswith('INVALID')]):11d}{invalid:8d}"
              f"{worst * 1000:11.1f}{str(bk):>9s}{cap:16,.0f}  (start {start:,.0f})")
        for e in sorted(set(errs))[:3]:
            print("      ->", e)
    ferr = [(s, e) for s, es, _ in fz for e in es]
    print(f"\nfuzzed observations: 200 runs x 29 turns, hidden exceptions/invalid: {len(ferr)}, slowest {max(w for _, _, w in fz) * 1000:.1f} ms")
    for s, e in sorted(set(ferr), key=lambda x: x[1])[:8]:
        print("   seed", s, "->", e)


if __name__ == "__main__":
    main()
