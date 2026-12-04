"""Practice opponents for the DME bench: plausible student bots (not submitted)."""

from __future__ import annotations

import math

from dme_simulator.agents.base import AssemblyOrder, BaseAgent, Bid, Decision, Listing


def _cost(recipe, prices):
    return sum(prices.get(m, 0.0) * q for m, q in recipe.inputs.items())


class NaiveMarkup(BaseAgent):
    """Bids reserve*1.2 for a fixed batch, builds everything, single listing at markup x material cost."""

    def __init__(self, markup=3.0, batch=4, bid=1.2):
        self.markup, self.batch, self.bid = markup, batch, bid

    def decide(self, state, goods_config):
        s, gc = state, goods_config
        res = {l.good: l.reserve_price for l in s.auction_lots}
        want = {}
        for r in gc.recipes.values():
            for m, q in r.inputs.items():
                want[m] = want.get(m, 0) + q * self.batch
        bids = [Bid(m, max(0, want.get(m, 0) - s.inventory.get(m, 0)), res[m] * self.bid)
                for m in res if want.get(m, 0) > s.inventory.get(m, 0)]
        asm = [AssemblyOrder(n, self.batch) for n in gc.recipes]
        lst = []
        for n, r in gc.recipes.items():
            have = s.inventory.get(r.output_good, 0) + self.batch
            lst.append(Listing(r.output_good, have, round(self.markup * _cost(r, res), 2)))
        return Decision(bids, asm, lst)


class Learner(BaseAgent):
    """Competent student bot: sold-out-up / unsold-down pricing per good, bids reserve*bid,
    buys for the units it sold last turn plus a buffer. One listing per good."""

    def __init__(self, init=4.0, up=0.1, down=0.05, bid=1.5, buffer=3, cut_frac=0.5):
        self.init, self.up, self.down, self.bidm, self.buffer, self.cut_frac = init, up, down, bid, buffer, cut_frac
        self.price, self.listed, self.n = {}, {}, 0

    def decide(self, state, goods_config):
        s, gc = state, goods_config
        res = {l.good: l.reserve_price for l in s.auction_lots}
        sold = {}
        for t in s.sales_transactions[self.n:]:
            sold[t.good] = sold.get(t.good, 0) + t.quantity
        self.n = len(s.sales_transactions)
        for r in gc.recipes.values():
            g = r.output_good
            c = _cost(r, res)
            if g not in self.price:
                self.price[g] = self.init * c
            L = min(self.listed.get(g, 0), s.inventory.get(g, 0) + sold.get(g, 0))
            if L:
                if sold.get(g, 0) >= L:
                    self.price[g] *= 1 + self.up
                elif sold.get(g, 0) < self.cut_frac * L:
                    self.price[g] *= 1 - self.down
            self.price[g] = max(self.price[g], 1.2 * c)
        want = {}
        asm = []
        for n, r in sorted(gc.recipes.items(), key=lambda kv: -self.price[kv[1].output_good]):
            g = r.output_good
            k = sold.get(g, 0) + self.buffer
            asm.append(AssemblyOrder(n, max(0, k - s.inventory.get(g, 0))))
            for m, q in r.inputs.items():
                want[m] = want.get(m, 0) + q * k
        bids = [Bid(m, want[m] - s.inventory.get(m, 0), res[m] * self.bidm)
                for m in res if want.get(m, 0) > s.inventory.get(m, 0)]
        lst = []
        self.listed = {}
        for a in asm:
            g = gc.recipes[a.recipe_name].output_good
            q = s.inventory.get(g, 0) + a.quantity
            if q:
                lst.append(Listing(g, q, round(self.price[g], 2)))
                self.listed[g] = q
        return Decision(bids, asm, lst)


class Hoarder(BaseAgent):
    """Aggressive buyer: bids `mult` x reserve for a big share of every lot, sells at a fixed
    multiple of reserve cost with simple learning. Starves others of materials."""

    def __init__(self, mult=2.5, share=0.5, markup=5.0):
        self.mult, self.share, self.markup = mult, share, markup
        self.inner = Learner(init=markup, bid=mult, buffer=6)

    def decide(self, state, goods_config):
        s, gc = state, goods_config
        d = self.inner.decide(state=s, goods_config=gc)
        res = {l.good: l for l in s.auction_lots}
        bids = [Bid(m, int(l.quantity * self.share), l.reserve_price * self.mult) for m, l in res.items()]
        return Decision(bids, d.assembly, d.listings)


class Undercutter(BaseAgent):
    """Prices low (markup over cost) to grab volume; bids reserve*1.3."""

    def __init__(self, markup=2.0):
        self.inner = Learner(init=markup, up=0.03, down=0.1, bid=1.3, buffer=5)

    def decide(self, state, goods_config):
        s, gc = state, goods_config
        return self.inner.decide(state=s, goods_config=gc)


# ---- robustness archetypes (added R21): crude bots real teams plausibly submit ----

class MaxBidder(BaseAgent):
    """Greedy hoarder: bids `mult` x reserve for the WHOLE lot of every material every turn,
    builds whatever it can, lists everything at `markup` x reserve cost. Burns cash, starves rivals."""

    def __init__(self, mult=4.0, markup=2.5):
        self.mult, self.markup = mult, markup

    def decide(self, state, goods_config):
        s, gc = state, goods_config
        res = {l.good: l.reserve_price for l in s.auction_lots}
        bids = [Bid(l.good, l.quantity, round(l.reserve_price * self.mult, 2)) for l in s.auction_lots if l.quantity > 0]
        asm = [AssemblyOrder(n, 1000) for n in gc.recipes]
        lst = []
        for r in gc.recipes.values():
            q = s.inventory.get(r.output_good, 0) + 50
            lst.append(Listing(r.output_good, q, round(max(1.0, self.markup * _cost(r, res)), 2)))
        return Decision(bids, asm, lst)


class Dumper(BaseAgent):
    """Price undercutter: lists every unit just above material cost (`markup` x reserve cost, 1-unit
    listings), bids reserve x `bid` for a big batch. Tanks market prices for everyone."""

    def __init__(self, markup=1.15, bid=1.3, batch=8):
        self.markup, self.bid, self.batch = markup, bid, batch

    def decide(self, state, goods_config):
        s, gc = state, goods_config
        res = {l.good: l.reserve_price for l in s.auction_lots}
        want = {}
        for r in gc.recipes.values():
            for m, q in r.inputs.items():
                want[m] = want.get(m, 0) + q * self.batch
        bids = [Bid(m, want[m] - s.inventory.get(m, 0), round(res[m] * self.bid, 2))
                for m in res if want.get(m, 0) > s.inventory.get(m, 0)]
        asm = [AssemblyOrder(n, self.batch) for n in gc.recipes]
        lst = []
        for r in gc.recipes.values():
            q = s.inventory.get(r.output_good, 0) + self.batch
            pr = round(max(1.0, self.markup * _cost(r, res)), 2)
            lst.extend(Listing(r.output_good, 1, pr) for _ in range(q))
        return Decision(bids, asm, lst)


class RuleOfThumb(BaseAgent):
    """The 'tutorial' bot: bid reserve x 1.2 for an equal share (1/n_teams) of each lot, build as much
    as possible, price = 2 x material cost, never adapts."""

    def __init__(self, bid=1.2, markup=2.0):
        self.bid, self.markup = bid, markup

    def decide(self, state, goods_config):
        s, gc = state, goods_config
        n = max(1, len(s.public_capital))
        res = {l.good: l.reserve_price for l in s.auction_lots}
        bids = [Bid(l.good, max(1, l.quantity // n), round(l.reserve_price * self.bid, 2)) for l in s.auction_lots]
        asm = [AssemblyOrder(k, 1000) for k in gc.recipes]
        lst = [Listing(r.output_good, s.inventory.get(r.output_good, 0) + 20,
                       round(max(1.0, self.markup * _cost(r, res)), 2)) for r in gc.recipes.values()]
        return Decision(bids, asm, lst)


class Sniper(BaseAgent):
    """Bids exactly the reserve for lots of everything (wins whatever is left after others), sits on
    stock and sells at a high fixed multiple, then fire-sells at cost every `dump_every` turns."""

    def __init__(self, markup=6.0, dump_every=5, qty=30):
        self.markup, self.dump_every, self.qty = markup, dump_every, qty

    def decide(self, state, goods_config):
        s, gc = state, goods_config
        res = {l.good: l.reserve_price for l in s.auction_lots}
        bids = [Bid(l.good, self.qty, round(l.reserve_price + 0.01, 2)) for l in s.auction_lots]
        asm = [AssemblyOrder(k, 1000) for k in gc.recipes]
        dump = s.turn % self.dump_every == self.dump_every - 1
        lst = []
        for r in gc.recipes.values():
            q = s.inventory.get(r.output_good, 0) + 30
            m = 1.0 if dump else self.markup
            lst.append(Listing(r.output_good, q, round(max(1.0, m * _cost(r, res)), 2)))
        return Decision(bids, asm, lst)


# ---- winner-like archetype (added after the final: what 1st place `rnd_pricing` described) ----

class Explorer(BaseAgent):
    """Bids LOW at the start (reserve x `bid`) and raises the bid only while it misses; lists every good at two
    prices each turn (`lo` and `hi` around its price) and moves the price by which one sold: hi sold -> up,
    only lo sold -> hold/slightly down, nothing -> down. Learns customers' prices instead of guessing them."""

    def __init__(self, init=4.0, bid=1.05, bid_up=0.2, bid_down=0.05, spread=0.15, up=0.08, down=0.08, buffer=3):
        self.init, self.bid0, self.bid_up, self.bid_down = init, bid, bid_up, bid_down
        self.spread, self.up, self.down, self.buffer = spread, up, down, buffer
        self.price, self.bm, self.asked, self.n, self.na = {}, {}, {}, 0, 0
        self.me = None

    def decide(self, state, goods_config):
        s, gc = state, goods_config
        res = {l.good: l.reserve_price for l in s.auction_lots}
        if self.me is None:  # our id: the team whose public capital and inventory match ours
            m = [t for t, c in s.public_capital.items()
                 if abs(c - s.capital) < 1e-6 and s.public_inventories.get(t, {}) == s.inventory]
            self.me = m[0] if len(m) == 1 else None
        hi_sold, lo_sold, sold = {}, {}, {}
        for t in s.sales_transactions[self.n:]:
            if self.me is not None and t.seller != self.me:
                continue
            sold[t.good] = sold.get(t.good, 0) + t.quantity
            if t.price > self.price.get(t.good, 0):
                hi_sold[t.good] = hi_sold.get(t.good, 0) + t.quantity
            else:
                lo_sold[t.good] = lo_sold.get(t.good, 0) + t.quantity
        self.n = len(s.sales_transactions)
        won = {}
        for t in s.auction_transactions[self.na:]:
            if self.me is None or t.buyer == self.me:
                won[t.good] = won.get(t.good, 0) + t.quantity
        self.na = len(s.auction_transactions)
        for g, q in self.asked.items():
            if won.get(g, 0) < q:
                self.bm[g] = min(6.0, self.bm.get(g, self.bid0) * (1 + self.bid_up))
            else:
                self.bm[g] = max(1.0, self.bm.get(g, self.bid0) * (1 - self.bid_down))
        for r in gc.recipes.values():
            g, c = r.output_good, _cost(r, res)
            if g not in self.price:
                self.price[g] = self.init * c
            elif g in self.listed_goods():
                if hi_sold.get(g, 0):
                    self.price[g] *= 1 + self.up
                elif not lo_sold.get(g, 0):
                    self.price[g] *= 1 - self.down
            self.price[g] = max(self.price[g], 1.3 * c)
        want, asm = {}, []
        for n, r in gc.recipes.items():
            g = r.output_good
            k = sold.get(g, 0) + self.buffer
            asm.append(AssemblyOrder(n, max(0, k - s.inventory.get(g, 0))))
            for m, q in r.inputs.items():
                want[m] = want.get(m, 0) + q * k
        bids, self.asked = [], {}
        for m in res:
            q = want.get(m, 0) - s.inventory.get(m, 0)
            if q > 0:
                bids.append(Bid(m, q, round(res[m] * self.bm.setdefault(m, self.bid0), 2)))
                self.asked[m] = q
        lst, self._listed = [], set()
        for a in asm:
            g = gc.recipes[a.recipe_name].output_good
            q = s.inventory.get(g, 0) + a.quantity
            if q <= 0:
                continue
            self._listed.add(g)
            lo, hi = q - q // 2, q // 2
            lst.append(Listing(g, lo, round(self.price[g] * (1 - self.spread), 2)))
            if hi:
                lst.append(Listing(g, hi, round(self.price[g] * (1 + self.spread), 2)))
        return Decision(bids, asm, lst)

    def listed_goods(self):
        return getattr(self, "_listed", set())
