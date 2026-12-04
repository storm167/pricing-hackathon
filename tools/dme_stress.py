"""Fail-safe stress test of the exact submitted file: hidden exceptions (inner _decide), invalid decisions, timing."""
import copy
import importlib.util
import os
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, "tools")
import dme_bench as b  # noqa: E402
from dme_simulator.agents.base import Decision  # noqa: E402
from dme_simulator.runner import _validate_decision  # noqa: E402
from dme_simulator.simulation import DMESimulator  # noqa: E402

FILE = sys.argv[1] if len(sys.argv) > 1 else "runs/agent_v13/agent.py"


def load():
    sp = importlib.util.spec_from_file_location("submitted", FILE)
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod.DMEAgent


def play(args):
    scen, seed = args
    cls = load()
    cfg, turns = b.scenario(scen)
    turns = turns or cfg.turns
    rivals = (["dummy", "patient", "pricewar"] + b.STRONG + ["learner", "under", "dumper", "maxbid", "hoarder:mult=2,share=0.3"]
              + ["learner:init=3", "naive:markup=3", "under:markup=1.5"] * 4 + ["patient"] * 2)
    ids = [f"t{i}" for i in range(1 + len(rivals))]
    agents = {"t0": cls()}
    agents.update({t: b.make(s) for t, s in zip(ids[1:], rivals)})
    sim = DMESimulator(ids, cfg, seed=seed)
    errs, invalid, worst, calls = [], 0, 0.0, 0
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
                    d = a._decide(obs, gc)  # inner logic: surfaces exceptions the safety net would hide
                except Exception:  # noqa: BLE001
                    errs.append(traceback.format_exc().strip().splitlines()[-1])
                    d = a.decide(state=obs, goods_config=gc)  # what the portal would actually get
                worst = max(worst, time.perf_counter() - t0)
                calls += 1
                try:
                    _validate_decision(d, obs, gc)
                except Exception:  # noqa: BLE001
                    invalid += 1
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
    return scen, seed, calls, errs, invalid, worst, me.bankrupt, me.capital


def main():
    scens = (["default", "scaled", "tut_pricing", "tut_auction", "short", "tiny", "lean", "sensitive", "pricey", "openbook",
              "capacity", "stocked", "poor", "scarce", "fewcust", "poorcust", "richcust", "renamed", "fewbuyers"]
             + b.CUSTOM + b.GEN)
    jobs = [(s, sd) for s in scens for sd in (300, 301)]
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        res = list(ex.map(play, jobs))
    calls = sum(r[2] for r in res)
    errs = [(r[0], e) for r in res for e in r[3]]
    print(f"file: {FILE}")
    print(f"matches: {len(res)} ({len(scens)} scenarios x 2 seeds, 32 sellers); decisions by our bot: {calls}")
    print(f"hidden exceptions (safety net used): {len(errs)}")
    for sc, e in errs[:10]:
        print("   ", sc, "->", e)
    print(f"invalid decisions (would be an empty turn): {sum(r[4] for r in res)}")
    print(f"slowest decision: {max(r[5] for r in res) * 1000:.1f} ms (limit 100 ms)")
    print(f"bankrupt: {sum(r[6] for r in res)} of {len(res)} matches; lowest final cash: {min(r[7] for r in res):,.0f}")


if __name__ == "__main__":
    main()
