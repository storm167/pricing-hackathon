"""Independent practice rivals for phase 2 (own code, no rival source). Different logic from dme_bot on purpose.

DemandFit: fits sell-rate vs price per good and picks the profit-maximising price; cheap bids.   (frugal grower)
Frugal:    wide price ladder, buys only what sold, bids near the reserve.                        (frugal, cautious)
KitBuyer:  buys complete kits, bids a share of the kit's sale value split by reserve cost.       (big spender)
Raider:    escalates bids on contested materials up to 40x reserve, sells high.                  (auction war)
"""
from __future__ import annotations

import math

from dme_simulator.agents.base import AssemblyOrder, BaseAgent, Bid, Decision, Listing


class _Base(BaseAgent):
    def __init__(self, **kw):
        self.k = {**dict(boost=2.5), **self.D, **kw}
        self.ns = self.na = 0
        self.price, self.rate, self.mult, self.asked, self.listed = {}, {}, {}, {}, {}

    def decide(self, state, goods_config):
        s, gc, k = state, goods_config, self.k
        rec = {r.output_good: (n, r.inputs) for n, r in gc.recipes.items()}
        res = {l.good: l.reserve_price for l in s.auction_lots}
        lot = {l.good: l.quantity for l in s.auction_lots}
        sold, won = {}, {}
        for t in s.sales_transactions[self.ns:]:  # own sales only (default visibility)
            sold.setdefault(t.good, []).append((t.price, t.quantity))
        for t in s.auction_transactions[self.na:]:
            won[t.good] = won.get(t.good, 0) + t.quantity
        self.ns, self.na = len(s.sales_transactions), len(s.auction_transactions)
        cost = {g: sum(res.get(m, 0) * q for m, q in i.items()) for g, (_, i) in rec.items()}
        for m, q in self.asked.items():
            f = won.get(m, 0) / max(1, q)
            self.mult[m] = min(k["mmax"], self.mult[m] * k["mup"]) if f < 0.8 else max(1.0, self.mult[m] * k["mdn"])
        inv = dict(s.inventory)
        for g in rec:
            self.price.setdefault(g, cost[g] * k["init"])
            n = sum(q for _, q in sold.get(g, []))
            L = self.listed.get(g, 0)
            if L:
                boost = k["boost"] if n >= 0.95 * L else 1.0
                self.rate[g] = 0.7 * self.rate.get(g, k["r0"]) + 0.3 * n * boost
                self.learn(g, n, L, sold.get(g, []), cost[g])
        want = {g: min(600, max(2, math.ceil(k["cover"] * (self.rate.get(g, k["r0"]) + 0.5)))) for g in rec}
        order = sorted(rec, key=lambda g: -(self.price[g] - cost[g]) * min(1.0, self.rate.get(g, 1)))
        need, asm, cap = {}, [], {}
        for g in order:
            n = max(0, want[g] - inv.get(g, 0))
            if n and self.price[g] > 1.1 * cost[g]:
                asm.append(AssemblyOrder(rec[g][0], n))
                for m, q in rec[g][1].items():
                    need[m] = need.get(m, 0) + q * n
                    c = k["share"] * self.price[g] * res.get(m, 0) / max(1e-9, cost[g])
                    cap[m] = max(cap.get(m, 0), c)
        bids, self.asked = [], {}
        budget = k["spend"] * s.capital
        for m, n in need.items():
            n = min(lot.get(m, 0), n - inv.get(m, 0))
            if n <= 0:
                continue
            self.mult.setdefault(m, k["m0"])
            p = min(res[m] * self.mult[m], max(res[m], cap[m]))
            n = min(n, int(budget // p))
            if n > 0:
                bids.append(Bid(m, n, p)); self.asked[m] = n; budget -= n * p
        out, self.listed = [], {}
        for g in rec:
            q = min(600, inv.get(g, 0) + sum(a.quantity for a in asm if a.recipe_name == rec[g][0]))
            if q > 0:
                self.listed[g] = q
                lad = k["lad"]
                for j in range(q):
                    f = 1 + lad * ((j % 4) - 1) if q > 1 else 1
                    out.append(Listing(g, 1, round(max(0.01, self.price[g] * f), 2)))
        return Decision(bids=bids, assembly=asm, listings=out)

    def learn(self, g, n, L, px, c):
        f = n / L
        self.price[g] *= 1 + self.k["up"] * (f - self.k["goal"])
        self.price[g] = max(self.price[g], self.k["floor"] * c)


class DemandFit(_Base):
    D = dict(init=5, r0=2.0, cover=4, m0=1.15, mup=1.25, mdn=0.93, mmax=12, share=0.5, spend=0.4, lad=0.12, up=0.2,
             goal=0.3, floor=1.3)

    def learn(self, g, n, L, px, c):  # per-rung sell rates -> logistic in log price -> argmax (p-c)*rate
        h = self.__dict__.setdefault("h", {}).setdefault(g, [])
        avg = sum(p * q for p, q in px) / n if n else self.price[g]
        h.append((math.log(max(avg, 1e-6)), (n + 0.2) / (L + 0.6)))
        del h[:-25]
        mx = sum(x for x, _ in h) / len(h)
        my = sum(math.log(y) for _, y in h) / len(h)
        sxx = sum((x - mx) ** 2 for x, _ in h)
        b = -sum((x - mx) * (math.log(y) - my) for x, y in h) / sxx if sxx > 1e-3 else 2.0
        b = min(6.0, max(1.3, 0.5 * b + 1.0))          # elasticity, shrunk to a sane range
        best = max(c, 1e-6) * b / (b - 1)
        tilt = 1 + self.k["up"] * (n / L - self.k["goal"])  # demand moved? follow it
        self.price[g] = max(self.k["floor"] * c, self.price[g] * tilt * (best / self.price[g]) ** 0.08)


class Frugal(_Base):
    D = dict(init=8, r0=1.0, cover=3, m0=1.02, mup=1.12, mdn=0.95, mmax=4, share=0.35, spend=0.08, lad=0.2, up=0.15,
             goal=0.35, floor=1.5)


class KitBuyer(_Base):
    D = dict(init=4, r0=5.0, cover=6, m0=2.5, mup=1.4, mdn=0.85, mmax=15, share=0.6, spend=0.8, lad=0.05, up=0.25,
             goal=0.4, floor=1.2)


class Raider(_Base):
    D = dict(init=7, r0=3.0, cover=5, m0=1.5, mup=1.7, mdn=0.9, mmax=40, share=0.8, spend=0.6, lad=0.1, up=0.2,
             goal=0.3, floor=1.6)
