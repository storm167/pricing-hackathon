"""Which of v21's three changes hurts? Only on calibration markets where v20 > v21 holds in ALL four re-tests
(2 new seeds with the drawn rivals, 1 each with U1, U2). INCONCLUSIVE BY DESIGN: it compares
the variants on the same games used to pick the markets, and uses U1/U2 as a filter (so they are no longer held-out). Needs runs/calib_raw.json.

  uv run python tools/dme_attrib.py 24
"""
import json
import math
import statistics as st
import sys

import dme_calib as C

VAR = ["cand-v20_lad0", "cand-v20_resid", "cand-v20_late"]
TEST = ((5001, "RR"), (5002, "RR"), (5003, "U1"), (5004, "U2"))

if __name__ == "__main__":
    raw = json.loads(C.RAW.read_text())
    for f in C.FAMS:
        ok = {k: x for k, x in raw[f].items() if len(x) == 2}
        top = [int(k) for k in sorted(ok, key=lambda k: C.dist(f, ok[k]))[: int(sys.argv[1])]]

        def games(ks, specs):
            jobs = [(f, k, s, sd, fl) for k in ks for s in specs for sd, fl in TEST]
            return {(j[1], j[2], j[3]): max(x[2], 0.05) for j, x in zip(jobs, C.run(jobs)) if x}

        g = games(top, ["v20", "v21"])
        keep = [k for k in top if all(g.get((k, "v20", sd), 0) > g.get((k, "v21", sd), 9e9) for sd, _ in TEST)]
        g.update(games(keep, VAR))
        print(f"{f}: survivors {len(keep)}/{len(top)}: {keep}")
        for s in ["v21"] + VAR:
            r = [math.log(g[k, s, sd] / g[k, "v20", sd]) for k in keep for sd, _ in TEST]
            if r:
                print(f"   {s:16s} cash vs v20: median x{math.exp(st.median(r)):.2f}, worse than v20 in {sum(x < 0 for x in r)}/{len(r)}"
                      f", worse than half v20 in {sum(x < math.log(.5) for x in r)}")
