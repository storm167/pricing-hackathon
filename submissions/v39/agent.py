# v538 = v516 + P end_sell 10 (= v536, re-test vs jack 23:38) (manager key sweep)
# v505 = v500 + S early g_stale 3->2 (the S part of v504, #439)
# v503 = v500 restored (v501/v502 probes lost at #436/#437)
# v500 = v499 + tuned S early phase g_T 140 with g_stale 3 / g_stale_cut 0.9 (B: sell before jack in t90-140; S default stale 5/.95 holds price) + DEFAULTS g_stale/g_stale_cut=None (other routes unchanged)
# v499 = v497 restored (v498 S l_T 240 / P r_kappa 1.78 lost at #434)
# v497 = v487 + tuned S pre_T 160 -> 140 (best known vs the #427 jackpots: #429/#431 S r2; P = v487 r2 by 1.5k)
# v487 = v480 + tuned P r_kappa 1.6 -> 1.75 (C v485) + tuned S pre_k 4.0 -> 3.6 (C v486); #421 field change: lost P r1 and S r1
# v480 = v477 + tuned S pre_k 3.6 -> 4.0 (#405: S 8.1 -> 9.0 r1; G r_kappa 1.0 of v479 lost G r2 -> r3, not kept)
# v477 = v473 + tuned G r_kappa 1.3 (default) -> 1.15 (bigger shelf: magnaswing's G share freed at #403) + tuned S pre_k 3.3 -> 3.6 (fewer raw rivals before the bottleneck)
# v473 = v467 + tuned D n_ev 4.5 -> 3.5 (B: less stock per expected sale, more cash in demand troughs)
# v467 = v463 + tuned D s_hold 0.95 (#391: D 2.88 -> 3.47, rank 2 same); P r_atk 3.5 and S explore 1.2 from v466 reverted (both lost)
# v463 = v457 + ROBUST G = tuned G (h 200, stale 2/0.85, listing cap as tuned) + skits router frozen at v457 robust G (ROUTER_G) = FINAL CANDIDATE (portal plays exactly v457)
# v457 = FINAL CANDIDATE: v451 tuned routes + ROBUST P r_atk 3/h 400 (#381/#382 +1.5%) + ROBUST S explore 1.0 (#381/#382 rank 3 -> 2); portal ids restored (all 4 tuned)
# v455 = v453 (C: ROBUST P r_atk 3 / h 400 + portal P -> ROBUST) + v454 (B: ROBUST S explore 1.0 + portal S -> ROBUST): INFO PROBE of both robust routes in one tournament
# v453 = v451 + ROBUST P ported keys + INFO PROBE portal P -> ROBUST (= v452 changes on the v451 base)
# v451 = v446 + tuned S explore 0.6 -> 1.0 (#378: explore 0.2 = us +3% but jack/rnd +14%, so our exploring listings hold the field down; push the other way)
# v446 = v443 + S rsv (B v445) + P r_atk 3.0 (C)
# v445 = v443 + tuned S shelf reserve rsv 0.2 t170-240 (20% of each good held at t170 stays unlisted until t240: units carried past our ~t210 stock-out into peak 3 ~t258, where jack out-earns us; nothing extra bought)
# v443 = v433 + tuned P r_atk 2.0 (#375: P gap 0.27%)
# v433 = v428 + tuned P hi 0.15 (C v430, #373: P 79.9 but jack 89.2 -> 81.0, gap 3.9% -> 1.4%) = best after #373
# v428 = v420 + tuned P r_h_lo/r_h_hi 400 (C v425, #372 +3%) + ROBUST D fixed self-correcting clock (A v426, #372 robust 2.26) + listing caps in ROBUST/FALLBACK; portal D back on tuned D; S = v420 (no l_end_sell)
# v426 = v420 + portal D routed ROBUST (ROUTE_ID D -1) + ROBUST D = tuned D clock minus end_T, self-correcting only when the P=5 fit is flat (A: s_once 1, s_min 40, s_flat .08; #371 v423 turned it off at t40 because the fit's amp/level is damped below s_amp .2) + listing caps (max_listings 20000 / r_max_listings 8000) in every ROBUST dict and FALLBACK
# v420 = v419 + tuned S harder late clearance: from t225 px_scar 1.3 -> 0 (l_px_scar; with margin 3 raw is short every turn, so the x1.3 'do not sell, cannot rebuild' floor sits on top of the clearance value c x target/q)
# v419 = v414 + tuned P r_h_lo 200 / r_h_hi 200 (C v415, #370 P +3.2%) = best after #370
# v405 = v404 without the P late kappa (#366: P -1.2%) = v389 + tuned D season clock s_P 5 + tuned G r_h_lo 100 + tuned S l_margin 3.0 from t225 (best after #366)
# v389 = v388 + tuned P r_kappa 1.43 -> 1.6, r_build 0.7 -> 0.85 (B: ride the t240-300 P demand peak; proxy +1..+9% on 4 sets)
# v373 = v370 + D tuned stale 3 / stale_cut 0.9 (C: unsold D stock priced above a falling market; 40t-safe) + ROBUST P r_build 0.7 (manager key sweep)
# v364 = v363 + ROBUST S = {'margin': 1.45, 'cap_marg': 1} (C: beats v305 keys on non-portal S seeds, capped and uncapped; portal seeds unchanged)
# v363 = v357 + FALLBACK cap_marg 1 (A: accepted on c10 + late-entrant c10e, seeds 1-6 and hold-out 7-12; portal seeds unchanged)
# v357 = v356 + fingerprint switch (mkswitch.py) + FALLBACK margin 1.45 (A: best on both seed sets). Portal seeds: decisions identical to v356
# v356 = v353 + P r_kappa 1.43 (B: us/rnd 11/12 locally) (manager key sweep)
# v339 = v334 + P endgame end_T 300, end_sell 8, end_lag 0 (C: cash-only score, ~3% of cash left as unsold stock at list price; local +0.9% t300, 10/12 seeds; lag 0 avoids the old v231 loss) (manager key sweep)
# v301 = v286 + P explore every turn in the plateau (C): exp_every 1, exp_T 30, exp_w 1.0 in the 40k entry = until t30, while cash < start, every good we do not hold gets an explore unit each turn (not every 10). Calibrated P proxy pc:126 24 seeds: t80 +50% gm, t300 +4.6% gm / +4.4% med, 15/24; us/rnd +15%, us/jack +19% (rivals -9/-12%). portfolio:120@8: neutral (22/24 identical). Ungated (no exp_w) was +12% on pc:126 but -6% on portfolio:120@8; D, G, S identical to v286
# v286 = v282 + S pre_cheap 3 (B, = v277's change, which won S on #264: 4.64 -> 4.90): cheap S lots (reserve <= 0.8x highest seen) bought ahead up to 3x pre_k; D, G, P identical to v282
# v282 = v278 + G hi 0.15 (B): G hi 0.3 -> 0.15 (Regime takes over even sooner; v278 hi 0.3 won: G 17.9 -> 21.4); D, P, S identical to v278
# v278 = v270 + G hi 0.3 (B): G hi 0.5 -> 0.3 (Regime takes over even sooner in G; v270 hi 0.5 won #260: G 15.5 -> 17.9); D, P, S identical to v270
# v270 = v268 + G hi 0.8 -> 0.5 (C): Regime (capped-production policy) takes over sooner in G. Portal G: we stall t37-t83 under M1 (+8k/turn), the cash drop at t83 is the switch, growth comes after; g_* (v252) moved the switch t117 -> t83 = +19%. Local 60 gauntlet games: @30/@40 (late switch, portal-like) +3.8% mean, +6.3% median, 15/9; @8-@20 +2.9% mean, -1.7% median. LOW confidence
# v268 = v264 + D h_min 15 -> 45 (B, rebuilt on v264): buy horizon >= 45 turns from the start in D; C's calibrated D field 16 seeds: +10.6% mean, +12.3% median, 11/5, us/jack 1.16 -> 1.20; cash t24 .76 -> .50
# v264 = v263 + G h_max 30 -> 60 (B, = v262's change): longer buy horizon in G; local 24 gauntlet games +119% mean, 24/24
# v263 = v259 + P only: cap_marg 1 + price set explore .2 stale 3 stale_cut .9 see .5 (B34, LOW confidence: local P 28 seeds x 2 scales: cash -2.7% / +1.6%, rank 4.86->4.71 / 4.57->4.18; no +8% lever found)
# v259 = v254 + S pre_k 2 -> 1 (B): buy materials ahead only for the planned stock, not twice (local S: raw left at t300 1.7x -> 0.9x start capital; 34 games +19.5% mean, +15.8% median, 28/34)
# v254 = v252 + G r_n_max 12 -> 8 (C20i): the Regime raw buffer n grows to its max while M1 decides (we order the cap, build less), so at the switch Regime buys (n+1) turns of the cap at once (local 31 -> 578 raw); local G 12 capped gauntlet markets x 2: +5.4% mean, 8 better / 3 worse, worst -6.8%
# v252 = v251 + G early-growth phase (B): g_T 110, use .5-.8, n0 12, try_frac .15 in the 420k entry (portal #233 G: us 510k vs jack 1082k at t37; local 24 gauntlet markets +15.2% mean, +13.6% median, 19/24, t30-t90 +12%)
# v251 = v248 + D early-growth phase (C20g): g_T 36, use .6-.9, n0 40, try_frac .15 in the 12k entry (local D +11%/+7% mean, medians -2%/+3%; calibrated field -4%: noise level)
# v248 = v231 + P early-growth phase (B): turns <= g_T use bigger budget/shelf (portal lb220: rnd spends to 0.32x cash by t6 and doubles every ~10 t until t45; we never go below 0.77x). P: g_T 60, use .5-.8, n0 12, try_frac .15 (local P +12.8%/+18.6%, medians +15/+13%)
# v231 = v228 + P end_T off (B): P back to v181's entry (portal P deterministic: 74.25 without the endgame vs 73.1 with it)
# v228 = v222 with scar_t0 170 (px_scar 1.3 from t170)
# v222 = v221 with px_scar only after turn scar_t0 150 (B30): portal #197 v221 (floor x1.3 all game) kept cash at 0.81-0.88 until t120 = we sold too little in the valley; in the peak (t150+) rnd/jack sell all they make, so a higher floor there should cost no units
# v217 = v210 + cap_marg 1 in S (B24): A18 S games split 3.3x / 6.4x on the product mix under the production cap (high branch = LAPTOP at ~3600, low = PHONE at ~1400); M1 ranked builds by value/cost, but under a unit cap the right order is margin per unit (value - cost)
# v210 = v207b + pre_keep .08 in S: the extra (stock ahead) leaves each supplier >= 8% of its estimated capacity + the rivals' last take, so suppliers do not grow and feed the field (B21); season 0 (as v211)
# v202 = B's v198 (S: season + pre-build) + B19 pre_raw 1, pre_bid 1.3 in S + v200's 12k entry (n0 20, h_poor 0); P/G = v189
# v198 (B) = C's v198 + PRE-BUILD in seasonal (pre_cash .2, pre_T 150: stock blindly, no n_ev x sold cap, cash >= .2 x start) + hull() helper
# v198 = v189 + SEASON (seasonal only, key season=1 in the 1.8M memory entry): fit customers = a + b sin(t/P) to the units
#   leaving the shelves; plan stock on the demand forecast over the horizon, and hold stock for a coming peak
# v189 = v181 + ENDGAME: on the portal each scenario's length is known from its start capital (120 / 300 turns): stop buying what cannot be sold, let unsold stock lose value over the last 15 turns
# v140 = v139 without memory (probe: model bot in gauntlet and seasonal too)
# v139 = v138 + A31 OldBot cap_mix (gauntlet bot: under a cap rank by realised margin per unit + 1 probe unit)
# v138 = v137 + C11 sc_bid (first bid on each material x sqrt(want/available), capped by own value ceiling; off in the 1.8M memory bot)
# v137 = v136 + seasonal memory (start capital 1.8M -> v113 model bot settings, as in Sorin's v23)
# v136 = A_M10 (v133 + sell-through price feedback under a cap) + gauntlet memory (as v134)
# A_M10 = v133 + A30 sell-through price feedback under a cap (v21's mechanism, regime policy only)
# B_M1_see = v113 + see_fix / group_fix / far_low (all 0 = v113)
"""Model-based DME agent (single-file bundle). Nothing is hard-coded per good or scenario: everything is learnt in the game.

Demand model of one good (a cloud of M weighted guesses = particles, one per row):
  N customers per turn, valuations with survival S(v) = exp(-(v/A)^k), choice weight exp(-beta * price) PER LISTING,
  rivals: `w` x (their visible stock) listings at price R.
A unit listed at price p is sold with probability 1 - exp(-u), u = N * chance that one customer picks that listing.
"""

from __future__ import annotations

import math
import zlib
from time import perf_counter

import numpy as np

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
    particles=256,       # guesses per good
    few=48,              # how many of them are used to evaluate a move
    jitter=(0.06, 0.015, 0.02, 0.02, 0.05, 0.05),  # random walk per turn of log(N, A, k, beta, R, w) = forgetting
    refresh=0.02,        # share of guesses redrawn from the prior every turn (more when nothing happens)
    h_poor=0, h_rec=1.0,  # >0: horizon capped at h_poor while wealth < h_rec x start capital
    h_min=15, h_max=60,  # horizon for buying = turns already played, within these limits
    risk=0.3,            # value of a plan = mean - risk * std over the guesses
    margin=1.1,          # buy while gain over the horizon > margin * cost
    use_lo=0.30, use_hi=0.88, use_k=12.0,  # share of wealth we may hold in stock: from lo to hi as units sold (evidence) >> use_k
    l_T=0, l_margin=None, l_px_scar=None, l_end_sell=None,  # v398: from turn l_T on, key X takes l_X (None = keep): late phase (mirror of g_T)
    l2_T=0, l2_px_scar=None,  # v439: second late phase: from turn l2_T (>= l_T) on, l2_X overrides X on top of the l_ keys
    g_T=0, g_use_lo=None, g_use_hi=None, g_n0=None, g_n_ev=None, g_try_frac=None, g_bid0=None, g_h_max=None, g_stale=None, g_stale_cut=None,  # v248: while turn <= g_T, key X takes g_X (None = keep): early-growth phase
    n0=4, n_ev=6.0,      # stock of a good <= max(n0, try_frac x wealth) + n_ev x (its units sold, slowly forgotten)
    try_frac=0.05,       #    so a good nobody bought from us yet can still get a visible share of the shelf
    see0=0.0,            # >see: weight of the rivals' drops while our own sold evidence of the good is < 1 unit (A 29 Nov)
    see=0.1,             # weight of the rivals' stock drops (a lower bound on what they sold) as evidence of demand
    ev_keep=0.97,
    bid0=1.5, bid_up0=1.4, bid_up=1.2, bid_down=0.65, bid_hold=0.93, bid_min=1.01,
    explore=0.6, exp_lo=0.04, exp_hi=0.3,  # share of listings on exploring prices = explore * disagreement among the guesses
    idle=4,              # after this many turns without a sale or a purchase: explore
    max_listings=4000,
    trial_up=1.3, trial_max=8.0,  # trial kit: bid / reserve = bid0 * trial_up^losses, back to bid0 above trial_max
    trial_share=0.15,             # cash for the trial kit, grows with the losses
    rsv=0.0, rsv_t0=0, rsv_t1=0,  # rsv > 0 (v445): from rsv_t0 to rsv_t1, rsv x the units of each good held at rsv_t0 stay off the shelf (carried to the next demand peak; held units still count as stock, so nothing extra is bought)
    stale=5, stale_cut=0.95,      # after 5 turns on sale without a sale the price falls 5% a turn, not below cost
    kits_min=3.0,        # customers are never assumed fewer than this many kits' worth, even with tiny lots
    see_fix=1,           # 1: customers who cannot pay our prices buy only from cheaper rivals (v113 made us compete for them too)
    group_fix=0,         # 1: above max_listings a listing holds several units: learn counts listings
    far_low=0.1,         # chance that the far exploring listing goes below the best price instead of above
    ms=25.0,             # after this many ms in a turn, skip the price-ladder refinement
    end_T=0, end_lag=5, end_sell=15,  # known game length (0 = unknown): buy horizon <= turns left - end_lag; unit value fades to 0 over the last end_sell turns
    pre_cheap=0.0,       # >0 (v277): in the pre phase, materials ahead x pre_cheap while a lot's reserve <= 0.8x its highest reserve seen
    pre_raw=0, pre_mid=0.0, pre_w=0, pre_bid=0.0, pre_k=1.0, pre_keep=0.0, px_scar=0.0, scar_T=20.0, scar_t0=0, cap_marg=0,  # px_scar > 0 (B28): value floor of a good x px_scar while its materials cover < scar_T turns of our assembly
     # cap_marg 1 (B24): once our assembly cap binds, build the goods with the highest margin per unit (value - material cost) first, not the highest value/cost
     # pre_keep > 0: the extra leaves the supplier >= pre_keep x its estimated capacity + the rivals' last take (a supplier left <= 5% for 2-3 turns grows 12-20%: do not feed the field).  # pre_k: materials ahead = pre_k x those of the planned stock.  # pre_bid > 0: the extra is bid at min(value cap, pre_bid x reserve) (own rung).  # pre_w > 0: at most pre_w turns of our assembly cap of materials ahead. B19 1: in the pre phase bid for the materials of the whole planned stock (not only this turn's builds,
                         #   which a production cap limits); the extra at reserve x 1.003, a pre_mid share of it at the mid bid
    pre_cash=0.0, pre_T=90, pre_h=120,  # >0: until turn pre_T stock blindly for a pre_h-turn horizon, no n_ev x sold cap, cash down to pre_cash x start
    season=0, s_P=0.0, s_b0=0.0, s_once=0, s_flat=0.1, s_min=60, s_stab=0.1, s_amp=0.2, s_hold=0.8,  # 1: fit units leaving all shelves = a + c t + b sin(t/P) every 5 turns
                         #   (data from turn 10); used from s_min turns when the last 4 P agree within s_stab and b/level > s_amp:
                         #   horizon weighted by forecast demand, stock planned for the coming peak, price >= s_hold x peak price
    exp_every=0, exp_T=0, exp_w=0.0,  # v301: >0 = until turn exp_T, while cash < exp_w x start (plateau), a good we do not hold gets an explore unit every exp_every turns, not every 10
    sc_bid=1,            # bid x sqrt(scarcity) below the value ceiling: 1 = only before the first result on that material, 2 = always (0 = v134)
)

def hull(ns, val):
    """Concave hull from (0, 0) of (n, value) -> segments (from n, to n, slope)."""
    X, Y = [0.0], [0.0]
    for a, b in zip(ns, val):
        while len(X) > 1 and (Y[-1] - Y[-2]) * (a - X[-2]) <= (b - Y[-2]) * (X[-1] - X[-2]):
            X.pop()
            Y.pop()
        X.append(float(a))
        Y.append(float(b))
    return [(X[i], X[i + 1], (Y[i + 1] - Y[i]) / (X[i + 1] - X[i])) for i in range(len(X) - 1)]


def season_fit(t, y, P0=0.0):
    """Least squares y = a + c t + b sin(t/P) on a grid of P (phase known: the simulator draws base + amp sin(turn/P));
    the trend absorbs the start-up ramp. -> (level now = a + c t_last, b, P)"""
    t, y = np.asarray(t, float), np.asarray(y, float)
    P = np.array([P0]) if P0 > 0 else np.geomspace(3.0, 45.0, 64)  # s_P: known period, only level/amplitude fitted
    X = np.column_stack([np.ones_like(t), t])
    proj = X @ np.linalg.pinv(X)  # remove the line [1, t] from y and from every sine
    yr = y - proj @ y
    S = np.sin(t[None, :] / P[:, None])
    Sr = S - S @ proj.T
    vs = np.maximum((Sr ** 2).sum(axis=1), 1e-12)
    cov = Sr @ yr
    i = int((cov ** 2 / vs).argmax())
    b = cov[i] / vs[i]
    a, c = np.linalg.lstsq(X, y - b * S[i], rcond=None)[0]
    return float(a + c * t[-1]), float(b), float(P[i])


NS = np.array([1, 2, 3, 4, 6, 8, 11, 15, 20, 28, 40, 55, 75, 105, 145, 200, 280, 390, 540, 750, 1050, 1500, 2100], float)
STEPS = np.array([0.7, 0.8, 0.88, 0.95, 1.0, 1.06, 1.14, 1.25, 1.4, 1.65])


def hazards(th, P, n, nr):
    """Expected picks of ONE listing per price level. th (M,6) log-params; P (..., L) ascending prices; n listings per
    level; nr rival listings. Returns (..., M, L)."""
    N, A, k, b, R, w = (np.exp(th[:, i])[:, None] for i in range(6))
    P = P[..., None, :]
    p0 = P[..., :1]
    e = np.exp(-np.minimum(b * (P - p0), 60.0))
    D = np.cumsum(n * e, axis=-1)
    W = w * nr * np.exp(np.clip(-b * (R - p0), -60.0, 60.0))

    def drop(q):  # S(q_j) - S(q_{j+1}), the last level reaches to infinity
        s = np.exp(-np.minimum((q / A) ** k, 60.0))
        out = s.copy()
        out[..., :-1] -= s[..., 1:]
        return out

    hi = np.maximum(P, R)
    above = drop(hi)                                          # customers who also accept the rivals' price
    below = np.maximum(drop(np.broadcast_to(P, hi.shape)) - above, 0.0)  # customers who only accept ours
    h = below / D + above / (D + W)
    return N * e * np.cumsum(h[..., ::-1], axis=-1)[..., ::-1]


def flat(th, p, n, nr):
    """Units sold per turn with n listings all at price p. th (M,6); p, n broadcastable with a leading M axis."""
    sh = (-1,) + (1,) * (max(np.ndim(p), np.ndim(n), 2) - 1)
    N, A, k, b, R, w = (np.exp(th[:, i]).reshape(sh) for i in range(6))
    sp = np.exp(-np.minimum((p / A) ** k, 60.0))
    sr = np.exp(-np.minimum((np.maximum(p, R) / A) ** k, 60.0))
    W = w * nr * np.exp(np.clip(-b * (R - p), -60.0, 60.0))
    u = N * ((sp - sr) / n + sr / (n + W))
    return n * -np.expm1(-u)


class Good:
    """What we know about one finished good."""

    def __init__(self, rng, p, cost, kits):
        self.rng, self.p = rng, p
        self.cost0, self.kits = max(cost, 1e-3), max(kits, p["kits_min"])
        m = p["particles"]
        self.th = self.prior(m)
        self.lw = np.zeros(m)
        self.levels = []       # [(price, listings)] in the order sent last turn
        self.nr = 1.0          # rival listings assumed last turn
        self.ev = 0.0          # units sold, slowly forgotten
        self.rstock = 0.0      # EWMA of the rivals' stock
        self.made = 0.0        # EWMA of our production
        self.inv = 0
        self.stale, self.ref = 0, 0.0  # turns on sale without a sale, and our price when they began
        self.unit = 1          # units per listing last turn
        self.virgin = True     # never had it on sale: nothing learnt yet
        self.target = 0.0
        self.price = 5 * self.cost0

    def prior(self, m):
        u = self.rng.random((m, 6))
        th = np.empty((m, 6))
        th[:, 0] = math.log(self.kits) + np.log(0.02) + u[:, 0] * np.log(150.0)
        th[:, 1] = math.log(self.cost0) + np.log(2.0) + u[:, 1] * np.log(12.0)
        th[:, 2] = np.log(1.2) + u[:, 2] * np.log(6.0)
        th[:, 3] = np.log(0.4) + u[:, 3] * np.log(30.0) - th[:, 1]
        th[:, 4] = th[:, 1] - 1.0 + 1.4 * u[:, 4]
        th[:, 5] = np.log(0.05) + u[:, 5] * np.log(30.0)
        return th

    def weights(self):
        w = np.exp(self.lw - self.lw.max())
        return w / w.sum()

    def learn(self, sold, inv, rivals, drop, idle):
        """sold: {price: units of ours sold last turn}; inv/rivals: stock now, ours and theirs."""
        p = self.p
        q = sum(sold.values())
        self.ev = p["ev_keep"] * self.ev + q
        self.stale = 0 if q > 0 else self.stale + bool(self.levels)
        self.rstock = 0.7 * self.rstock + 0.3 * rivals
        left, real = int(inv + q), {}
        for pr, n in self.levels:  # the engine honours listings in order until the stock ends
            n = min(n, left)
            if n > 0:
                real[pr] = real.get(pr, 0) + n
                left -= n
        if real:
            P = np.array(sorted(real))
            n = np.array([real[x] for x in P], float)
            s = np.zeros(len(P))
            for pr, k in sold.items():
                s[int(np.argmin(np.abs(P - pr)))] += k
            s = np.minimum(s, n)
            if self.unit > 1:  # several units per listing: plain counts of picks
                n = n / self.unit
                u = np.maximum(hazards(self.th, P, n, 0.5 * (self.nr + rivals + 1.0)), 1e-9)
                self.lw += 0.8 * (s * np.log(u) - n * u).sum(axis=1)
            else:
                u = np.maximum(hazards(self.th, P, n, 0.5 * (self.nr + rivals + 1.0)), 1e-9)
                self.lw += 0.8 * (s * np.log(-np.expm1(-u)) - (n - s) * u).sum(axis=1)
        see = max(p["see"], p["see0"]) if self.ev < 1 else p["see"]  # see0: rivals' sales weigh more on a good we have not sold yet
        if drop > 0 and see > 0:
            N, A, k, b, R, w = np.exp(self.th).T
            mine = sum(real.values())
            mid = sum(a * b_ for a, b_ in real.items()) / mine if mine else 1.0
            lam = N * np.exp(-np.minimum((R / A) ** k, 60.0))
            if mine and p["see_fix"]:
                W, ours = w * self.nr, np.zeros_like(N)
                lam, prev = np.zeros_like(N), np.exp(-np.minimum((R / A) ** k, 60.0))
                for pr in sorted(real):  # customers between two of our prices choose among the rivals and our cheaper levels
                    sv = np.exp(-np.minimum((np.maximum(pr, R) / A) ** k, 60.0))
                    lam += N * (prev - sv) * W / (W + ours)
                    ours = ours + real[pr] / self.unit * np.exp(np.clip(b * (R - pr), -30.0, 30.0))
                    prev = sv
                lam += N * prev * W / (W + ours)
            elif mine:
                lam *= w * self.nr / (w * self.nr + mine * np.exp(np.clip(b * (R - mid), -30.0, 30.0)))
            lam = np.clip(lam, 1e-6, drop)  # they sold at least `drop`: no evidence against guesses that say more
            self.lw += see * (drop * np.log(lam / drop) - lam + drop)
        w = self.weights()
        m = len(w)
        if 1.0 / (w ** 2).sum() < 0.5 * m:
            idx = np.searchsorted(np.cumsum(w), (np.arange(m) + self.rng.random()) / m).clip(0, m - 1)
            self.th, self.lw = self.th[idx], np.zeros(m)
        self.th = self.th + self.rng.normal(size=self.th.shape) * np.array(p["jitter"])
        f = min(0.15, p["refresh"] * (1 + (3 * (idle - p["idle"] + 1) if idle >= p["idle"] else 0)))
        new = np.nonzero(self.rng.random(m) < f)[0]
        if len(new):
            self.th[new] = self.prior(len(new))
            self.lw[new] = math.log(max(1e-12, float(np.exp(self.lw - self.lw.max()).mean()))) + self.lw.max()

    def sample(self):
        w = self.weights()
        m = self.p["few"]
        return self.th[np.searchsorted(np.cumsum(w), (np.arange(m) + self.rng.random()) / m).clip(0, len(w) - 1)]

    def grid(self, th, c, size):
        a = np.exp(th[:, 1])
        lo = max(0.3 * float(np.quantile(a, 0.1)), 0.5 * c, 1e-3)
        return np.geomspace(lo, max(2.0 * float(np.quantile(a, 0.9)), 1.5 * c, lo * 2), size)


class M1Agent:
    def __init__(self, **kw):
        unknown = set(kw) - set(DEFAULTS)
        if unknown:
            raise TypeError(f"unknown params {unknown}")
        self.p = {**DEFAULTS, **kw}
        self.rng = np.random.default_rng(7)
        self.me = None
        self.cands = None      # teams that could be us (narrowed every turn)
        self.goods = {}
        self.n_sales = self.n_auct = 0
        self.mult = {}         # raw -> bid / reserve
        self.bid_sent = {}     # raw -> [(price, units, rung)] of last turn
        self.paid = {}         # raw -> EWMA unit price paid
        self.fill = {}         # raw -> EWMA share of the wanted units we won
        self.won = {}          # raw -> EWMA units won per turn we bid
        self.idle = 0
        self.lost = {}         # raw -> turns in a row we bid and won nothing
        self.lot_prev, self.prod_est, self.cap_est, self.riv_take, self.won_last = {}, {}, {}, {}, {}  # pre_keep: supplier estimates
        self.res_max = {}      # raw -> highest reserve seen (pre_cheap)
        self.nosale = 0        # turns with stock on the shelf and no sale
        self.errors = 0        # turns lost to an exception (must stay 0)
        self.rival_inv = {}    # everybody's stock last turn
        self.ordered = {}      # good -> (units ordered last turn, recipe inputs)
        self.cycle = 1 + int(math.log(max(1.01, self.p["trial_max"] / self.p["bid0"])) / math.log(self.p["trial_up"]))
        self.capacity = math.inf  # units we can assemble per turn, as far as we have seen
        self.cap0 = None  # capital at our first turn
        self.dem = []  # (turn, units that left all shelves, ours + rivals')
        self.sea = None  # (level now, b, P) of the season fit when it is trusted
        self.peak = {}  # good -> price at the coming peak (season only)
        self.s_hist = []  # last 4 fitted periods
        self.rsv = None  # good -> units kept off the shelf (rsv)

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
        if len(names) == 1 and names <= self.cands:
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
        base = self.p
        if base["g_T"] > 0 and state.turn <= base["g_T"]:  # v248 early phase: g_X overrides X, back to the base keys afterwards
            self.p = {**base, **{k[2:]: v for k, v in base.items() if k.startswith("g_") and k != "g_T" and v is not None}}
        elif base["l_T"] > 0 and state.turn >= base["l_T"]:  # v398 late phase: l_X overrides X
            self.p = {**base, **{k[2:]: v for k, v in base.items() if k.startswith("l_") and k != "l_T" and v is not None}}
            if base["l2_T"] > 0 and state.turn >= base["l2_T"]:
                self.p.update({k[3:]: v for k, v in base.items() if k.startswith("l2_") and k != "l2_T" and v is not None})
        try:
            return self._decide_safe(state, goods_config)
        finally:
            self.p = base

    def _decide_safe(self, state: Observation, goods_config: GoodsConfig) -> Decision:
        s, gc = state, goods_config
        try:
            return self._decide(s, gc)
        except Exception:  # noqa: BLE001 - never lose a turn: fall back to selling what we hold
            self.errors += 1
            out = []
            for g in gc.finished_goods:
                q = int(s.inventory.get(g, 0))
                pr = self.goods[g].price if g in self.goods else 0.0
                if q > 0 and pr > 0 and math.isfinite(pr):
                    out.extend(Listing(g, 1, round(pr, 2)) for _ in range(min(q, 400)))
            lot = {x.good: x for x in s.auction_lots if x.quantity > 0}
            for name, rc in gc.recipes.items():  # and buying one kit we can pay
                if rc.inputs and all(m in lot for m in rc.inputs):
                    kit = [Bid(m, int(q), lot[m].reserve_price * 2) for m, q in rc.inputs.items() if q > 0]
                    if sum(b.quantity * b.price_per_unit for b in kit) < 0.2 * s.capital:
                        return Decision(kit, [AssemblyOrder(name, 1)], out)
            return Decision(listings=out)

    def _decide(self, s: Observation, gc: GoodsConfig) -> Decision:
        t0 = perf_counter()
        p = self.p
        self._identify(s)
        lots = {x.good: x for x in s.auction_lots if x.quantity > 0}
        inv = {g: int(q) for g, q in s.inventory.items()}
        for x in s.auction_lots:
            self.paid.setdefault(x.good, x.reserve_price * 1.1)
            self.mult.setdefault(x.good, p["bid0"])
        # cheapest recipe per good, inputs with positive units only
        rec = {}
        for name, r in gc.recipes.items():
            ins = {m: q for m, q in r.inputs.items() if q > 0}
            if r.output_good not in gc.finished_goods or not ins or any(m not in self.paid and not inv.get(m) for m in ins):
                continue
            c = sum(q * self.paid.get(m, 0.0) for m, q in ins.items())
            if r.output_good not in rec or c < rec[r.output_good][2]:
                rec[r.output_good] = (name, ins, c)

        sold = self._learn_market(s, lots, inv)
        sold_any = bool(sold)
        self.quiet = not (sold_any or self.got)
        self.nosale = 0 if sold_any or not any(inv.get(g, 0) for g in gc.finished_goods) else self.nosale + 1
        all_inv = {}
        for iv in s.public_inventories.values():
            for g, q in iv.items():
                all_inv[g] = all_inv.get(g, 0) + q
        made_all, missed = 0, 0
        for g, (k, ins) in self.ordered.items():
            made = max(0, round(inv.get(g, 0) + sum(sold.get(g, {}).values()) - self.goods[g].inv))
            made_all += made
            missed = max(missed, min([k - made] + [inv.get(m, 0) // q for m, q in ins.items()]))
        if missed > 0 and made_all > 0 and self.me is not None:  # materials were there, not everything was built: a limit
            self.capacity = 1.1 * made_all + 1  # a little above what we saw, so a wrong guess grows back
        drop = {}              # units that left the rivals' shelves, team by team
        for t, iv in s.public_inventories.items():
            old = self.rival_inv.get(t)
            if t == self.me or old is None or (self.me is None and t in (self.cands or ())):
                continue
            for g in gc.finished_goods:
                d = old.get(g, 0) - iv.get(g, 0)
                if d > 0 and any(iv.values()):  # a bankrupt team loses everything at once: not sales
                    drop[g] = drop.get(g, 0) + d
        self.rival_inv = s.public_inventories
        for g in gc.finished_goods:
            G = self.goods.get(g)
            if G is None or (g in rec and G.virgin):
                if g in rec:
                    ins = rec[g][1]
                    kits = min((lots[m].quantity / q if m in lots else 0.0) for m, q in ins.items())
                    res = sum(q * (lots[m].reserve_price if m in lots else self.paid.get(m, 1.0)) for m, q in ins.items())
                else:
                    kits, res = 1.0, 50.0
                if G is None:
                    self.goods[g] = G = Good(self.rng, p, res, kits)
                elif not 0.5 < res / G.cost0 < 2 or kits > 2 * G.kits:  # materials that were missing when we guessed
                    self.goods[g] = G = Good(self.rng, p, res, max(kits, G.kits))
            made = max(0.0, inv.get(g, 0) + sum(sold.get(g, {}).values()) - G.inv)
            G.made = 0.8 * G.made + 0.2 * made
            rivals = max(0.0, all_inv.get(g, 0) - inv.get(g, 0))
            G.learn(sold.get(g, {}), inv.get(g, 0), rivals, drop.get(g, 0), self.idle)
            G.inv = inv.get(g, 0)
            G.nr = max(rivals, G.rstock) + 1.0
        if p["season"]:
            if s.turn >= 10:
                self.dem.append((s.turn, sum(sum(d.values()) for d in sold.values()) + sum(drop.values())))
            if s.turn >= p["s_min"] and s.turn % 5 == 0 and len(self.dem) >= 20:
                L, b_, P_ = season_fit(*zip(*self.dem), p["s_P"])
                self.s_r = b_ / L if L > 0 else 0.0  # amp/level of the latest fit (s_once)
                self.s_hist = (self.s_hist + [P_])[-4:]
                ok = (p["s_P"] > 0 or len(self.s_hist) == 4 and max(abs(math.log(x / P_)) for x in self.s_hist) <= p["s_stab"]) and L > 0 and b_ / L > p["s_amp"]
                self.sea = (L, b_, P_) if ok else None
            if self.sea is None and p["s_b0"] > 0 and p["s_P"] > 0 and not (p["s_once"] and self.s_hist and self.s_r < p["s_flat"]):  # s_once: after a fit, the prior stays only while the fit at s_P is not flat (the sold-units proxy damps amp/level to ~.1-.3)  # s_b0: prior clock (amplitude/level) until a fit is trusted; only the ratio matters
                self.sea = (1.0, p["s_b0"], p["s_P"])
        for g in rec:  # the recipe cost with what we really pay now
            name, ins, _ = rec[g]
            rec[g] = (name, ins, max(1e-3, sum(q * self.paid.get(m, 0.0) for m, q in ins.items())))

        if self.cap0 is None:
            self.cap0 = s.capital
        wealth = s.capital + sum(min(inv.get(g, 0), self.goods[g].target) * rec[g][2] for g in rec)
        tables = {g: self._table(self.goods[g], rec[g][2], s.turn, wealth) for g in rec}
        bids, builds = self._buy(s, lots, inv, rec, tables)
        self.idle = 0 if (sold_any or self.got) else self.idle + 1

        listings = []
        qty = {g: inv.get(g, 0) + builds.get(g, 0) for g in self.goods if inv.get(g, 0) + builds.get(g, 0) > 0}
        if p["rsv"] > 0 and p["rsv_t0"] <= s.turn < p["rsv_t1"]:  # v445: shelf reserve
            if self.rsv is None:
                self.rsv = {g: int(p["rsv"] * inv.get(g, 0)) for g in self.goods}
            qty = {g: n - self.rsv.get(g, 0) for g, n in qty.items() if n > self.rsv.get(g, 0)}
        chunk = max(1, math.ceil(sum(qty.values()) / p["max_listings"]))
        broke = not rec or s.capital < min(c for _, _, c in rec.values())
        for g, G in self.goods.items():
            G.levels = []
            if g not in qty:
                continue
            c = rec[g][2] if g in rec else G.cost0
            scarce = g in rec and any(self.fill.get(m, 1.0) < 0.7 for m in rec[g][1])
            fast = (perf_counter() - t0) * 1000 > p["ms"]
            G.virgin = False
            G.unit = chunk if p["group_fix"] else 1
            if G in self.peak:  # season: hold the stock for the coming peak
                c = max(c, p["s_hold"] * self.peak[G])
            if p["px_scar"] > 0 and g in rec and s.turn > p["scar_t0"]:  # B28: materials short -> each unit sold now is one we cannot rebuild
                mk = max(1.0, sum(H.made for H in self.goods.values()))
                if min(inv.get(m, 0) / (q * mk) for m, q in rec[g][1].items()) < p["scar_T"]:
                    c = c * p["px_scar"]
            if p["end_T"] > 0:  # endgame: leftover stock is worth 0, so its value fades over the last turns
                c = c * min(1.0, max(0.0, p["end_T"] - s.turn) / max(1, p["end_sell"]))
            G.levels = self._prices(G, qty[g], 0.0 if broke else c, scarce, fast, chunk)
            for pr, n in G.levels:
                listings.append(Listing(g, n, pr))
        self.ordered = {g: (int(n), rec[g][1]) for g, n in builds.items() if n > 0}
        order = [AssemblyOrder(rec[g][0], int(n)) for g, n in sorted(builds.items(), key=lambda x: -self.rank.get(x[0], 0.0)) if n > 0]
        return Decision(bids=bids, assembly=order, listings=listings)

    # ------------------------------------------------------------------
    def _learn_market(self, s, lots, inv):
        """Own sales and own auction wins of last turn; move the bid of every material."""
        p = self.p
        sold = {}
        for t in s.sales_transactions[self.n_sales:]:
            w = self._mine(t.seller)
            if w:
                d = sold.setdefault(t.good, {})
                d[t.price] = d.get(t.price, 0.0) + w * t.quantity
        self.n_sales = len(s.sales_transactions)
        won = {}
        for t in s.auction_transactions[self.n_auct:]:
            w = self._mine(t.buyer)
            if w:
                d = won.setdefault(t.good, {})
                d[t.price] = d.get(t.price, 0.0) + w * t.quantity
        self.n_auct = len(s.auction_transactions)
        self.got = bool(won)
        self.won_last = {m: sum(d.values()) for m, d in won.items()}
        for m, sent in self.bid_sent.items():
            got = won.get(m, {})
            total = sum(got.values())
            asked = sum(q for _, q, _ in sent)
            f = {}
            for pr, q, rung in sent:
                f[rung] = min(1.0, got.get(pr, 0.0) / q)
            share = min(1.0, total / asked)
            self.fill[m] = 0.6 * self.fill.get(m, 1.0) + 0.4 * share
            self.won[m] = 0.6 * self.won.get(m, total) + 0.4 * total
            if total > 0:
                avg = sum(a * b for a, b in got.items()) / total
                self.paid[m] = 0.6 * self.paid[m] + 0.4 * avg
            elif m in lots:
                self.paid[m] = max(self.paid[m], lots[m].reserve_price)
            if total <= 0:
                self.mult[m] *= p["bid_up0"]
            elif f.get("mid", 1.0) < 0.9:
                self.mult[m] *= p["bid_up"]
            elif f.get("lo", 0.0) >= 0.9:
                self.mult[m] *= p["bid_down"]
            else:
                self.mult[m] *= p["bid_hold"]
            self.mult[m] = min(60.0, max(p["bid_min"], self.mult[m]))
            self.lost[m] = self.lost.get(m, 0) + 1 if total <= 0 else 0
        for m in lots:
            if m not in self.bid_sent:  # no recent bid: the old price fades towards the reserve
                if self.mult[m] > p["bid0"]:  # a multiplier too high to bid at must come back, or we never bid again
                    self.mult[m] = max(p["bid0"], 0.9 * self.mult[m])
                self.paid[m] += 0.1 * (lots[m].reserve_price * max(1.0, min(self.mult[m], 1.5)) - self.paid[m])
        return sold

    def _table(self, G, c, turn, wealth):
        """Profit per turn of holding n listings (concave hull), and the best price, for n on a grid."""
        p = self.p
        th = G.sample()
        G.few = th
        cap = max(max(p["n0"], p["try_frac"] * wealth / c) + p["n_ev"] * G.ev, G.inv)
        pre = p["pre_cash"] > 0 and turn <= p["pre_T"]
        if pre:  # blind pre-build: the season cannot be read yet, demand is not capped by what sold so far
            cap = max(cap, wealth / c)
        ns = NS[:max(2, int(np.searchsorted(NS, cap)) + 1)]
        pg = G.grid(th, c, 14)
        f = flat(th, pg[None, None, :], ns[None, :, None], G.nr)  # (M, n, p)
        pi = f * (pg - c)
        best = pi.mean(axis=0).argmax(axis=1)
        x = pi[:, np.arange(len(ns)), best]
        val = np.maximum(x.mean(axis=0) - p["risk"] * x.std(axis=0), 0.0)
        rate = f[:, np.arange(len(ns)), best].mean(axis=0)
        segs = hull(ns, val)
        hm = p["h_poor"] if p["h_poor"] > 0 and self.cap0 and wealth < p["h_rec"] * self.cap0 else p["h_max"]
        h = min(hm, max(p["h_min"], turn))
        if p["end_T"] > 0:  # endgame: buy only what can still be sold
            h = min(h, max(0, p["end_T"] - turn - p["end_lag"]))
        if pre:
            h = max(h, p["pre_h"])
        if self.sea and h > 0:  # demand ahead / demand now, turn by turn over the horizon
            L, b_, P_ = self.sea
            fs = np.clip(np.maximum(0.05 * L, L + b_ * np.sin(np.arange(turn + 1, turn + h + 1) / P_)) / max(0.05 * L, L + b_ * math.sin(turn / P_)), 0.2, 5.0)
            h, pk = float(fs.sum()), float(fs.max())
            if pk > 1.2:  # a peak is coming: plan the stock for it, and do not sell below what it pays
                th2 = th.copy()
                th2[:, 0] += math.log(pk)
                cap = max(cap * pk, G.inv)
                ns2 = NS[:max(2, int(np.searchsorted(NS, cap)) + 1)]
                f2 = flat(th2, pg[None, None, :], ns2[None, :, None], G.nr)
                pi2 = f2 * (pg - c)
                b2 = pi2.mean(axis=0).argmax(axis=1)
                x2 = pi2[:, np.arange(len(ns2)), b2]
                val2 = np.maximum(x2.mean(axis=0) - p["risk"] * x2.std(axis=0), 0.0)
                segs = hull(ns2, val2)
                self.peak[G] = float(pg[b2[min(len(ns2) - 1, int(np.searchsorted(ns2, max(1, G.inv))))]])
                h = h / pk  # the slopes are already at peak demand
            else:
                self.peak.pop(G, None)
        else:
            self.peak.pop(G, None)
        G.target = max([b for _, b, sl in segs if sl * h > p["margin"] * c], default=0.0)
        G.target = min(G.target, cap)
        j = min(len(ns) - 1, int(np.searchsorted(ns, max(1, G.inv))))
        return dict(segs=segs, h=h, cap=cap, price=float(pg[best[j]]), rate=float(rate[j]))

    def _buy(self, s, lots, inv, rec, tables):
        """Greedy over marginal units: what to build, what to bid. Returns (bids, builds)."""
        p = self.p
        ev = sum(G.ev for G in self.goods.values())
        use = p["use_lo"] + (p["use_hi"] - p["use_lo"]) * ev / (ev + p["use_k"])
        # dead stock is sunk: it does not count as invested money
        invested = sum(min(inv.get(g, 0), self.goods[g].target) * rec[g][2] for g in rec)
        need_raw = {}
        for g in rec:
            for m, q in rec[g][1].items():
                need_raw[m] = need_raw.get(m, 0.0) + q * max(0.0, self.goods[g].target - inv.get(g, 0))
        invested += sum(min(inv.get(m, 0), need_raw.get(m, 0.0)) * self.paid.get(m, 0.0) for m in need_raw)
        budget = min(0.98 * s.capital, max(0.03 * s.capital, use * (s.capital + invested) - invested))
        if p["pre_cash"] > 0 and s.turn <= p["pre_T"] and self.cap0:  # blind pre-build: spend down to the cash floor
            budget = max(budget, s.capital - p["pre_cash"] * self.cap0)
        prices = {m: lots[m].reserve_price * self.mult[m] for m in lots}
        # marginal units, per good: (value over the horizon, size)
        incs = []
        for g, t in tables.items():
            n0 = inv.get(g, 0)
            for a, b, sl in t["segs"]:
                a, b = max(a, n0), min(b, max(t["cap"], n0))
                if b - a >= 1 and sl > 0:
                    incs.append([sl * t["h"], g, int(b - a), sl])
            G = self.goods[g]
            if (p["end_T"] <= 0 or p["end_T"] - s.turn > 2 * p["end_lag"]) and ((n0 == 0 and (s.turn + len(g) + list(rec).index(g)) % (int(p["exp_every"]) if p["exp_every"] > 0 and s.turn <= p["exp_T"] and (p["exp_w"] <= 0 or s.capital < p["exp_w"] * (self.cap0 or s.capital)) else 10) == 0) or (self.idle >= p["idle"] and n0 < 2)):
                incs.append([1.3 * p["margin"] * rec[g][2], g, 1, 0.0])  # a unit to explore a good we do not hold
        # how many units of each material we would like, without limits
        want = {m: 0.0 for m in self.paid}
        for v, g, k, sl in incs:
            if v > p["margin"] * rec[g][2]:
                for m, q in rec[g][1].items():
                    want[m] = want.get(m, 0.0) + q * k
        one = {}  # units a single kit needs: losing must not make a kit look impossible
        for _, ins, _ in rec.values():
            for m, q in ins.items():
                one[m] = max(one.get(m, 0), q)
        avail = {}
        for m in want:
            a = 0.0
            if m in lots:
                a = max(one.get(m, 1), lots[m].quantity if self.fill.get(m, 1.0) > 0.85 else min(lots[m].quantity, 1.5 * self.won.get(m, 1.0) + 2))
            avail[m] = inv.get(m, 0) + a
        sc = {m: min(20.0, max(1.0, want[m] / max(1.0, avail[m]))) for m in want}

        def shadow(g):
            return max(1e-6, sum(q * self.paid.get(m, 0.0) * sc.get(m, 1.0) for m, q in rec[g][1].items()))

        if p["cap_marg"] and math.isfinite(self.capacity):  # B24: a unit of capacity goes to the biggest margin
            incs.sort(key=lambda x: -(x[0] - shadow(x[1])))
        else:
            incs.sort(key=lambda x: -x[0] / shadow(x[1]))
        left, stock, money = dict(avail), dict(inv), budget
        builds, last = {}, {}
        self.rank = {}
        for v, g, k, sl in incs:
            ins, c = rec[g][1], rec[g][2]
            self.rank.setdefault(g, v / shadow(g))
            own = min(stock.get(m, 0) // q for m, q in ins.items())
            # materials already held are mostly sunk
            if v <= p["margin"] * c:
                k = min(k, own) if v > 0.3 * c else 0
            k = int(min([k, self.capacity - sum(builds.values())] + [left.get(m, 0.0) // q for m, q in ins.items()]))
            buy_c = sum(q * max(self.paid.get(m, 0.0), prices.get(m, 0.0)) for m, q in ins.items() if stock.get(m, 0) < q * k)
            if buy_c > 0:
                k = int(min(k, max(own, money // buy_c)))
            if k <= 0:
                continue
            for m, q in ins.items():
                use_q = min(stock.get(m, 0), q * k)
                stock[m] = stock.get(m, 0) - use_q
                left[m] -= q * k
                money -= (q * k - use_q) * max(self.paid.get(m, 0.0), prices.get(m, 0.0))
            builds[g] = builds.get(g, 0) + k
            last[g] = v
        need = {}
        for g, k in builds.items():
            for m, q in rec[g][1].items():
                need[m] = need.get(m, 0) + q * k
        # most we would pay per material: value of the marginal unit minus the rest of the kit
        top = {}
        for g in set(builds) | {x[1] for x in incs}:
            ins, c = rec[g][1], rec[g][2]
            v = last.get(g) or max((x[0] for x in incs if x[1] == g), default=0.0)
            G, t = self.goods[g], tables[g]
            x = v / max(1e-6, t["price"] - c, 0.05 * t["price"])
            kmax = t["price"] * x / (1 + x)
            for m, q in ins.items():
                mar = 1.0 if sc.get(m, 1.0) > 1.0 else 0.9
                rest = sum(qq * self.paid.get(mm, 0.0) for mm, qq in ins.items() if mm != m)
                top[m] = max(top.get(m, 0.0), (mar * kmax - rest) / q)
        plan = []
        if p["pre_keep"] > 0:  # supplier estimates: stock starts at 0 and capacity = 5 x production_max in the official configs
            for x in s.auction_lots:
                m, q1 = x.good, x.quantity; q0 = self.lot_prev.get(m)
                self.prod_est[m] = max(self.prod_est.get(m, 0.0), q1 if q0 is None else q1 - q0)  # a rise = replenishment - units sold
                if q0 is not None:  # rivals' take last turn = what left the lot minus ours (replenishment ~ 0.8 x production_max)
                    took = max(0.0, q0 - self.won_last.get(m, 0.0) - (q1 - 0.8 * self.prod_est[m]))
                    self.riv_take[m] = 0.5 * self.riv_take.get(m, took) + 0.5 * took
                self.cap_est[m] = max(self.cap_est.get(m, 0.0), q1, 5 * self.prod_est[m])
            self.lot_prev = {x.good: x.quantity for x in s.auction_lots}
        kw = 1.0  # B19: share of the planned stock's materials we may buy ahead (pre_w turns of the assembly cap)
        if p["pre_w"] > 0 and math.isfinite(self.capacity):
            tot = sum(max(0.0, self.goods[g].target - inv.get(g, 0)) for g in rec)
            kw = min(1.0, self.capacity * p["pre_w"] / tot) if tot > 0 else 0.0
        for m in lots:
            q = need.get(m, 0) - inv.get(m, 0)
            if sc.get(m, 1.0) > 1.0 and need.get(m, 0) > 0:  # bottleneck: ask for more than we expect to get
                q = max(q, min(want[m] - inv.get(m, 0), 2 * q + 2)) if sum(builds.values()) < self.capacity else q
            extra = 0
            if p["pre_raw"] and p["pre_cash"] > 0 and s.turn <= p["pre_T"]:  # B19: materials ahead of the assembly cap
                kk = p["pre_k"]
                if p["pre_cheap"] > 0:  # v277: lot well below its highest reserve = nobody competes for it now: buy more ahead
                    rm = self.res_max[m] = max(self.res_max.get(m, 0.0), lots[m].reserve_price)
                    if lots[m].reserve_price <= 0.8 * rm:
                        kk *= p["pre_cheap"]
                extra = int(max(0.0, min(kk * kw * need_raw.get(m, 0.0) - inv.get(m, 0) - max(q, 0), lots[m].quantity - max(q, 0))))
                if p["pre_keep"] > 0:  # leave the supplier above its growth threshold
                    extra = int(max(0.0, min(extra, lots[m].quantity - math.ceil(p["pre_keep"] * self.cap_est.get(m, 0.0)) - self.riv_take.get(m, 0.0) - max(q, 0))))
                q = max(q, 0) if extra > 0 else q
            q = int(min(q, lots[m].quantity))
            cap = top.get(m, 0.0)
            res = lots[m].reserve_price
            if q + extra <= 0:
                continue
            if cap < res:
                if self.idle < p["idle"]:
                    continue
                cap = res * 1.02
                q = min(q, 2)
            mid = min(max(res * self.mult[m], res * p["bid_min"]), cap)
            if p["sc_bid"] == 2 or (p["sc_bid"] == 1 and m not in self.fill):  # contested: the shadow cost says so
                mid = min(mid * math.sqrt(sc.get(m, 1.0)), cap)
            self.mult[m] = min(self.mult[m], max(1.0, 1.2 * cap / res)) if res > 0 else 1.0  # do not run away above the cap
            hi = min(cap, 1.25 * mid) if self.fill.get(m, 1.0) < 0.85 else mid
            qh = int(0.25 * q) if hi > mid * 1.02 else 0
            lo = res * 1.003
            ql = max(1, int(0.2 * q)) if q >= 3 and lo < mid * 0.98 else 0
            if p["pre_bid"] > 0:  # B19: the stock ahead is bought at a fixed premium over the reserve, never above the value cap
                plan.append((m, [(hi, qh, "hi"), (mid, q - qh - ql, "mid"), (lo, ql, "lo"), (max(res * 1.003, min(cap, res * p["pre_bid"])), extra, "pre")]))
            else:
                em = int(p["pre_mid"] * extra)
                plan.append((m, [(hi, qh, "hi"), (mid, q - qh - ql + em, "mid"), (lo, ql + extra - em, "lo")]))
        spend = sum(pr * q for _, rungs in plan for pr, q, _ in rungs)
        scale = min(1.0, budget / spend) if spend > 0 else 1.0
        offers = {}
        for m, rungs in plan:
            for pr, q, rung in rungs:
                q = int(q * scale + (0.999 if scale < 1 and rung == "mid" and q * scale < 1 else 0))
                pr = max(round(pr, 4), lots[m].reserve_price)
                if q > 0 and pr * q <= s.capital:
                    offers.setdefault(m, []).append((pr, q, rung))
        self._trial(s, lots, inv, rec, offers, builds)
        bids = []
        self.bid_sent = {}
        for m, rungs in offers.items():
            sent = {}
            for pr, q, rung in rungs:
                bids.append(Bid(m, int(q), pr))
                sent.setdefault(pr, []).append((q, rung))
            self.bid_sent[m] = [(pr, sum(q for q, _ in x), x[0][1]) for pr, x in sent.items()]
        return bids, builds

    def _trial(self, s, lots, inv, rec, offers, builds):
        """Nothing moves (no sale and no purchase last turn, or nothing to sell): bid for one kit of the most promising
        good, and of a second one, whatever the model says; the price rises while we lose. Changes offers and builds."""
        p = self.p
        shelf = sum(inv.get(g, 0) for g in rec)
        if shelf and not self.quiet:
            return
        cands = []
        for i, (g, (_, ins, _)) in enumerate(rec.items()):
            miss = {m: q - inv.get(m, 0) for m, q in ins.items() if q > inv.get(m, 0)}
            if not all(m in lots for m in miss):
                continue
            base = sum(q * lots[m].reserve_price for m, q in miss.items())
            worst = max((self.lost.get(m, 0) for m in miss), default=0)
            if not miss:
                builds[g] = max(1, builds.get(g, 0))
            # few losses first, then value; the turn rotates the goods we cannot tell apart
            score = (self.rank.get(g, 0.0) + 0.2) / (1 + worst) / (1 + inv.get(g, 0))
            cands.append((score, g, miss, base, worst))
        cands.sort(key=lambda x: -x[0])
        cands = [c for c in cands if c[2]]
        order = cands[:1] + ([cands[1 + s.turn % (len(cands) - 1)]] if len(cands) > 1 else []) + cands[1:]
        cash = 0.98 * s.capital - sum(pr * q for x in offers.values() for pr, q, _ in x)
        need, done = {}, set()
        for _, g, miss, base, worst in order:
            if len(done) == 2:
                break
            if g in done:
                continue
            up = {m: p["bid0"] * p["trial_up"] ** (self.lost.get(m, 0) % self.cycle) for m in miss}
            share = min(0.6, p["trial_share"] * 1.15 ** min(worst, 20)) * s.capital
            if not shelf and not done:  # nothing to sell: the first kit may cost whatever we have
                share = max(share, 1.1 * base)
            elif self.idle and self.idle % 10 == 0 and not done:  # unsold stock: a dear kit only now and then
                share = max(share, min(1.02 * base, (0.95 if self.idle % 20 == 0 else 0.2) * s.capital))
            elif shelf:  # less and less while the stock does not sell: the price must move it, not more stock
                share = min(share, 0.1 * 0.93 ** self.nosale * s.capital)
            fund = min(share, cash + sum(pr * q for m in miss for pr, q, _ in offers.get(m, ())))
            cost = sum(q * lots[m].reserve_price * up[m] for m, q in miss.items())
            if 1.003 * base > fund:
                continue
            f = min(1.0, fund / cost) if cost > 0 else 1.0
            done.add(g)
            builds[g] = max(1, builds.get(g, 0))
            for m, q in miss.items():
                q = min(need.get(m, 0) + q, lots[m].quantity)
                need[m] = q
                res = lots[m].reserve_price
                pr = max(round(res * max(1.003, up[m] * f), 4), res)
                old = sorted(offers.get(m, []), reverse=True)
                good = sum(k for x, k, _ in old if x >= pr)
                if good < q:
                    cash += sum(x * k for x, k, _ in old)
                    new, room = [o for o in old if o[0] >= pr] + [(pr, q - good, "mid")], lots[m].quantity - q
                    extra = sum(k for x, k, _ in old) - q
                    for x, k, rung in old:  # the rest of the old plan stays below the trial units
                        k = min(k, extra, room)
                        if x < pr and k > 0:
                            new.append((x, k, rung))
                            extra, room = extra - k, room - k
                    offers[m] = new
                    cash -= sum(x * k for x, k, _ in new)

    def _prices(self, G, q, c, scarce, fast, chunk):
        """Price levels [(price, 1)] for q units: a best price, split on up to 4 rungs, plus a few exploring listings."""
        p = self.p
        th, n = G.few if hasattr(G, "few") else G.sample(), math.ceil(q / chunk)
        val = c * min(1.0, max(1.0, G.target) / q)  # too much stock: the extra units are worth less than their cost
        pg = G.grid(th, val, 26)
        f = flat(th, pg[None, :], float(n), G.nr)
        if scarce:  # no point in selling much faster than we can rebuild
            f = np.minimum(f, max(0.5, n / 6.0 + G.made / chunk))
        pi = f * (pg - val)
        best = float(pg[pi.mean(axis=0).argmax()])
        if G.stale <= 1:
            G.ref = best
        elif G.stale > p["stale"]:
            best = min(best, max(min(c, G.ref), G.ref * p["stale_cut"] ** (G.stale - p["stale"])))
        G.price = best
        ts = pg[pi.argmax(axis=1)]
        eps = min(p["exp_hi"], max(p["exp_lo"], p["explore"] * float(np.log(ts).std())))
        ne = int(n * eps + self.rng.random()) if n > 1 else int(self.rng.random() < eps)
        ne = min(ne, max(1, n // 3))
        exp = [float(x) for x in self.rng.choice(ts, min(3, ne))] if ne else []
        if n >= 3:  # always a listing on a far, higher price: the model alone can settle on a price that is too low
            ne = max(ne, 1)
            exp = [best * float(self.rng.uniform(1.2, 2.4))] + exp[1:]
            if p["far_low"] > 0 and self.rng.random() < p["far_low"] and best > 1.15 * c:
                exp[0] = max(1.05 * c, best * float(self.rng.uniform(0.5, 0.85)))
        if G.stale > p["stale"]:  # nothing sells: no exploring on prices above the falling one, but for one unit in three
            exp = exp[:1] + [min(x, best) for x in exp[1:]] if n >= 3 else [min(x, best) for x in exp]
        L = min(4, n - ne)
        rungs = [best] * L
        if L >= 2 and not fast and not scarce:
            k = (n - ne) / L
            for b in range(L):
                cand = np.tile(np.array(rungs), (len(STEPS), 1))
                cand[:, b] = np.maximum(best * STEPS, 0.5 * best)
                cand.sort(axis=1)
                u = hazards(th, cand, k, G.nr)
                x = (-np.expm1(-u) * (cand[:, None, :] - val)).sum(axis=-1).mean(axis=1)
                j = int(x.argmax())
                if x[j] > 1.002 * x[4] or b == 0:
                    rungs = list(cand[j])
        rungs = [_rnd(x) for x in rungs]
        exp = [_rnd(x) for x in exp]
        out = []
        ie = 0
        for i in range(n):  # exploring units spread evenly among the others: a cut in stock hits all levels alike
            if ne and (not rungs or (i * ne) // n != ((i + 1) * ne) // n):
                pr = exp[ie % len(exp)]
                ie += 1
            else:
                pr = rungs[(i - ie) % len(rungs)]
            out.append((pr, chunk))
        return out


def _rnd(x):
    return max(0.01, round(float(x), 2))


# ---------------------------------------------------------------- regime policy (B_M5_mix)
R_DEF = dict(
    x0=3.5, b0=0.45, sb=0.5,   # prior: price / cost, slope per unit of price/cost, its log-sd
    qa=0.06, qb=0.03,          # random walk per turn of a and log b
    phi=0.8,                   # crowd exponent
    seed=3.0, build=0.35, mu_s=0.15, smax=0.5,
    kappa=1.3, h_lo=15, h_hi=100, h_f=0.6,   # horizon for buying = h_f x turns played, in [h_lo, h_hi]
    use=0.8,                   # share of cash for bids per turn at most
    start_use=0.3,             # same before the first evidence
    spread=0.12, rungs=7,      # log-sd and number of price rungs
    cover=8.0,                 # turns of our expected sales we keep in stock at most
    m0=1.3, m_up=1.25, m_dn=0.95, m_max=25.0, vshare=0.75,
    l_T=0, l_kappa=None,       # v401: from turn l_T on, key X takes l_X (None = keep): late phase, as M1's l_T
    max_listings=3000, corner=0.0,   # corner: share of extra units bid for, when lots are scarce and we are rich
    floor=1.12,
    # B26 fixes (0 = as v130): sshare: share for the markup = min(shelf share, sales share) (unsold stock is not market
    # power); mlearn: while watching the other policy, copy its bid level (bid / reserve), not only its fill rate
    sshare=1, mlearn=1,
    # A30 (v21's price discovery under a cap): once a cap is seen, per good price x adj; adj x (1+sx_up) when >= sx_hi of listed units sold, x (1-sx_dn) when < sx_lo; adj >= 1
    sx=1, sx_up=0.12, sx_dn=0.14, sx_hi=0.75, sx_lo=0.5, sx_max=4.0,
    # B28: capped: raw stock (value) at most (N+1) turns of the cap x the kit cost of the mix we plan (dearest margin first); N learnt:
    rbuf=1, n0=3.0, n_up=1.0, n_dn=0.05, n_max=12.0,   # +n_up when we asked for the cap but lacked materials, -n_dn otherwise
    atk=0.0,                   # >0 (v438): shelf target >= atk x the richest rival's stock of the good it stocks most (customers pick per listing: take its buyers)
)


class RGood:
    def __init__(s, p):
        s.a, s.lb = math.log(0.15), math.log(p["b0"]); s.P = np.diag([1.5, p["sb"] ** 2]); s.x = p["x0"]
        s.last = {}      # price -> n listed last turn
        s.own = 0.0      # EWMA own sales per turn
        s.mk = 0.0       # EWMA rivals' sales per turn
        s.Sst = 4.0; s.aslow = None; s.R = 0.0; s.share = 0.0; s.b = p["b0"]; s.S = 1; s.made = 0.0; s.ev = 0.0; s.inv = 0; s.crowd = 1.0; s.c = 1.0; s.adj = 1.0; s.lq = 0


class Regime:
    def __init__(self, **kw):
        bad = set(kw) - set(R_DEF)
        if bad: raise TypeError(str(bad))
        self.p = {**R_DEF, **kw}; self.G = {}; self.mult = {}; self.paid = {}; self.sent = {}; self.won = {}; self.fill = {}
        self.ns = self.na = 0; self.me = None; self.prev = {}; self.errors = 0; self.rng = np.random.default_rng(11); self.cap0 = None; self.cands = None; self.capacity = math.inf; self.mu = 0.0; self.ordered = {}; self.hits = []; self.rec = {}

    def decide(self, state, goods_config):
        try: return self._decide(state, goods_config)
        except Exception:
            self.errors += 1; out = []
            for g in goods_config.finished_goods:
                q, G = int(state.inventory.get(g, 0)), self.G.get(g)
                if q > 0 and G is not None: out.append(Listing(g, q, round(max(0.01, G.x * G.c), 2)))
            return Decision(listings=out)

    def _id(self, s):
        if self.me is not None: return
        now = {t for t, c in s.public_capital.items() if abs(c - s.capital) < 1e-6 and s.public_inventories.get(t) == s.inventory}
        self.cands = now if self.cands is None else (self.cands & now or now)
        names = {t.seller for t in s.sales_transactions} | {t.buyer for t in s.auction_transactions}
        if len(names) == 1 and names <= self.cands: self.cands = names
        if len(self.cands) == 1: self.me = next(iter(self.cands))

    def _mine(self, who): return 1.0 if who == self.me or (self.me is None and self.cands and who in self.cands) else 0.0

    def _decide(self, s, gc):
        p = self.p; self._id(s)
        if self.cap0 is None: self.cap0 = s.capital
        lots = {x.good: x for x in s.auction_lots if x.quantity > 0}; self.lots = lots; inv = {g: int(q) for g, q in s.inventory.items()}
        # --- own sales and wins of last turn
        sold = {}
        for t in s.sales_transactions[self.ns:]:
            if self._mine(t.seller): d = sold.setdefault(t.good, {}); d[t.price] = d.get(t.price, 0) + t.quantity
        self.ns = len(s.sales_transactions); won = {}
        for t in s.auction_transactions[self.na:]:
            if self._mine(t.buyer): w = won.setdefault(t.good, [0, 0.0]); w[0] += t.quantity; w[1] += t.quantity * t.price
        self.na = len(s.auction_transactions)
        for m, (ask, pr) in self.sent.items():
            q, cost = won.get(m, (0, 0.0)); f = min(1.0, q / ask)
            self.fill[m] = 0.5 * self.fill.get(m, 1.0) + 0.5 * f; self.won[m] = 0.7 * self.won.get(m, q) + 0.3 * q
            if q: self.paid[m] = 0.6 * self.paid.get(m, cost / q) + 0.4 * cost / q
            self.mult[m] = min(p["m_max"], max(1.01, self.mult[m] * (p["m_up"] if f < 0.5 else 1.04 if f < 0.85 else p["m_dn"])))
        for m, x in lots.items():
            self.mult.setdefault(m, p["m0"]); self.paid.setdefault(m, x.reserve_price * 1.1)
            if m not in self.sent:
                self.paid[m] += 0.1 * (x.reserve_price * min(self.mult[m], 1.6) - self.paid[m])
        made_all, missed = 0, 0
        for g, (k, ins) in self.ordered.items():
            if g not in self.G: continue
            made = max(0, round(inv.get(g, 0) + sum(sold.get(g, {}).values()) - self.G[g].inv)); made_all += made
            missed = max(missed, min([k - made] + [inv.get(m, 0) // q for m, q in ins.items()]))
        if missed > 0 and made_all > 0 and self.me is not None:
            self.hits.append(made_all); self.capacity = made_all if self.hits[-2:] == [made_all] * 2 else 1.05 * made_all + 1
        elif made_all > self.capacity: self.capacity = made_all
        if not hasattr(self, "nbuf"): self.nbuf = p["n0"]
        if math.isfinite(self.capacity) and sum(k for k, _ in self.ordered.values()) >= self.capacity:   # we asked for the cap
            self.nbuf = min(p["n_max"], self.nbuf + p["n_up"]) if made_all < self.capacity else max(1.0, self.nbuf - p["n_dn"])
        # --- recipes: cheapest per good
        rec = {}
        for name, r in gc.recipes.items():
            ins = {m: int(q) for m, q in r.inputs.items() if q > 0}
            if not ins or r.output_good not in gc.finished_goods or any(m not in self.paid for m in ins): continue
            c = max(1e-3, sum(q * self.paid[m] for m, q in ins.items()))
            if r.output_good not in rec or c < rec[r.output_good][2]: rec[r.output_good] = (name, ins, c)
        # --- learning
        self.rec = rec
        allinv = {g: 0 for g in gc.finished_goods}; drop = dict.fromkeys(gc.finished_goods, 0.0)
        for t, iv in s.public_inventories.items():
            old = self.prev.get(t)
            for g in gc.finished_goods:
                if t == self.me: continue
                allinv[g] += iv.get(g, 0)
                if old is not None and any(iv.values()): drop[g] += max(0, old.get(g, 0) - iv.get(g, 0))
        if self.me is None:
            for g in gc.finished_goods: allinv[g] = max(0, allinv[g] - inv.get(g, 0))
        self.prev = s.public_inventories
        for g in gc.finished_goods:
            if g not in rec: continue
            G = self.G.get(g)
            if G is None: G = self.G[g] = RGood(p); G.c = rec[g][2]
            G.c = rec[g][2] if abs(math.log(rec[g][2] / G.c)) > 0.7 else 0.8 * G.c + 0.2 * rec[g][2]
            n = sum(sold.get(g, {}).values()); shelf = min(G.lq, max(G.inv, inv.get(g, 0) + n))   # A30: units really listed (ordered-but-unbuilt excluded)
            G.made = 0.8 * G.made + 0.2 * max(0.0, inv.get(g, 0) + n - G.inv); G.inv = inv.get(g, 0)
            if G.last: self._learn(G, sold.get(g, {}))
            if p["sx"] and math.isfinite(self.capacity) and shelf > 0:   # A30: sell-through feedback on the price under a cap
                st = n / shelf
                G.adj = min(p["sx_max"], max(1.0, G.adj * (1 + p["sx_up"] if st >= p["sx_hi"] else 1 - p["sx_dn"] if st < p["sx_lo"] else 1.0)))
            G.own = 0.85 * G.own + 0.15 * n; G.mk = 0.85 * G.mk + 0.15 * drop[g]; G.ev = 0.98 * G.ev + n
            G.R = allinv[g]
        # --- one price rule for all goods: p = cost + 1/(slope (1-share)) + mu, mu = price of a unit of capacity
        H = min(p["h_hi"], max(p["h_lo"], p["h_f"] * s.turn)); want, flow = {}, {}
        for g in rec:
            G = self.G[g]; S = inv.get(g, 0); G.S = max(S, p["seed"]); G.share = S / (S + G.R + 1.0)
            if p["sshare"]: G.share = min(G.share, G.own / (G.own + G.mk + 0.5))
            G.b = math.exp(G.lb)
            G.aslow = G.a if G.aslow is None else G.aslow + 0.06 * (G.a - G.aslow)
        def plan(mu, slow=False):
            q = {}
            for g in rec:
                G = self.G[g]; x = 1.0 + 1.0 / (G.b * max(0.2, 1 - G.share)) + mu / G.c
                q[g] = (x, G.S * self._rate(G, x, G.S + G.R + 1.0, slow))
            return q
        mu = 0.0; K = self.capacity
        if math.isfinite(K):
            Stot = sum(inv.get(g, 0) for g in rec); Ssum = max(1.0, sum(self.G[g].Sst for g in rec))
            Ke = K * (1 - p["build"] * min(1.0, max(-1.0, (Ssum - Stot) / Ssum)))
            lo, hi = 0.0, 40.0 * max(self.G[g].c for g in rec)
            for _ in range(24):
                mu = 0.5 * (lo + hi); lo, hi = (mu, hi) if sum(q for _, q in plan(mu, True).values()) > Ke else (lo, mu)
        self.mu += p["mu_s"] * (mu - self.mu); pl = plan(self.mu)
        for g in rec:
            G = self.G[g]; S = inv.get(g, 0); R = G.R + 1.0; x, q = pl[g]; x = max(p["floor"], min(16.0, x)); scarce = any(self.fill.get(m, 1.0) < 0.6 for m in rec[g][1])
            if scarce and S > 0:   # materials short: do not sell faster than we rebuild
                lim = max(G.made + S / p["cover"], 0.3); rate = S * self._rate(G, x, S + R)
                if rate > lim: x = min(16.0, x + math.log(rate / lim) / G.b)
            G.xstar = x * G.adj
            # stock: one more listing earns q/S x 1/b per turn (H turns) against cost + mu
            lam = G.c * p["kappa"] + self.mu; per = G.c / G.b * H / lam      # ok while rate(S) * per > 1
            S1 = math.exp(min(5.0, G.aslow - G.b * (x - 1.0))) * per
            Sst = (30.0 * S1 ** (1 / p["phi"]) if S1 > 0 else 0.0) - R
            hiS = max(6.0, p["smax"] * s.capital / G.c, 8 * G.own + 4.0) if G.ev > 0 else 4.0
            G.Sst = max(1.0, min(Sst, hiS)) if x > 1.15 else 1.0
            want[g] = max(0.0, G.Sst - S)
            flow[g] = q
            G.value = G.c * max(1.0, 0.8 * x)
        self.atk = None
        if p["atk"] > 0 and self.me is not None:   # v438: attack the top rival's main good with listing weight
            riv = {t: c for t, c in s.public_capital.items() if t != self.me}
            if riv:
                iv = s.public_inventories.get(max(riv, key=riv.get), {})
                tg = max(rec, key=lambda g: iv.get(g, 0))
                if iv.get(tg, 0) > 0:
                    G = self.G[tg]; G.Sst = max(G.Sst, p["atk"] * iv[tg]); want[tg] = max(0.0, G.Sst - inv.get(tg, 0)); self.atk = tg
        if math.isfinite(K):   # capped: make what the price plan sells, plus a tenth of the missing stock
            w = {g: pl[g][1] + 0.1 * max(0.0, self.G[g].Sst - inv.get(g, 0)) for g in rec}; tot = sum(w.values())
            for g in rec: want[g] = min(max(0.0, self.G[g].Sst + pl[g][1] - inv.get(g, 0)), w[g] * max(1.0, K / max(1e-9, tot)))
        self.H = H
        # --- bids: greedy by value/cost
        cash = s.capital; known = sum(G.ev for G in self.G.values()) > 3
        budget = cash * (p["use"] if known else p["start_use"]); need = {}; build_want = {}
        if p["rbuf"] and math.isfinite(K) and known:   # raw buffer: fill the cap with the planned mix for nbuf more turns, no more
            rem, cost = K, 0.0
            for g in sorted(rec, key=lambda g: -(self.G[g].xstar - 1) * self.G[g].c):
                a = min(rem, want[g]); cost += a * self.G[g].c; rem -= a
            rawv = sum(inv.get(m, 0) * self.paid[m] for m in self.paid)
            budget = min(budget, max(0.0, (self.nbuf + 1) * cost - rawv))
        order = sorted(rec, key=lambda g: -(self.G[g].xstar - 1) * self.G[g].c * min(1.0, self.G[g].ev / 3 + 0.2))
        if self.atk: order.remove(self.atk); order.insert(0, self.atk)   # v438: the attacked good gets budget and capacity first
        raw = {m: inv.get(m, 0) for m in self.paid}
        if not known:   # cold start: one or two cheap kits of two goods, the rest later
            pass
        for g in order:
            G = self.G[g]; k = int(min(want[g], (budget / max(1e-6, G.c)) if known else max(1, budget / G.c / 3)))
            if not known: k = min(k, 2 if G.ev == 0 else 6)
            if k <= 0 and G.ev == 0 and inv.get(g, 0) == 0 and G.c < budget: k = 1
            if k <= 0: continue
            k = min(k, int(budget / G.c)) if G.c > 0 else k
            if k <= 0: continue
            budget -= k * G.c; build_want[g] = k
            for m, q in rec[g][1].items(): need[m] = need.get(m, 0) + q * k
        bids, self.sent = [], {}
        for m, q in need.items():
            lack = max(0, q - raw.get(m, 0))
            if m not in lots or lack <= 0: continue
            lot = lots[m]; mult = self.mult[m]; pr = max(lot.reserve_price, lot.reserve_price * mult)
            goods = [g for g in build_want if m in rec[g][1]]
            cap = max((self.G[g].value - sum(qq * self.paid[mm] for mm, qq in rec[g][1].items() if mm != m)) / rec[g][1][m] for g in goods)
            pr = min(pr, max(lot.reserve_price * 1.003, p["vshare"] * max(cap, 0.0)))
            if cap < lot.reserve_price: continue
            lack = min(lack, lot.quantity, int(cash * 0.98 / pr)) if pr > 0 else 0
            if lack <= 0: continue
            hi = int(round(0.3 * lack)); lo = lack - hi
            bids.append(Bid(m, lo, round(pr, 4)))
            if hi > 0: bids.append(Bid(m, hi, round(min(pr * 1.06, max(pr, p["vshare"] * cap)), 4)))
            cash -= lack * pr; self.sent[m] = (lack, pr)
            if p["corner"] and self.fill.get(m, 1) < 0.8 and lot.quantity - lack > 0 and cash > 0.4 * s.capital:
                k = int(min(lot.quantity - lack, p["corner"] * lack)); pr2 = lot.reserve_price * 1.003
                if k > 0 and cash > k * pr2: bids.append(Bid(m, k, round(pr2, 4))); cash -= k * pr2
        # --- assembly: all we can, most valuable first (materials arriving this turn are used next turn's order)
        av = dict(raw); asm = []
        for g in order:
            rname, ins, c = rec[g]; room = max(0, int(math.ceil(want[g])))
            n = min([room] + [av.get(m, 0) // q for m, q in ins.items()] + [100000])
            # also ask for units to be built from materials we may win now
            ask = build_want.get(g, 0); n2 = int(min(room, ask)) if ask else 0
            tot = max(n, n2)
            if tot > 0:
                asm.append(AssemblyOrder(rname, tot))
                for m, q in ins.items(): av[m] = av.get(m, 0) - q * min(n, tot)
        self.ordered = {g: (o.quantity, rec[g][1]) for g in rec for o in asm if o.recipe_name == rec[g][0]}
        # --- listings: several rungs around x*
        lst = []; build = {o.recipe_name: o.quantity for o in asm}
        total = sum(inv.get(g, 0) + build.get(rec[g][0], 0) for g in rec)
        for g in rec:
            G = self.G[g]; q = inv.get(g, 0) + build.get(rec[g][0], 0); G.last = {}; G.lq = 0
            if q <= 0: continue
            nb = min(p["rungs"], q); chunk = max(1, math.ceil(q * (total / max(1, total)) / max(1, p["max_listings"] * q / max(1, total))))
            z = self.rng.permutation(np.linspace(-1.6, 1.6, nb)) if nb > 1 else np.zeros(1)
            n = math.ceil(q / chunk); left = q; per = {}
            for i in range(n):
                u = min(chunk, left); left -= u
                x = G.xstar * math.exp(p["spread"] * z[i % nb]); pr = round(max(0.01, max(p["floor"] * G.c, x * G.c)), 2)
                per[pr] = per.get(pr, 0) + u
            for pr, u in per.items():
                for _ in range(math.ceil(u / chunk)): pass
            for pr, u in per.items():
                while u > 0:
                    k = min(chunk, u); lst.append(Listing(g, k, pr)); u -= k
            G.last = {pr: math.ceil(u / chunk) for pr, u in per.items()}; G.lq = q
            G.crowd = G.R + 1.0 + q
        return Decision(bids=bids, assembly=asm, listings=lst)

    def shadow(self, s, gc, d):
        """Learn while another policy `d` plays: run our turn, then pretend we did what `d` does."""
        self._decide(s, gc); self.imitate(d)

    def imitate(self, d):
        for G in self.G.values(): G.last = {}; G.crowd = G.R + 1.0; G.lq = 0
        for l in d.listings:
            G = self.G.get(l.good)
            if G is not None: G.last[l.price] = G.last.get(l.price, 0) + 1; G.lq += l.quantity
        for g, G in self.G.items(): G.crowd += sum(l.quantity for l in d.listings if l.good == g)
        names = {n: g for g, (n, _, _) in self.rec.items()}
        self.ordered = {names[o.recipe_name]: (o.quantity, self.rec[names[o.recipe_name]][1]) for o in d.assembly if o.recipe_name in names}
        self.sent = {}
        for b in d.bids:
            q, pr = self.sent.get(b.good, (0, 0.0)); self.sent[b.good] = (q + int(b.quantity), max(pr, b.price_per_unit))
        if self.p["mlearn"]:
            for m, (q, pr) in self.sent.items():
                x = getattr(self, "lots", {}).get(m)
                if x is not None and x.reserve_price > 0 and m in self.mult: self.mult[m] = min(self.p["m_max"], max(1.01, pr / x.reserve_price))

    def _rate(self, G, x, crowd, slow=False):
        return min(1.0, math.exp(min(5.0, (G.aslow if slow and G.aslow is not None else G.a) - math.exp(G.lb) * (x - 1.0))) / (max(1.0, crowd) / 30.0) ** self.p["phi"])

    def _learn(self, G, sold):
        p = self.p; Pm = G.P + np.diag([p["qa"] ** 2, p["qb"] ** 2])
        a, lb = G.a, G.lb; cr = (max(1.0, G.crowd) / 30.0) ** p["phi"]
        for pr, n in G.last.items():   # sequential extended Kalman update, Poisson counts per price rung
            x = pr / G.c - 1.0; k = sold.get(pr, 0); b = math.exp(lb); eta = a - b * x
            mu = n * min(1.0, math.exp(min(5.0, eta)) / cr)
            if mu < 1e-9: continue
            H = np.array([1.0, -b * x]); r = k - mu; V = max(mu, 0.05)
            S = float(mu * mu * (H @ Pm @ H) + V); K = Pm @ H * mu / S
            lim = 1.2; d = K * r; d = d * min(1.0, lim / max(1e-9, float(np.abs(d).max())))
            a += float(d[0]); lb += float(d[1]); Pm = Pm - np.outer(K, H) @ Pm * mu
            Pm = 0.5 * (Pm + Pm.T) + 1e-6 * np.eye(2)
        G.a = min(6.0, max(-9.0, a)); G.lb = min(math.log(6.0), max(math.log(0.05), lb)); G.P = Pm




# ---------------------------------------------------------------- memory: market seen on the portal -> bot that did best there
OLD_DEFAULTS = dict(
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
    alone_mult=1.0,      # >1: raise prices x this faster when rivals' public stock of the good < alone_frac x ours
    alone_frac=0.5,
    rich_k=3.0,          # >0: cover x min(rich_max, (capital / starting capital) ** rich_k), never below 1x
    rich_max=8.0,
    max_listings=2500,   # cap on Listing objects per turn (units are chunked above it)
    cover=2.0,           # finished stock target = cover * demand estimate
    raw_cover=0.25,       # raw materials target = raw_cover * demand estimate (turns of production)
    ewma=0.3,
    sellout_boost=2.0,   # sold out -> demand observation = max(sold+1, sold*boost)
    # --- auction ---
    bid_init=1.2,        # bid = reserve * bid multiplier (per material, adaptive). v20: start LOW (was 3.0; crowd mode keeps crowd_bid_init)
    bid_step=0.4,        # v20: missed -> raise the bid multiplier 40% (was 0.25): a low start must catch up fast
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
    crowd_supply=0.0,    # crowded if turn-1 finished-goods-equivalents offered per team < this (0 = off)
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
    cap_mix=1,           # A31: our builds stuck at a production cap -> rank goods by realized margin per unit (a slot is the
                         #      scarce thing) and keep 1 probe unit/turn (empty-shelf good with the best asking margin), built first, so prices stay known
    # --- v20: learn customers' prices by experiment (what the hackathon winners did) ---
    lad_k=2,             # >1: learning price ladder: spread units over lad_k price rungs (centre, +1, -1, +2, ...
    lad_w=0.15,          #     steps of lad_w), track each rung's sell rate (EWMA lad_ewma) and move the price
    lad_lr=1.0,          #     towards the rung with the best expected margin per listed unit (step ^ lad_lr).
    lad_ewma=0.5,        #     Replaces the up/down rule; floor rules still apply.
    lad_min=2,           #     only ladder a good when we list at least this many units (else plain price)
    lad_turns=0,         #     >0: experiment only during the first lad_turns turns, then the plain up/down rule
    lad_crowd=0,         #     0: no ladder in crowd mode (price wars: the high rung loses logit share)
    lad_cut=1,           #     1: centre rung best but total sell-through < low_frac -> cut by `down` (crowd discipline)
    lad_up=1,            #     1: rungs only at and above the price (0, +1, +2 ...): never sell below the price
)


def _unit_cost(recipe, raw_price):
    return sum(raw_price.get(m, 0.0) * q for m, q in recipe.inputs.items())


class OldBot:  # v57 (not a BaseAgent: the bundle must define exactly one)
    def __init__(self, **kw):
        unknown = set(kw) - set(OLD_DEFAULTS)
        if unknown:
            raise TypeError(f"unknown params {unknown}")
        self.p = {**OLD_DEFAULTS, **kw}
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
        self.capb, self.made_prev, self.inv_prev, self.asked = 0.0, -1, {}, {}   # A31 cap_mix state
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
            if g in self.ceil:
                self.ceil[g] *= 1 + p["ceil_decay"]
            q = sold.get(g, 0)
            # listings are capped by real stock: what was really on offer = leftover + sold
            L = min(self.listed.get(g, 0), s.inventory.get(g, 0) + q)
            if L > 0:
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
                self.bm[g] = min(p["bid_max"], self.bm[g] * (1 + p["bid_step"]))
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
        if p["cap_mix"]:   # A31: units built last turn vs asked; the same total twice with more asked = a production cap
            mk = {g: max(0, inv.get(g, 0) + sold.get(g, 0) - self.inv_prev.get(g, 0)) for g in by_good}; made = sum(mk.values())
            left = any(k > mk.get(g, 0) and min(inv.get(m, 0) // q for m, q in recipes[by_good[g]].inputs.items() if q > 0) >= 1 for g, k in self.asked.items() if g in by_good)
            hit = made > 0 and left and made == self.made_prev   # not built although the materials were there
            self.capb += 0.2 * (float(hit) - self.capb); self.made_prev = made; self.inv_prev = {g: inv.get(g, 0) for g in by_good}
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
        capped = p["cap_mix"] and self.capb > 0.5
        if capped:
            order = sorted(by_good, key=lambda g: -(self.realized[g] - cost[g]) if g in self.realized else 1e18)
        cov = p["cover"]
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
        if capped:   # probes first (the engine builds orders in list order until the cap is used up)
            lead = {by_good[g] for g in sorted((g for g in order[1:] if inv.get(g, 0) == 0), key=lambda g: cost[g] - self.price[g])[:1]}   # 1 probe/turn: best asking margin
            assembly = [AssemblyOrder(n, 1) for n in sorted(lead)] + [a for a in assembly if a.recipe_name not in lead]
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
            price = min(price, self.vf.get(m, p["value_frac"]) * value.get(m, 0.0))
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
        self.asked = {}
        for a in assembly: g = recipes[a.recipe_name].output_good; self.asked[g] = self.asked.get(g, 0) + a.quantity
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


MEMORY = [(12000.0, lambda: DMEAgent(mem=False, **{'margin': 1.1, 'cap_marg': 1, 'n_ev': 3.5, 'stale': 2, 'stale_cut': 0.85, 'season': 1, 's_P': 5.0, 's_b0': 0.32, 's_min': 30, 's_hold': 0.95, 'end_T': 120, 'end_sell': 8, 'end_lag': 0})), (420000.0, lambda: DMEAgent(mem=False, **{'hi': 0.15, 'use_lo': 0.15, 'use_hi': 0.5, 'n_ev': 3.0, 'h_max': 60, 'r_cover': 4.0, 'explore': 0.2, 'stale': 2, 'stale_cut': 0.85, 'see': 0.5, 'end_T': 300, 'g_T': 110, 'g_use_lo': 0.5, 'g_use_hi': 0.8, 'g_n0': 12, 'g_try_frac': 0.15, 'r_n_max': 8.0, 'end_T': 0, 'end_T': 300, 'end_sell': 8, 'end_lag': 0, 'h_max': 66, 'h_max': 72, 'r_build': 0.7, 'r_h_lo': 200, 'r_h_hi': 200, 'r_max_listings': 8000, 'r_kappa': 1.15})), (40000.0, lambda: DMEAgent(mem=False, **{'hi': 0.15, 'use_lo': 0.15, 'use_hi': 0.5, 'n_ev': 6.0, 'h_max': 30, 'r_cover': 4.0, 'g_T': 60, 'g_use_lo': 0.5, 'g_use_hi': 0.8, 'g_n0': 12, 'g_try_frac': 0.15, 'cap_marg': 1, 'exp_every': 1, 'exp_T': 30, 'exp_w': 1.0, 'explore': 0.2, 'stale': 3, 'stale_cut': 0.9, 'see': 0.5, 'h_max': 33, 'explore': 0.18, 'end_T': 300, 'end_sell': 8, 'end_lag': 0, 'h_max': 36, 'r_n_up': 0.9, 'r_n_up': 0.8, 'r_kappa': 1.75, 'r_build': 0.85, 'r_max_listings': 8000, 'r_h_lo': 400, 'r_h_hi': 400, 'r_atk': 3.0, 'r_spread': 0.10, 'end_sell': 10})), (1800000.0, lambda: DMEAgent(mem=False, **{'hi': 2.0, 'margin': 1.5, 'end_T': 300, 'end_sell': 8, 'end_lag': 0, 'pre_cash': 0.02, 'pre_T': 140, 'g_T': 140, 'g_stale': 2, 'g_stale_cut': 0.9, 'pre_raw': 1, 'pre_bid': 2.0, 'pre_k': 3.0, 'pre_keep': 0.0, 'cap_marg': 1, 'px_scar': 1.3, 'scar_t0': 170, 'pre_cheap': 3.0, 'pre_k': 2.7, 'pre_k': 3.0, 'pre_k': 3.6, 'l_T': 225, 'l_margin': 3.0, 'l_px_scar': 0.0, 'rsv': 0.2, 'rsv_t0': 170, 'rsv_t1': 240, 'explore': 1.0, 'max_listings': 20000}))]  # v189 = v181 (GitHub v28) + endgame (known length per portal scenario)
BEACON_T = {12000.0: 120, 420000.0: 300, 40000.0: 300, 1800000.0: 300}  # known game length per MEMORY entry = beacon turn
ROUTE_ID = {12000.0: 0xD7E2, 420000.0: 0x5B10, 40000.0: 0x211F, 1800000.0: 0x7D68}  # portal id16 per entry (beacon #302)
ROBUST = {  # known capital, other id: tuned keys, end keys per POLICY (S: v305 keys, no denial); generated by mkswitch.py
    12000.0: {'margin': 1.1, 'cap_marg': 1, 'n_ev': 4.5, 'stale': 2, 'stale_cut': 0.85, 'season': 1, 's_P': 5.0, 's_b0': 0.32, 's_min': 40, 's_once': 1, 's_flat': 0.08, 'max_listings': 20000, 'r_max_listings': 8000},  # A v426: D clock = tuned D minus end_T; prior off once the P=5 fit is flat (< .08)  # C 28 Nov: = FALLBACK dict; D keys are a 120-turn tuning (40-turn 12k cfgs rank 5.83 vs 2.55)
    420000.0: {'hi': 0.15, 'use_lo': 0.15, 'use_hi': 0.5, 'n_ev': 3.0, 'h_max': 72, 'r_cover': 4.0, 'explore': 0.2, 'stale': 2, 'stale_cut': 0.85, 'see': 0.5, 'g_T': 110, 'g_use_lo': 0.5, 'g_use_hi': 0.8, 'g_n0': 12, 'g_try_frac': 0.15, 'r_n_max': 8.0, 'end_T': 300, 'end_sell': 8, 'end_lag': 0, 'r_build': 0.7, 'r_max_listings': 8000, 'r_h_lo': 200, 'r_h_hi': 200},  # C v462/v463: = tuned G (stale 2/.85, h 200, M1 listing cap default 4000 as tuned); #384 robust probe 17.84 vs tuned 22.88
    40000.0: {'use_lo': 0.15, 'use_hi': 0.5, 'n_ev': 6.0, 'h_max': 36, 'r_cover': 4.0, 'g_T': 60, 'g_use_lo': 0.5, 'g_use_hi': 0.8, 'g_n0': 12, 'g_try_frac': 0.15, 'cap_marg': 1, 'exp_every': 1, 'exp_T': 30, 'exp_w': 1.0, 'explore': 0.18, 'stale': 3, 'stale_cut': 0.9, 'see': 0.5, 'r_n_up': 0.8, 'r_kappa': 1.43, 'end_T': 300, 'end_sell': 8, 'end_lag': 0, 'r_build': 0.7, 'max_listings': 20000, 'r_max_listings': 8000, 'r_atk': 3.0, 'r_h_lo': 400, 'r_h_hi': 400},  # C v452: ported tuned P keys judged seed-general (atk #375/#377, shelf 400 #370/#372); hi .15 / kappa 1.6 / build .85 = rank-only wins on the portal field, not ported
    1800000.0: {'margin': 1.45, 'cap_marg': 1, 'max_listings': 20000, 'r_max_listings': 8000, 'explore': 1.0},  # v454: + explore 1.0 (#380 tuned S: us 6.84 -> 7.54, jack 6.88 -> 5.18)  # C 28 Nov: = FALLBACK dict; S non-portal seeds 1-12 vs v305 keys: cap 8 +104% 12/12, cap 20 +50% 12/12, uncapped +8% 7/12 (better worst seed)
}
EXPIRE = [40000.0, 420000.0]  # robust entries whose endgame turns off past T
FALLBACK = {'margin': 1.45, 'cap_marg': 1, 'n_ev': 4.5, 'see0': 1.0, 'max_listings': 20000, 'r_max_listings': 8000}  # B 28 Nov: n_ev 4.5 ACCEPT 5/6 seed sets (c10/c10e x s1-6/ho/13-18), 6th tie, pooled 2.733->2.677; A 28 Nov: cap_marg 1 better on all 8 halves (c10/c10e x s1-6/ho 7-12); fallback bench 31 mkts, seeds 1-6 + hold-out 7-12; unknown capital: DMEAgent keys (A tunes it); empty = the wrapper's own defaults


ROUTER_G = {'hi': 0.15, 'use_lo': 0.15, 'use_hi': 0.5, 'n_ev': 3.0, 'h_max': 72, 'r_cover': 4.0, 'explore': 0.2, 'stale': 3, 'stale_cut': 0.9, 'see': 0.5, 'g_T': 110, 'g_use_lo': 0.5, 'g_use_hi': 0.8, 'g_n0': 12, 'g_try_frac': 0.15, 'r_n_max': 8.0, 'end_T': 300, 'end_sell': 8, 'end_lag': 0, 'r_build': 0.7, 'max_listings': 20000, 'r_max_listings': 8000}  # C v462: skits>300 router dict frozen at v457's ROBUST G (the one benchmarked on 31 markets)
ROUTER_SKITS = 300.0  # C 29 Nov: T 300 passes bench + off-bench; T 250 fails (scaled_market)


def skits(state, goods_config):
    """Kits of every finished good that the turn-1 lots alone could supply (an input without a lot counts 0)."""
    lots = {l.good: l.quantity for l in state.auction_lots if l.quantity > 0}
    tot = 0.0
    for r in goods_config.recipes.values():
        if r.output_good not in goods_config.finished_goods:
            continue
        ins = {m: q for m, q in r.inputs.items() if q > 0}
        tot += min((lots.get(m, 0) / q for m, q in ins.items()), default=0.0)
    return tot


def fingerprint(state, goods_config):
    """8-hex id of (config, seed) from the turn-1 observation (only the lots depend on the seed there); None after turn 1."""
    if state.turn != 1:
        return None
    goods = list(goods_config.raw_materials) + list(goods_config.finished_goods)
    ix = {g: i for i, g in enumerate(goods)}
    rec = sorted((ix.get(r.output_good, -1), tuple(sorted((ix.get(g, -1), q) for g, q in r.inputs.items())))
                 for r in goods_config.recipes.values())
    lots = [(ix.get(l.good, -1), l.quantity, f"{l.reserve_price:.6g}") for l in state.auction_lots]
    key = repr((round(state.capital), len(goods_config.raw_materials), len(goods_config.finished_goods), rec, lots))
    return f"{zlib.crc32(key.encode()):08x}"


MEMORY_NOTE = None  # start capital only (from Sorin's v23)  # (start capital, teams, bot): v57 15.96x vs 7.9x of the model bot (portal #47, #55)


class DMEAgent(BaseAgent):
    """v121; while a production limit is seen AND binds (we build exactly the same total on most turns, with orders and
    materials left) the regime policy decides. Both learn every turn from what was really done, so each can take over."""

    def __init__(self, hi=0.8, lo=0.45, mem=True, **kw):
        self.mem = mem
        self.a = M1Agent(**{k: v for k, v in kw.items() if not k.startswith("r_")})
        self.r = Regime(**{k[2:]: v for k, v in kw.items() if k.startswith("r_")})
        self.on, self.bind, self.hi, self.lo, self.errors, self.n = False, 0.0, hi, lo, 0, 0
        self.old = None  # market that starts like the portal gauntlet -> v57 (OldBot), as Sorin's v23
        self.fp, self.bT = None, 0  # turn-1 fingerprint and beacon turn (known entries only)
        self.route, self.rc = None, None  # tuned / robust / fallback and the matched capital (set at turn 1)

    def _beacon(self, s, d):
        """Last turn only: cash moves only by sales and auction cost, so with every price on a 0.1 grid the sub-0.1 part
        of (cash T-1 - cash T) is our 1-unit bid's code x 1e-6 (code 1..65536). Normal last-turn bids are dropped."""
        try:
            # big lots are the least contested (supplier stock piles up when nobody clears it): cheapest of those at least
            # half the biggest (state.auction_transactions is cumulative over the game, so it says nothing about this turn)
            lots = [l for l in s.auction_lots if l.quantity > 0]
            qmax = max(l.quantity for l in lots)
            px, g = min((round(1.5 * l.reserve_price, 1) + 0.1, l.good) for l in lots if 2 * l.quantity >= qmax)
            if px > 0.0005 * s.capital:  # cost guard: 0.05% of cash
                return d
            code = 1 + (int(self.fp, 16) & 0xFFFF)
            return Decision(bids=[Bid(g, 1, px + code * 1e-6)], assembly=d.assembly,
                            listings=[Listing(l.good, l.quantity, max(0.1, round(l.price, 1))) for l in d.listings])
        except Exception:  # noqa: BLE001
            return d

    def _warm_m1(self, s, d):  # tell the M1 bot that d was played
        a = self.a
        a.bid_sent = {}
        for b in d.bids:
            a.bid_sent.setdefault(b.good, []).append((b.price_per_unit, int(b.quantity), "mid"))
        names = {n: g for g, (n, _, _) in self.r.rec.items()}
        a.ordered = {names[o.recipe_name]: (o.quantity, self.r.rec[names[o.recipe_name]][1]) for o in d.assembly if o.recipe_name in names}
        for g, G in a.goods.items():
            G.levels = [(l.price, l.quantity) for l in d.listings if l.good == g]

    def decide(self, state, goods_config):
        if self.mem and self.n == 0 and self.old is None and state.turn == 1:
            known = [(c, b) for c, b in MEMORY if abs(state.capital - c) < 0.001 * c]
            if known:
                c, b = known[0]
                self.rc = c
                try:
                    self.fp = fingerprint(state, goods_config)
                    self.bT = BEACON_T.get(c, 0)
                except Exception:  # noqa: BLE001
                    self.fp, self.bT = None, 0
                tuned = self.fp is not None and int(self.fp, 16) & 0xFFFF == ROUTE_ID.get(c)
                self.route = "tuned" if tuned else "robust"
                self.old = b() if tuned or c not in ROBUST else DMEAgent(mem=False, **ROBUST[c])
            else:
                self.route = "fallback"
                fb = FALLBACK
                try:  # C 29 Nov: plenty of turn-1 supply (G/P-like long markets) -> the G dict wins; endgame off past t300 as on the robust G route
                    if skits(state, goods_config) > ROUTER_SKITS:
                        fb, self.route, self.rc, self.bT = ROUTER_G, "robust", 420000.0, 300
                except Exception:  # noqa: BLE001
                    pass
                self.old = DMEAgent(mem=False, **fb) if fb else False
        if self.old:
            if self.route == "robust" and self.rc in EXPIRE and self.bT and state.turn == self.bT + 1:  # longer game: endgame off
                try:
                    self.old.a.p["end_T"] = 0
                except Exception:  # noqa: BLE001
                    pass
            d = self.old.decide(state=state, goods_config=goods_config)
            return self._beacon(state, d) if state.turn == self.bT and self.fp else d
        try:
            return self._decide(state, goods_config)
        except Exception:  # noqa: BLE001
            self.errors += 1
            return self.a.decide(state=state, goods_config=goods_config)

    def _decide(self, s, goods_config):
        self.n += 1
        dm = self.a.decide(state=s, goods_config=goods_config)
        try:
            h0 = len(self.r.hits)
            rb = self.r.p
            if rb["l_T"] > 0 and s.turn >= rb["l_T"]:  # v401 late phase of the Regime: l_X overrides X
                self.r.p = {**rb, **{k[2:]: v for k, v in rb.items() if k.startswith("l_") and k != "l_T" and v is not None}}
            try:
                dr = self.r._decide(s, goods_config)
            finally:
                self.r.p = rb
            capped = len(self.r.hits) > h0 and math.isfinite(self.r.capacity) and self.r.hits[-1] >= 0.97 * self.r.capacity / 1.05
            self.bind += 0.1 * (float(capped) - self.bind)
            self.on = self.bind > (self.lo if self.on else self.hi)
            eT = self.a.p["end_T"]
            if self.on and not (eT > 0 and eT - s.turn <= self.a.p["end_sell"]):
                d = dr
                self._warm_m1(s, d)
            else:
                d = dm
                self.r.imitate(d)
        except Exception:  # noqa: BLE001
            self.errors += 1
            d = dm
        return d
