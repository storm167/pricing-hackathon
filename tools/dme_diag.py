"""One official-sim game -> leaderboard + our per-turn trace. Shows WHO beats us and why.

  uv run python tools/dme_diag.py --field crowd34 --scen default --seed 100 [--spec ours] [--trace]
"""
from __future__ import annotations

import argparse
import copy
import statistics as st

from dme_bench import FIELDS, make, scenario  # noqa: F401  (sets sys.path)
from dme_simulator.agents.base import Decision
from dme_simulator.runner import _validate_decision
from dme_simulator.simulation import DMESimulator


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--field", default="crowd34")
    ap.add_argument("--scen", default="default")
    ap.add_argument("--seed", type=int, default=100)
    ap.add_argument("--spec", default="ours")
    ap.add_argument("--self", default="ours")
    ap.add_argument("--trace", action="store_true")
    a = ap.parse_args()
    roster = [a.spec] + [a.self if r == "SELF" else r for r in FIELDS[a.field]]
    cfg, turns = scenario(a.scen)
    turns = turns or cfg.turns
    ids = [f"t{i}" for i in range(len(roster))]
    agents = {t: make(sp) for t, sp in zip(ids, roster)}
    sim = DMESimulator(ids, cfg, seed=a.seed)
    sold = {t: 0 for t in ids}
    for turn in range(turns):
        dec = {}
        for t, ag in agents.items():
            if sim.teams_state[t].bankrupt:
                continue
            obs = sim.get_team_state(t)
            gc = copy.deepcopy(cfg.goods)
            try:
                d = ag.decide(state=obs, goods_config=gc)
                _validate_decision(d, obs, gc)
            except Exception:  # noqa: BLE001
                d = Decision()
            dec[t] = d
        rep = sim.run_turn(dec)
        for t in ids:
            sold[t] += sum(rep.units_sold.get(t, {}).values())
        if a.trace:
            me = sim.teams_state["t0"]
            lp = rep.listed_price.get("t0", {})
            print(f"T{turn+1:2d} cust={rep.customers:3d} cash={me.capital:9.0f} sold={rep.units_sold.get('t0', {})} "
                  f"price={ {g: round(v) for g, v in lp.items()} } inv={ {g: q for g, q in me.inventory.items() if q} }")
    rows = sorted(((sim.teams_state[t].capital, t, sp) for t, sp in zip(ids, roster)), reverse=True)
    for i, (c, t, sp) in enumerate(rows, 1):
        print(f"{i:2d} {t:4s} {c:10.0f} sold={sold[t]:4d}  {sp}{'   <== US' if t == 't0' else ''}")


if __name__ == "__main__":
    main()
