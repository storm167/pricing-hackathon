# DME bot v21 (mista = v20 bids, no ladder, resid 0.3, cover 2 -> 6 between turns 20 and 45) built 2026-11-24 from 876432f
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
    early_turns=0,       # >0: during the first early_turns turns use early_down / early_up (opening price discovery)
    early_down=0.14,
    early_up=0.12,
    early_cover=0.0,     # >0: finished-stock cover ramps linearly from early_cover (turn 1) to cover (turn early_cover_turns)
    early_cover_turns=10,
    patience=1,          # cut only after this many low-selling turns in a row
    crowd_patience=0,    # >0: patience used in crowd mode (thin demand -> 0 sales is often just luck)
    floor_mult=3.0,      # never list below floor_mult * unit material cost (see floor_paid)
    floor_paid=0,        # 1: floor on max(reserve, paid) material cost; 0: on current reserve (paid = sunk)
    stale_rate=0.1,      # >0: floor x (1-stale_rate)^turns_unsold, not below stale_min
    stale_min=0.47,
    split=1,             # units per listing (0 = one listing per good)
    ladder=0.0,          # spread listings over +-ladder around the price (0 = flat)
    prop_k=0.0,          # >0: partial sell-through moves price by prop_k*(sold/listed - prop_target) (no dead zone)
    prop_target=0.75,
    excess_cut=0.0,      # >0: when cutting, cut x (1 + excess_cut*(stock/target - 1)) if overstocked (cap 2x)
    ceil_gap=0.1,        # >0: remember the price of a turn that sold < low_frac (a WTP ceiling); a later raise
    ceil_decay=0.02,     #     stops at ceiling*(1-ceil_gap); the ceiling drifts up ceil_decay per turn (re-probe)
    rank_by=3,           # production priority: 0 margin per good, 1 margin per input unit, 2 margin/cost, 3 per scarce input
    # --- quantities ---
    init_demand=3.0,     # prior on our sales per good per turn
    demand_teams=8,      # >0: prior demand x min(1, demand_teams / n_teams) (crowded market = smaller share)
    demand_supply=0.0,   # >0: prior demand x min(1, supply_per_team / demand_supply) (overrides demand_teams)
    demand_min=0.5,
    demand_up=0.0,       # >0: big market (turn-1 goods-equivalents of supply per team and product > demand_up): prior
                         #     demand = supply per team and product x demand_share instead of the fixed small prior
    demand_share=0.5,
    alone_mult=1.0,      # >1: raise prices x this faster when rivals' public stock of the good < alone_frac x ours
    alone_frac=0.5,
    rich_k=3.0,          # >0: cover x min(rich_max, (capital / starting capital) ** rich_k), never below 1x
    rich_max=8.0,
    max_listings=2500,   # cap on Listing objects per turn (units are chunked above it)
    cover=2.0,           # finished stock target = cover * demand estimate
    late_cover=6.0,      # >cover: long games: cover grows from `cover` (turn late_from) to late_cover (turn late_to),
    late_from=20,        #     because stock has time to sell and more 1-unit listings = more customers
    late_to=45,
    late_cap=0.0,        #     only while capital >= late_cap x starting capital (0 = always)
    raw_cover=0.25,       # raw materials target = raw_cover * demand estimate (turns of production)
    ewma=0.3,
    sellout_boost=2.0,   # sold out -> demand observation = max(sold+1, sold*boost)
    # --- auction ---
    bid_init=1.2,        # bid = reserve * bid multiplier (per material, adaptive). v21: 5.0 as in v13 (v20: 1.2, loses long games)
    bid_step=0.4,        # missed -> raise the bid multiplier 25% (v20: 0.4)
    bid_max=8.0,
    bid_decay=0.15,      # fully filled -> lower bid multiplier by this fraction
    value_frac=0.9,      # never bid above value_frac * value of a material unit
    risk_frac=0.5,       # >0: total material spend <= risk_frac * starting cash + total sales revenue
    nosale_mult=1.0,     # >1: price cuts x this for a good that has never sold yet (find the price faster)
    presale_frac=0.0,    # >0: until our first sale, total spend <= presale_frac * starting cash (min presale_kits kits)
    presale_kits=4,
    tier_open=0,         # 1: opening price multiple by cost tier (cheap ~5x, dear ~10.6x crowd / ~16x normal)
    cash_floor=0.0,      # >0 (crowd mode): spend at most capital - cash_floor x starting cash (villard0 idea)
    risk_kits=10,        #     risk budget is at least this many of the cheapest product's kits (at reserve)
    value_real=0,        # 1: material value from realized sale prices (min with asking price)
    budget_frac=0.8,     # spend at most this share of capital per auction
    # --- crowded market (little supply per team): bid cautiously ---
    crowd_supply=2.0,    # crowded if turn-1 finished-goods-equivalents offered per team < this (0 = off)
    crowd_bid_init=3.0,  # crowd mode opening bid (R21: 1.5 -> 3, cautious opening lost the first turns)
    crowd_value_frac=0.5,
    crowd_raw_cover=0.0, # >=0: raw_cover used in crowd mode
    crowd_init_mult=8.0, # >0: init_mult used in crowd mode
    scarce_supply=0.3,   # >0: if turn-1 supply per team < this (goods-equivalents), use scarce_down / scarce_init_mult
    scarce_down=0.10,
    scarce_init_mult=9.0,
    scarce_risk=-1.0,    # >=0: risk_frac used in scarce mode (Riccardo v11)
    scarce_kit=0.5,     # >=0: kit_step used in scarce mode (v11: 0.5)
    scarce_vf=0.0,       # >0: value_frac (and dry_max) used in scarce mode
    scarce_bid_init=0.0, # >0: opening bid multiplier in scarce mode
    scarce_ceil=0,       # 0: no price-ceiling memory in scarce mode (prices must keep climbing there)
    crowd_floor_paid=-1, # >=0: floor_paid used in crowd mode (1 = never sell below what we paid x floor_mult)
    crowd_floor_mult=0.0, # >0: floor_mult used in crowd mode
    crowd_dry_max=0.0,   # >0: dry_max used in crowd mode
    crowd_bid_max=0.0,   # >0: bid_max used in crowd mode
    crowd_down=0.0,      # >0: down used in crowd mode
    crowd_cover=0.0,     # >0: cover used in crowd mode
    guard=0,             # 1: capital guard (2: also outside crowd mode): cash < guard_frac x starting cash and we
    guard_frac=1.0,      #    hold >= guard_stock x demand finished units -> no bids (sell what we have first)
    guard_stock=1.0,
    dry_turns=2,         # >0: after this many turns of bidding and winning 0 of a material,
    dry_step=0.1,        #     raise its value cap by dry_step (up to dry_max)
    dry_max=0.9,
    probe_frac=0.3,      # >0: bid this share of a material's quantity at a lower "probe" price (pay-your-bid:
    probe_gap=0.45,      #     probe price = top price x (1 - probe_gap)); probe fully filled -> clearing price is
    probe_extra=1,       #     below it, so jump the multiplier down to the probe level. 1: probe qty is extra
    probe_hold=0,        # 1: top filled but probe not -> clearing is between: hold the multiplier (no decay)
    # --- endgame ---
    end_turn=0,          # >0: stop buying materials from this turn on
    id_by_tx=1,
    kit_crowd=1,         # 1: kit_step only in crowd mode
    kit_starved=0,       # 1: apply kit_step only to goods with an input filled < starve_fill last turn
    starve_fill=0.5,
    kit_step=1.5,        # >0: per good, buy inputs only up to (kits buildable from the scarcest input held
                         #     + kit_step * demand): don't stockpile batteries while no chips arrive
    val_prop=0.0,        # >0: blend reserve-cost share into material valuation (fixes DISPLAY cap in crowd mode)
    stale_freeze=0,      # >0: if a good sold 0 for >= stale_freeze turns and we hold >=1 unit, freeze its target
    asm_extra=2,         # 1: assemble extra kits in raw inv; 2: only for non-stale goods without stealing needed inputs
    lot_decay=0.0,       # >0: faster bid decay when lot quantity >> turn-1 lot (undersubscribed supplier)
    lot_mult=1.35,       # lot_decay triggers when lot.quantity > lot_mult * turn-1 lot
    lot_floor=1.05,      # floor multiplier for lot_decay (unless lot > 2.2x turn-1 lot)
    hi_decay=0.0,        # >0: faster bid decay when bm > hi_thresh (quickly come down from 3x opening bid)
    hi_thresh=1.8,       # threshold above which hi_decay applies
    res_drop=0.92,       # >0: if reserve_price < res_drop * turn-1 reserve, supplier has unsold stock -> decay bm by 0.35 to 1.05
    rank_rival=0.0,      # >0: discount production priority by (1 + rank_rival * rival_stock[g])
    mkt_stale=0,         # 1: when we sell 0 and no rival gained cash last turn, cut & decay floor faster
    unproven_cap=4,      # 4: on turn>=2 (non-scarce), cap target[g] at 1 until good g makes its first sale
    # --- v20: learn customers' prices by experiment (what the hackathon winners did) ---
    lad_k=0,             # >1: learning price ladder: spread units over lad_k price rungs (centre, +1, -1, +2, ...
    lad_w=0.15,          #     steps of lad_w), track each rung's sell rate (EWMA lad_ewma) and move the price
    lad_lr=1.0,          #     towards the rung with the best expected margin per listed unit (step ^ lad_lr).
    lad_ewma=0.5,        #     Replaces the up/down rule; floor rules still apply.
    lad_min=2,           #     only ladder a good when we list at least this many units (else plain price)
    lad_turns=0,         #     >0: experiment only during the first lad_turns turns, then the plain up/down rule
    lad_crowd=0,         #     0: no ladder in crowd mode (price wars: the high rung loses logit share)
    lad_cut=1,           #     1: centre rung best but total sell-through < low_frac -> cut by `down` (crowd discipline)
    # --- phase 2 (24 Nov): no more frozen games ---
    resid=0.3,           # >0: a starved material (fill < starve_fill) may be bid up to resid x its residual value
                         #     (product price - what the other inputs cost), not only its equal share of the price
    resid_bmax=60.0,     #     bid multiplier limit for such a material (instead of bid_max)
    dead_frac=0.0,       # >0: if at most this share of rivals gained cash last turn, customers are away (low season):
    dead_demand=1,       #     keep prices and (1) the demand estimate instead of cutting them
    dead_lag=3,          #     only within this many turns after the last turn with a lively market (0 = no limit)
    lad_up=1,            #     1: rungs only at and above the price (0, +1, +2 ...): never sell below the price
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
        self.probe = {}        # raw -> (units, price) of last turn's probe bid
        self.paid = {}         # raw -> EWMA unit price paid
        self.start_cap = None  # capital at our first turn
        self.revenue = 0.0     # total own sales revenue
        self.spent = 0.0       # total own material spending
        self.realized = {}     # good -> EWMA of our realized sale prices
        self.n_sales = 0
        self.n_auct = 0
        self.crowded = None
        self.scarce = False
        self.step = {}         # good -> price step multiplier (shrinks when the direction flips)
        self.dir = {}          # good -> last price move (+1 up, -1 down)
        self.low = {}          # good -> consecutive turns selling < low_frac of listed
        self.stale = {}        # good -> consecutive turns listed and sold nothing
        self.dry = {}          # raw -> consecutive turns we bid and won nothing
        self.ceil = {}         # good -> price that last sold < low_frac (decays upwards)
        self.vf = {}           # raw -> current bid cap as a fraction of unit value
        self.cash0 = None      # capital at our first decision
        self.lot1 = {}         # raw -> turn-1 lot quantity
        self.res1 = {}         # raw -> turn-1 reserve price
        self.sellers = set()   # rivals that ever gained cash in a turn
        self.quiet_n = 0       # consecutive low-season turns
        self.prev_cap = {}     # team -> capital last turn
        self.rungs = {}        # good -> {rung offset: [price, units listed]} of last turn's ladder
        self.rate = {}         # good -> {rung offset: EWMA sell rate}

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
        self.turn = s.turn
        self._identify(s)
        if self.start_cap is None:
            self.start_cap = s.capital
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
                for k in ("floor_paid", "floor_mult", "dry_max", "bid_max", "down", "cover"):
                    if p["crowd_" + k] > 0 or (k == "floor_paid" and p["crowd_" + k] >= 0):
                        p[k] = p["crowd_" + k]
            if p["scarce_supply"] > 0 and per_team < p["scarce_supply"]:
                # very little material per team: few products exist, so price high and cut slowly
                self.scarce = True
                p = self.p = {**p, "down": p["scarce_down"], "init_mult": p["scarce_init_mult"],
                              "ceil_gap": p["ceil_gap"] if p["scarce_ceil"] else 0.0}
                if p["scarce_risk"] >= 0:
                    p["risk_frac"] = p["scarce_risk"]
                if p["scarce_kit"] >= 0:
                    p["kit_step"] = p["scarce_kit"]
                if p["scarce_vf"] > 0:
                    p["value_frac"] = p["dry_max"] = p["scarce_vf"]
                if p["scarce_bid_init"] > 0:
                    p["bid_init"] = p["scarce_bid_init"]
        for g in gc.raw_materials:
            self.paid.setdefault(g, reserve.get(g, 1.0))
            self.bm.setdefault(g, p["bid_init"])
            if g in lots:
                self.lot1.setdefault(g, lots[g].quantity)
                self.res1.setdefault(g, lots[g].reserve_price)
        mkt_dead = bool(self.prev_cap) and not any(
            c > self.prev_cap.get(t, c) + 1e-6 for t, c in s.public_capital.items() if t != self.me
        )
        # low season: hardly any rival that ever traded earned money last turn (bots that never move don't count)
        gain = {t for t, c in s.public_capital.items() if c > self.prev_cap.get(t, c) + 1e-6 and t != self.me}
        self.sellers |= gain
        quiet = p["dead_frac"] > 0 and len(self.sellers) >= 2 and len(gain) <= p["dead_frac"] * len(self.sellers)
        self.quiet_n = self.quiet_n + 1 if quiet else 0
        if p["dead_lag"] and self.quiet_n > p["dead_lag"]:
            quiet = False
        self.prev_cap = dict(s.public_capital)

        # ---- learn from last turn: own sales and own auction wins ----
        sold = {}
        sold_px = {}           # good -> [(price, units)] of our own sales last turn
        new_sales = s.sales_transactions[self.n_sales:]
        self.n_sales = len(s.sales_transactions)
        for t in new_sales:
            w = self._mine(t.seller)
            if w:
                sold[t.good] = sold.get(t.good, 0) + w * t.quantity
                sold_px.setdefault(t.good, []).append((t.price, w * t.quantity))
                self.revenue += w * t.quantity * t.price
                r = self.realized.get(t.good)
                self.realized[t.good] = t.price if r is None else 0.7 * r + 0.3 * t.price
        won = {}
        won_probe = {}
        new_auct = s.auction_transactions[self.n_auct:]
        self.n_auct = len(s.auction_transactions)
        for t in new_auct:
            w = self._mine(t.buyer)
            if w:
                won[t.good] = won.get(t.good, 0) + w * t.quantity
                self.spent += w * t.quantity * t.price
                pb = self.probe.get(t.good)
                if pb and t.price <= pb[1] + 1e-6:
                    won_probe[t.good] = won_probe.get(t.good, 0) + w * t.quantity
                self.paid[t.good] = 0.7 * self.paid[t.good] + 0.3 * t.price

        raw_ref = {g: max(reserve.get(g, 0.0), self.paid[g]) for g in gc.raw_materials}
        cost = {g: _unit_cost(recipes[n], raw_ref) for g, n in by_good.items()}
        # price floor: what we paid is sunk (unsold stock is worth 0 at the end) -> optionally use replacement cost
        fref = raw_ref if p["floor_paid"] else {g: reserve.get(g, raw_ref[g]) for g in gc.raw_materials}
        fcost = {g: _unit_cost(recipes[n], fref) for g, n in by_good.items()}

        rival_stock = {}
        if p["alone_mult"] > 1:
            for t, invt in s.public_inventories.items():
                if t == self.me or (self.me is None and self.cands and t in self.cands):
                    continue
                for g in by_good:
                    rival_stock[g] = rival_stock.get(g, 0) + invt.get(g, 0)
        for g in by_good:
            if g not in self.price:
                im = p["init_mult"]
                if p["tier_open"]:  # ProfezIA idea: dearer goods open at a higher multiple of material cost
                    cs = sorted(_unit_cost(recipes[by_good[x]], reserve) for x in by_good)
                    c0 = _unit_cost(recipes[by_good[g]], reserve)
                    r = cs.index(c0) / max(1, len(cs) - 1)
                    im = (5.0 + 5.6 * r ** 1.15) if self.crowded else (5.3 + 10.6 * r ** 1.2)
                self.price[g] = max(1.0, im * _unit_cost(recipes[by_good[g]], reserve))
                n = max(1, len(s.public_capital))
                scale = min(1.0, p["demand_teams"] / n) if p["demand_teams"] > 0 else 1.0
                if p["demand_supply"] > 0:  # turn-1 goods-equivalents of supply per team, vs a reference
                    scale = min(1.0, self.supply_pt / p["demand_supply"])
                self.demand[g] = max(p["demand_min"], p["init_demand"] * scale)
                if p["demand_up"] > 0 and self.supply_pt / len(by_good) > p["demand_up"]:
                    self.demand[g] = max(self.demand[g], p["demand_share"] * self.supply_pt / len(by_good))
            if g in self.ceil:
                self.ceil[g] *= 1 + p["ceil_decay"]
            q = sold.get(g, 0)
            # listings are capped by real stock: what was really on offer = leftover + sold
            L = min(self.listed.get(g, 0), s.inventory.get(g, 0) + q)
            if L > 0 and quiet and q < p["low_frac"] * L:
                if not p["dead_demand"]:
                    self.demand[g] = (1 - p["ewma"]) * self.demand[g] + p["ewma"] * q
            elif L > 0:
                dead_step = 2 if (p["mkt_stale"] and q == 0 and mkt_dead) else 1
                self.stale[g] = self.stale.get(g, 0) + dead_step if q == 0 else 0
                st = self.step.get(g, 1.0)
                early = p["early_turns"] and s.turn <= p["early_turns"]
                lad = p["lad_k"] > 1 and g in self.rungs
                if lad:
                    self._lad_update(g, sold_px.get(g, []), L, cost[g], q)
                elif q >= L:
                    if p["rprop"]:
                        st = max(p["step_min"], st * p["rprop"]) if self.dir.get(g) == -1 else min(1.0, st * p["step_grow"])
                    self.dir[g] = 1
                    upr = (p["early_up"] if early else p["up"]) * st
                    if p["alone_mult"] > 1 and rival_stock.get(g, 0) < p["alone_frac"] * max(1, s.inventory.get(g, 0) + q):
                        upr *= p["alone_mult"]  # rivals hold almost none of this good: we are (nearly) the only seller
                    newp = self.price[g] * (1 + upr)
                    c = self.ceil.get(g)
                    if p["ceil_gap"] > 0 and c is not None:
                        newp = min(newp, max(self.price[g], c * (1 - p["ceil_gap"])))
                    self.price[g] = newp
                elif p["prop_k"] > 0:
                    self.price[g] *= max(1 - 2 * p["down"], 1 + p["prop_k"] * (q / L - p["prop_target"]))
                elif q < p["low_frac"] * L:
                    self.low[g] = self.low.get(g, 0) + 1
                    if p["ceil_gap"] > 0:
                        self.ceil[g] = self.price[g]
                    pat = p["crowd_patience"] if self.crowded and p["crowd_patience"] else p["patience"]
                    if self.low[g] >= pat:
                        if p["rprop"]:
                            st = max(p["step_min"], st * p["rprop"]) if self.dir.get(g) == 1 else min(1.0, st * p["step_grow"])
                        self.dir[g] = -1
                        d = (p["early_down"] if early else p["down"]) * st
                        if p["nosale_mult"] > 1 and g not in self.realized:  # never sold: still above every customer
                            d *= p["nosale_mult"]
                        if p["mkt_stale"] and q == 0 and mkt_dead:
                            d *= 1.4
                        if p["excess_cut"] > 0:
                            tgt = max(1.0, p["cover"] * self.demand[g])
                            over = s.inventory.get(g, 0) / tgt - 1
                            d *= min(2.0, max(1.0, 1 + p["excess_cut"] * over))
                        self.price[g] *= 1 - min(0.5, d)
                self.step[g] = st
                if q >= p["low_frac"] * L:
                    self.low[g] = 0
                if lad and q >= p["low_frac"] * L:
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
            pq = self.probe.get(g, (0, 0.0))[0]
            fill = (won.get(g, 0) - won_probe.get(g, 0)) / max(1, q - pq) if pq else won.get(g, 0) / q
            if fill < p["starve_fill"]:
                starved.add(g)
            self.dry[g] = self.dry.get(g, 0) + 1 if won.get(g, 0) == 0 else 0
            if p["dry_turns"] and self.dry[g] >= p["dry_turns"]:
                self.vf[g] = min(max(p["dry_max"], p["value_frac"]), self.vf.get(g, p["value_frac"]) + p["dry_step"])
            if fill < 0.9:
                lim = p["resid_bmax"] if p["resid"] > 0 and fill < p["starve_fill"] else p["bid_max"]
                self.bm[g] = max(self.bm[g], min(lim, self.bm[g] * (1 + p["bid_step"])))
            elif pq and won_probe.get(g, 0) >= 0.9 * pq:
                self.bm[g] = max(1.0, self.bm[g] * (1 - p["probe_gap"]))
            elif pq and p["probe_hold"]:
                pass
            elif p["res_drop"] > 0 and g in lots and lots[g].reserve_price < p["res_drop"] * self.res1.get(g, lots[g].reserve_price):
                self.bm[g] = max(1.05, self.bm[g] * (1 - 0.35))
            elif p["lot_decay"] > 0 and g in lots and lots[g].quantity > p["lot_mult"] * self.lot1.get(g, lots[g].quantity):
                fl = 1.05 if lots[g].quantity > 2.2 * self.lot1.get(g, lots[g].quantity) else p["lot_floor"]
                self.bm[g] = max(fl if self.bm[g] >= fl else 1.0, self.bm[g] * (1 - p["lot_decay"]))
            elif p["hi_decay"] > 0 and self.bm[g] > p["hi_thresh"]:
                self.bm[g] = max(p["hi_thresh"], self.bm[g] * (1 - p["hi_decay"]))
            else:
                self.bm[g] = max(1.0, self.bm[g] * (1 - p["bid_decay"]))

        # ---- production plan (priority: margin per unit) ----
        inv = dict(s.inventory)
        rival_stock = {
            g: sum(iv.get(g, 0) for t, iv in s.public_inventories.items() if t != self.me)
            for g in by_good
        }
        if p["rank_by"] == 2:  # return on material cost
            order = sorted(by_good, key=lambda g: -(self.price[g] - cost[g]) / max(1e-6, cost[g]))
        elif p["rank_by"] == 3:  # margin per unit of the scarcest held input (raw stock vs need)
            def per_bottleneck(g):
                ins = recipes[by_good[g]].inputs
                w = sum(q * 1.0 / max(1, inv.get(m, 0)) for m, q in ins.items())
                return -(self.price[g] - cost[g]) / max(1e-6, w)
            order = sorted(by_good, key=per_bottleneck)
        elif p["rank_by"] == 1:
            order = sorted(by_good, key=lambda g: -(self.price[g] - cost[g])
                           / max(1, sum(recipes[by_good[g]].inputs.values())))
        else:
            order = sorted(
                by_good,
                key=lambda g: -(self.price[g] - cost[g]) / (1.0 + p["rank_rival"] * rival_stock.get(g, 0)),
            )
        cov = p["cover"]
        if p["late_cover"] > cov and s.turn > p["late_from"] and s.capital >= p["late_cap"] * self.start_cap:
            cov += (p["late_cover"] - cov) * min(1.0, (s.turn - p["late_from"]) / max(1, p["late_to"] - p["late_from"]))
        if p["rich_k"] > 0 and self.start_cap:  # richer than at the start -> hold more stock (more listings = more share)
            cov *= min(p["rich_max"], max(1.0, (s.capital / self.start_cap) ** p["rich_k"]))
        if p["early_cover"] > 0:
            f = min(1.0, max(0, s.turn - 1) / max(1, p["early_cover_turns"] - 1))
            cov = p["early_cover"] + (p["cover"] - p["early_cover"]) * f
        target = {g: math.ceil(cov * self.demand[g]) for g in by_good}
        if p["unproven_cap"] > 0 and (self.crowded or p["unproven_cap"] != 2):
            top2 = set(order[:2])
            for g in by_good:
                if p["unproven_cap"] == 4:
                    unproven = s.turn >= 2 and not self.scarce and g not in self.realized
                elif p["unproven_cap"] == 5:
                    unproven = not self.scarce and g not in self.realized and (s.turn >= 2 or (self.crowded and g not in top2))
                elif p["unproven_cap"] == 3:
                    unproven = g not in self.realized
                else:
                    unproven = g not in self.realized or self.stale.get(g, 0) >= 1
                if unproven:
                    target[g] = min(target[g], 1)
        if p["stale_freeze"] > 0:
            for g in by_good:
                if self.stale.get(g, 0) >= p["stale_freeze"] and inv.get(g, 0) >= 1:
                    target[g] = min(target[g], inv.get(g, 0))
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
        if p["asm_extra"]:
            sim_inv = dict(inv)
            for a in assembly:
                ins = recipes[a.recipe_name].inputs
                if p["asm_extra"] >= 2:
                    # Reserve raw inputs for primary want even if one complementary input arrives in Phase 1
                    for m, q in ins.items():
                        sim_inv[m] = max(0, sim_inv.get(m, 0) - a.quantity * q)
                else:
                    built = min(a.quantity, min(sim_inv.get(m, 0) // q for m, q in ins.items() if q > 0))
                    for m, q in ins.items():
                        sim_inv[m] = sim_inv.get(m, 0) - built * q
            for g in order:
                if p["asm_extra"] >= 2 and self.stale.get(g, 0) > 0:
                    continue
                ins = recipes[by_good[g]].inputs
                extra = min(sim_inv.get(m, 0) // q for m, q in ins.items() if q > 0)
                if extra > 0:
                    assembly.append(AssemblyOrder(by_good[g], extra))
                    for m, q in ins.items():
                        sim_inv[m] = sim_inv.get(m, 0) - extra * q

        # ---- bids ----
        bids = []
        self.bid_q = {}
        stop = p["end_turn"] and s.turn >= p["end_turn"]
        if self.cash0 is None:
            self.cash0 = s.capital
        if p["guard"] and (self.crowded or p["guard"] >= 2) and s.capital < p["guard_frac"] * self.cash0:
            held = sum(inv.get(g, 0) for g in by_good)
            if held > 0 and held >= p["guard_stock"] * sum(self.demand.values()):
                stop = True
        value = {}
        resid = {}
        for g, n in by_good.items():
            r = recipes[n]
            units = sum(r.inputs.values())
            rcost = _unit_cost(r, reserve)
            for m, q_in in r.inputs.items():
                ref = self.price[g]
                if p["value_real"] and g in self.realized:  # what it really sells for, not our asking guess
                    ref = min(ref, self.realized[g])
                uval = ref / units
                if p["val_prop"] > 0 and rcost > 0:
                    pval = ref * (reserve.get(m, 0.0) / rcost)
                    uval = (1 - p["val_prop"]) * uval + p["val_prop"] * pval
                value[m] = max(value.get(m, 0.0), uval)
                if p["resid"] > 0 and m in starved:
                    rest = sum(k * max(reserve.get(o, 0.0), self.paid[o]) for o, k in r.inputs.items() if o != m)
                    resid[m] = max(resid.get(m, 0.0), p["resid"] * (ref - rest) / q_in)
        budget = p["budget_frac"] * s.capital
        if p["risk_frac"] > 0:  # spend at most our sales revenue + a fixed risk budget: caps the worst-case loss
            kit = min((_unit_cost(recipes[n], reserve) for n in by_good.values()), default=0.0)
            risk = max(p["risk_frac"] * self.start_cap, p["risk_kits"] * kit)
            if p["presale_frac"] > 0 and self.revenue <= 0:  # no sale yet: demand unproven, spend little
                risk = min(risk, max(p["presale_frac"] * self.start_cap, p["presale_kits"] * kit))
            budget = min(budget, risk + self.revenue - self.spent)
        if p["cash_floor"] > 0 and self.crowded and self.start_cap:  # crowd: never let cash drop below floor x start
            budget = min(budget, s.capital - p["cash_floor"] * self.start_cap)
        plan = []
        for m in gc.raw_materials:
            if stop or m not in lots:
                continue
            q = min(lots[m].quantity, max(0, raw_need.get(m, 0) - inv.get(m, 0)))
            if q <= 0:
                continue
            price = reserve[m] * self.bm[m]
            price = min(price, max(self.vf.get(m, p["value_frac"]) * value.get(m, 0.0), resid.get(m, 0.0)))
            if price < reserve[m]:
                continue
            plan.append([m, q, price])
        spend = sum(q * pr for _, q, pr in plan)
        scale = min(1.0, budget / spend) if spend > 0 else 1.0
        self.probe = {}
        for m, q, pr in plan:
            q = int(q * scale)
            if q <= 0:
                continue
            pq, ppr = 0, 0.0
            if p["probe_frac"] > 0:
                ppr = round(max(reserve[m], pr * (1 - p["probe_gap"])), 4)
                if ppr < round(pr, 4):
                    pq = max(1, int(round(q * p["probe_frac"])))
                    if not p["probe_extra"]:
                        pq = min(pq, q - 1)
            top = q if p["probe_extra"] else q - pq
            if top > 0:
                bids.append(Bid(m, top, round(pr, 4)))
            if pq > 0:
                bids.append(Bid(m, pq, ppr))
                self.probe[m] = (pq, ppr)
            self.bid_q[m] = top + pq

        # ---- listings ----
        # list everything we will hold after production (engine caps by actual stock)
        listings = []
        self.listed = {}
        qtys = {}
        for g in by_good:
            planned = sum(a.quantity for a in assembly if a.recipe_name == by_good[g])
            qty = inv.get(g, 0) + planned
            if qty > 0:
                qtys[g] = qty
        # safety: cap the number of Listing objects (timing / payload); above it, list units in chunks
        chunk = max(1, math.ceil(sum(qtys.values()) / p["max_listings"])) if p["max_listings"] > 0 else 1
        self.rungs = {}
        for g, qty in qtys.items():
            listings.extend(self._listings(g, qty, self.price[g], fcost[g], chunk))
            self.listed[g] = qty
        return Decision(bids=bids, assembly=assembly, listings=listings)

    def _lad_update(self, g, sales, L, c, q):
        """Learning ladder: which price rung sold? Move the price to the best expected margin per listed unit."""
        p = self.p
        rung = self.rungs[g]
        listed = sum(u for _, u in rung.values()) or 1
        f = min(1.0, L / listed)  # listings above real stock never existed (engine caps by stock)
        got = {o: 0.0 for o in rung}
        for pr, u in sales:
            o = min(rung, key=lambda x: abs(rung[x][0] - pr))
            got[o] += u
        rate = self.rate.setdefault(g, {})
        a = p["lad_ewma"]
        for o, (pr, u) in rung.items():
            obs = min(1.0, got[o] / max(1e-9, u * f))
            rate[o] = obs if o not in rate else (1 - a) * rate[o] + a * obs
        if q <= 0 and max(rate.values(), default=0.0) <= 0.05:
            self.price[g] *= 1 - p["down"]  # nothing sells at any rung: plain cut
            return
        if q >= L:  # every rung sold out: the whole ladder is too cheap
            self.price[g] *= 1 + p["up"]
            return
        ctr = self.price[g]
        best = max(rate, key=lambda o: (ctr * (1 + p["lad_w"] * o) - c) * rate[o])
        if best == 0 and p["lad_cut"] and q < p["low_frac"] * L:
            self.price[g] *= 1 - p["down"]  # centre is best but sells < low_frac: keep the old cut discipline
        elif best != 0:
            self.price[g] = ctr * (1 + p["lad_w"] * best) ** p["lad_lr"]
            # re-centre the learnt rates on the new price (rung offsets are relative to the centre)
            sh = 1 if best > 0 else -1
            self.rate[g] = {o - sh: v for o, v in rate.items()}

    def _listings(self, g, qty, price, cost, chunk=1):
        p = self.p
        floor = p["floor_mult"] * cost
        size = max(chunk, p["split"]) if p["split"] > 0 else qty
        chunks = []
        left = qty
        while left > 0:
            c = min(size, left)
            chunks.append(c)
            left -= c
        out = []
        k = len(chunks)
        if p["lad_k"] > 1 and qty >= p["lad_min"] and (p["lad_crowd"] or not self.crowded) and (not p["lad_turns"] or self.turn <= p["lad_turns"]):
            # rung offsets in fill order: 0, +1, -1, +2, -2 ... (round robin, so few units -> centre and above)
            K = p["lad_k"]
            offs = list(range(K)) if p["lad_up"] else sorted(range(-((K - 1) // 2), K - (K - 1) // 2),
                                                              key=lambda o: (abs(o), -o))
            rung = {}
            for i, c in enumerate(chunks):
                o = offs[i % K]
                pr = round(max(floor, price * (1 + p["lad_w"] * o)), 2)
                out.append(Listing(g, c, pr))
                r = rung.setdefault(o, [pr, 0])
                r[1] += c
            self.rungs[g] = rung
            return out
        for i, c in enumerate(chunks):
            if p["ladder"] > 0 and k > 1:
                f = 1 - p["ladder"] + 2 * p["ladder"] * i / (k - 1)
            else:
                f = 1.0
            out.append(Listing(g, c, round(max(floor, price * f), 2)))
        return out
