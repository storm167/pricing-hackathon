# DME bot v1 (R21) built 2026-11-18 15:25 from e6681a1
"""Our DME hackathon agent (submission bundle: this single file).

Every behaviour is a constructor keyword; the no-arg constructor (what the portal uses)
gets the best tested defaults. Never hard-codes good names: everything comes from goods_config.
"""

from __future__ import annotations

import math

from dme_simulator.agents.base import (
    AssemblyOrder,
    BaseAgent,
    Bid,
    Decision,
    Listing,
    Observation,
)
from dme_simulator.config import GoodsConfig

DEFAULTS = dict(
    # --- pricing ---
    init_mult=5.0,       # first price = init_mult * material cost at reserve
    up=0.12,             # sold out -> raise price by this fraction
    down=0.14,           # sold < low_frac of listed -> lower by this fraction
    low_frac=0.5,
    rprop=0.0,           # >0: on a direction flip multiply the price step by this (bracket the right price)
    step_grow=1.5,       #     same direction again: step x step_grow (max 1)
    step_min=0.1,
    patience=1,          # cut only after this many low-selling turns in a row
    crowd_patience=0,    # >0: patience used in crowd mode (thin demand -> 0 sales is often just luck)
    floor_mult=1.4,      # never list below floor_mult * unit material cost (see floor_paid)
    floor_paid=0,        # 1: floor on max(reserve, paid) material cost; 0: on current reserve (paid = sunk)
    stale_rate=0.0,      # >0: floor x (1-stale_rate)^turns_unsold, not below stale_min
    stale_min=0.3,
    split=1,             # units per listing (0 = one listing per good)
    ladder=0.0,          # spread listings over +-ladder around the price (0 = flat)
    # --- quantities ---
    init_demand=3.0,     # prior on our sales per good per turn
    demand_teams=8,      # >0: prior demand x min(1, demand_teams / n_teams) (crowded market = smaller share)
    demand_supply=0.0,   # >0: prior demand x min(1, supply_per_team / demand_supply) (overrides demand_teams)
    demand_min=0.5,
    cover=1.5,           # finished stock target = cover * demand estimate
    raw_cover=0.25,       # raw materials target = raw_cover * demand estimate (turns of production)
    ewma=0.3,
    sellout_boost=2.0,   # sold out -> demand observation = max(sold+1, sold*boost)
    # --- auction ---
    bid_init=3.0,        # bid = reserve * bid multiplier (per material, adaptive)
    bid_step=0.25,
    bid_max=8.0,
    bid_decay=0.15,      # fully filled -> lower bid multiplier by this fraction
    value_frac=0.9,      # never bid above value_frac * value of a material unit
    budget_frac=0.8,     # spend at most this share of capital per auction
    # --- crowded market (little supply per team): bid cautiously ---
    crowd_supply=1.5,    # crowded if turn-1 finished-goods-equivalents offered per team < this (0 = off)
    crowd_bid_init=3.0,  # crowd mode opening bid (R21: 1.5 -> 3, cautious opening lost the first turns)
    crowd_value_frac=0.5,
    crowd_raw_cover=0.0, # >=0: raw_cover used in crowd mode
    crowd_init_mult=7.0, # >0: init_mult used in crowd mode
    dry_turns=2,         # >0: after this many turns of bidding and winning 0 of a material,
    dry_step=0.1,        #     raise its value cap by dry_step (up to dry_max)
    dry_max=0.9,
    # --- endgame ---
    end_turn=0,          # >0: stop buying materials from this turn on
    id_by_tx=1,
    kit_crowd=1,         # 1: kit_step only in crowd mode
    kit_starved=0,       # 1: apply kit_step only to goods with an input filled < starve_fill last turn
    starve_fill=0.5,
    kit_step=1.5,        # >0: per good, buy inputs only up to (kits buildable from the scarcest input held
                         #     + kit_step * demand): don't stockpile batteries while no chips arrive          # use visible transactions to identify our team id
)


def _unit_cost(recipe, raw_price):
    return sum(raw_price.get(m, 0.0) * q for m, q in recipe.inputs.items())


class DMEAgent(BaseAgent):
    def __init__(self, **kw):
        unknown = set(kw) - set(DEFAULTS)
        if unknown:
            raise TypeError(f"unknown params {unknown}")
        self.p = {**DEFAULTS, **kw}
        self.me = None
        self.cands = None      # teams that could be us (narrowed every turn)
        self.price = {}        # good -> current reference price
        self.demand = {}       # good -> EWMA of our units sold per turn
        self.listed = {}       # good -> units listed last turn
        self.bm = {}           # raw -> bid multiplier
        self.bid_q = {}        # raw -> units bid last turn
        self.paid = {}         # raw -> EWMA unit price paid
        self.n_sales = 0
        self.n_auct = 0
        self.crowded = None
        self.step = {}         # good -> price step multiplier (shrinks when the direction flips)
        self.dir = {}          # good -> last price move (+1 up, -1 down)
        self.low = {}          # good -> consecutive turns selling < low_frac of listed
        self.stale = {}        # good -> consecutive turns listed and sold nothing
        self.dry = {}          # raw -> consecutive turns we bid and won nothing
        self.vf = {}           # raw -> current bid cap as a fraction of unit value

    # ------------------------------------------------------------------
    def _identify(self, s: Observation):
        """Find our team id: intersect, turn after turn, the teams whose public capital+inventory equal ours.
        Without a unique match, also use transactions: when only our own are visible they all name us."""
        if self.me is not None:
            return
        now = {t for t, c in s.public_capital.items()
               if abs(c - s.capital) < 1e-6 and s.public_inventories.get(t, {}) == s.inventory}
        self.cands = now if self.cands is None else (self.cands & now or now)
        names = {t.seller for t in s.sales_transactions} | {t.buyer for t in s.auction_transactions}
        if self.p["id_by_tx"] and len(names) == 1 and names <= self.cands:
            self.cands = names
        if len(self.cands) == 1:
            self.me = next(iter(self.cands))

    def _mine(self, who):
        if self.me is not None:
            return 1.0 if who == self.me else 0.0
        if self.cands and who in self.cands:
            return 1.0 / len(self.cands)
        return 0.0

    # NB: the official runner calls decide(state=..., goods_config=...) BY KEYWORD: keep these names.
    def decide(self, state: Observation, goods_config: GoodsConfig) -> Decision:
        s, gc = state, goods_config
        try:
            return self._decide(s, gc)
        except Exception:  # noqa: BLE001 - never lose a turn: fall back to selling what we hold
            out = []
            for g in gc.finished_goods:
                q = int(s.inventory.get(g, 0))
                pr = self.price.get(g, 0.0)
                if q > 0 and pr > 0 and math.isfinite(pr):
                    out.extend(Listing(g, 1, round(pr, 2)) for _ in range(q))
            return Decision(listings=out)

    def _decide(self, s: Observation, gc: GoodsConfig) -> Decision:
        p = self.p
        self._identify(s)
        recipes = {n: r for n, r in gc.recipes.items() if r.output_good in gc.finished_goods}
        by_good = {}
        for n, r in recipes.items():
            by_good.setdefault(r.output_good, n)
        lots = {l.good: l for l in s.auction_lots}
        reserve = {g: lots[g].reserve_price for g in lots}
        if self.crowded is None:
            sizes = [sum(r.inputs.values()) for r in recipes.values()] or [1]
            goods_eq = sum(l.quantity for l in s.auction_lots) / (sum(sizes) / len(sizes))
            per_team = goods_eq / max(1, len(s.public_capital))
            self.supply_pt = per_team
            self.crowded = per_team < p["crowd_supply"]
            if self.crowded:
                p = self.p = {**p, "bid_init": p["crowd_bid_init"], "value_frac": p["crowd_value_frac"],
                              "init_mult": p["crowd_init_mult"] or p["init_mult"],
                              "raw_cover": p["raw_cover"] if p["crowd_raw_cover"] < 0 else p["crowd_raw_cover"]}
        for g in gc.raw_materials:
            self.paid.setdefault(g, reserve.get(g, 1.0))
            self.bm.setdefault(g, p["bid_init"])

        # ---- learn from last turn: own sales and own auction wins ----
        sold = {}
        new_sales = s.sales_transactions[self.n_sales:]
        self.n_sales = len(s.sales_transactions)
        for t in new_sales:
            w = self._mine(t.seller)
            if w:
                sold[t.good] = sold.get(t.good, 0) + w * t.quantity
        won = {}
        new_auct = s.auction_transactions[self.n_auct:]
        self.n_auct = len(s.auction_transactions)
        for t in new_auct:
            w = self._mine(t.buyer)
            if w:
                won[t.good] = won.get(t.good, 0) + w * t.quantity
                self.paid[t.good] = 0.7 * self.paid[t.good] + 0.3 * t.price

        raw_ref = {g: max(reserve.get(g, 0.0), self.paid[g]) for g in gc.raw_materials}
        cost = {g: _unit_cost(recipes[n], raw_ref) for g, n in by_good.items()}
        # price floor: what we paid is sunk (unsold stock is worth 0 at the end) -> optionally use replacement cost
        fref = raw_ref if p["floor_paid"] else {g: reserve.get(g, raw_ref[g]) for g in gc.raw_materials}
        fcost = {g: _unit_cost(recipes[n], fref) for g, n in by_good.items()}

        for g in by_good:
            if g not in self.price:
                self.price[g] = max(1.0, p["init_mult"] * _unit_cost(recipes[by_good[g]], reserve))
                n = max(1, len(s.public_capital))
                scale = min(1.0, p["demand_teams"] / n) if p["demand_teams"] > 0 else 1.0
                if p["demand_supply"] > 0:  # turn-1 goods-equivalents of supply per team, vs a reference
                    scale = min(1.0, self.supply_pt / p["demand_supply"])
                self.demand[g] = max(p["demand_min"], p["init_demand"] * scale)
            q = sold.get(g, 0)
            # listings are capped by real stock: what was really on offer = leftover + sold
            L = min(self.listed.get(g, 0), s.inventory.get(g, 0) + q)
            if L > 0:
                self.stale[g] = self.stale.get(g, 0) + 1 if q == 0 else 0
                st = self.step.get(g, 1.0)
                if q >= L:
                    if p["rprop"]:
                        st = max(p["step_min"], st * p["rprop"]) if self.dir.get(g) == -1 else min(1.0, st * p["step_grow"])
                    self.dir[g] = 1
                    self.price[g] *= 1 + p["up"] * st
                elif q < p["low_frac"] * L:
                    self.low[g] = self.low.get(g, 0) + 1
                    pat = p["crowd_patience"] if self.crowded and p["crowd_patience"] else p["patience"]
                    if self.low[g] >= pat:
                        if p["rprop"]:
                            st = max(p["step_min"], st * p["rprop"]) if self.dir.get(g) == 1 else min(1.0, st * p["step_grow"])
                        self.dir[g] = -1
                        self.price[g] *= 1 - p["down"] * st
                self.step[g] = st
                if q >= p["low_frac"] * L:
                    self.low[g] = 0
                obs = q if q < L else max(q + 1, q * p["sellout_boost"])  # sold out: true demand is higher
                self.demand[g] = (1 - p["ewma"]) * self.demand[g] + p["ewma"] * obs
            if p["stale_rate"] > 0:  # unsold for k turns -> floor shrinks (sunk stock is worth 0 at the end)
                fcost[g] *= max(p["stale_min"], (1 - p["stale_rate"]) ** self.stale.get(g, 0))
            self.price[g] = max(self.price[g], p["floor_mult"] * fcost[g])

        starved = set()
        for g, q in self.bid_q.items():
            if q <= 0:
                continue
            fill = won.get(g, 0) / q
            if fill < p["starve_fill"]:
                starved.add(g)
            self.dry[g] = self.dry.get(g, 0) + 1 if won.get(g, 0) == 0 else 0
            if p["dry_turns"] and self.dry[g] >= p["dry_turns"]:
                self.vf[g] = min(max(p["dry_max"], p["value_frac"]), self.vf.get(g, p["value_frac"]) + p["dry_step"])
            if fill < 0.9:
                self.bm[g] = min(p["bid_max"], self.bm[g] * (1 + p["bid_step"]))
            else:
                self.bm[g] = max(1.0, self.bm[g] * (1 - p["bid_decay"]))

        # ---- production plan (priority: margin per unit) ----
        inv = dict(s.inventory)
        order = sorted(by_good, key=lambda g: -(self.price[g] - cost[g]))
        target = {g: math.ceil(p["cover"] * self.demand[g]) for g in by_good}
        assembly = []
        raw_need = {g: 0 for g in gc.raw_materials}
        for g in order:
            want = max(0, target[g] - inv.get(g, 0))
            if want:
                assembly.append(AssemblyOrder(by_good[g], want))
            future = want + math.ceil(p["raw_cover"] * self.demand[g])
            ins = recipes[by_good[g]].inputs
            if p["kit_step"] > 0 and (self.crowded or not p["kit_crowd"]) and (
                    not p["kit_starved"] or any(m in starved for m in ins)):
                kits = min(inv.get(m, 0) // q for m, q in ins.items() if q > 0)
                future = min(future, kits + math.ceil(p["kit_step"] * self.demand[g]))
            for m, q in recipes[by_good[g]].inputs.items():
                raw_need[m] = raw_need.get(m, 0) + q * future

        # ---- bids ----
        bids = []
        self.bid_q = {}
        stop = p["end_turn"] and s.turn >= p["end_turn"]
        value = {}
        for g, n in by_good.items():
            r = recipes[n]
            units = sum(r.inputs.values())
            for m in r.inputs:
                value[m] = max(value.get(m, 0.0), self.price[g] / units)
        budget = p["budget_frac"] * s.capital
        plan = []
        for m in gc.raw_materials:
            if stop or m not in lots:
                continue
            q = min(lots[m].quantity, max(0, raw_need.get(m, 0) - inv.get(m, 0)))
            if q <= 0:
                continue
            price = reserve[m] * self.bm[m]
            price = min(price, self.vf.get(m, p["value_frac"]) * value.get(m, 0.0))
            if price < reserve[m]:
                continue
            plan.append([m, q, price])
        spend = sum(q * pr for _, q, pr in plan)
        scale = min(1.0, budget / spend) if spend > 0 else 1.0
        for m, q, pr in plan:
            q = int(q * scale)
            if q > 0:
                bids.append(Bid(m, q, round(pr, 4)))
                self.bid_q[m] = q

        # ---- listings ----
        # list everything we will hold after production (engine caps by actual stock)
        listings = []
        self.listed = {}
        for g in by_good:
            planned = next((a.quantity for a in assembly if a.recipe_name == by_good[g]), 0)
            qty = inv.get(g, 0) + planned
            if qty <= 0:
                continue
            listings.extend(self._listings(g, qty, self.price[g], fcost[g]))
            self.listed[g] = qty
        return Decision(bids=bids, assembly=assembly, listings=listings)

    def _listings(self, g, qty, price, cost):
        p = self.p
        floor = p["floor_mult"] * cost
        size = p["split"] if p["split"] > 0 else qty
        chunks = []
        left = qty
        while left > 0:
            c = min(size, left)
            chunks.append(c)
            left -= c
        out = []
        k = len(chunks)
        for i, c in enumerate(chunks):
            if p["ladder"] > 0 and k > 1:
                f = 1 - p["ladder"] + 2 * p["ladder"] * i / (k - 1)
            else:
                f = 1.0
            out.append(Listing(g, c, round(max(floor, price * f), 2)))
        return out
