"""Procedural scenario generator: many plausible "secret scenario" variants built from the official configs.

`generate(k)` -> (EnvironmentConfig, turns). Same k = same scenario (seeded). Used by the bench as `gen0`, `gen1`, ...
Judges' hints (18 Nov): 4 private scenarios, not default/scaled, recipes "maybe similar"; hints of scarce materials,
few customers, poor/rich customers. So the generator mostly perturbs the default market, sometimes renames the goods
or invents a new product structure, and varies every knob the config exposes.

  uv run python tools/dme_scenarios.py 12      # print a summary of gen0..gen11
"""

from __future__ import annotations

import math
import random
import sys
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dme_simulator.config import (  # noqa: E402
    GoodsConfig,
    RecipeConfig,
    SegmentConfig,
    SupplierAdaptationConfig,
    SupplierConfig,
    load_config,
)

RAW_NAMES = ["ORE", "GLASS", "CELL", "FABRIC", "RESIN", "WIRE", "LENS", "MOTOR", "SENSOR", "PANEL"]
FIN_NAMES = ["KNIFE", "LAMP", "ROBOT", "DRONE", "WATCH", "SPEAKER", "BIKE", "CAMERA", "KETTLE", "TOY"]


def _logu(r, lo, hi):
    return math.exp(r.uniform(math.log(lo), math.log(hi)))


def _supplier(r, base: SupplierConfig, vol: float, price: float) -> SupplierConfig:
    j = _logu(r, 0.7, 1.4)
    lo = max(0, round(base.production_min * vol * j))
    hi = max(lo, round(base.production_max * vol * j))
    cap = max(hi, round((base.stock_capacity or 5 * hi) * vol * j))
    ad = base.adaptation
    if r.random() < 0.25:
        ad = replace(ad, enabled=False)
    return replace(base, production_min=lo, production_max=hi, stock_capacity=cap,
                   base_price=round(base.base_price * price * _logu(r, 0.75, 1.33), 2),
                   price_stock_factor=round(base.price_stock_factor * r.uniform(0.5, 1.5), 3),
                   adaptation=ad)


def _new_goods(r, n_raw, n_fin, default_cfg):
    """Invent materials, products, recipes and customer segments."""
    raws = r.sample(RAW_NAMES, n_raw)
    fins = r.sample(FIN_NAMES, n_fin)
    tmpl = list(default_cfg.suppliers.values())
    sup = {}
    for m in raws:
        b = r.choice(tmpl)
        sup[m] = replace(b, base_price=round(_logu(r, 4, 40), 2))
    recipes = {}
    for g in fins:
        k = r.randint(1, min(4, n_raw))
        ins = {m: r.choice([1, 1, 1, 2, 2, 3]) for m in r.sample(raws, k)}
        recipes["R_" + g] = RecipeConfig(g, ins)
    cost = {g: sum(sup[m].base_price * q for m, q in recipes["R_" + g].inputs.items()) for g in fins}
    segs = {}
    names = ["LOW", "MID", "TOP"][: r.randint(1, 3)]
    shares = [r.uniform(0.2, 1.0) for _ in names]
    for i, sname in enumerate(names):
        wants = r.sample(fins, r.randint(1, len(fins)))
        lvl = [1.5, 3.0, 6.0][i] * _logu(r, 0.6, 1.6)
        wtp = {}
        for g in wants:
            lo = cost[g] * lvl * r.uniform(0.6, 1.0)
            wtp[g] = (round(lo, 1), round(lo * r.uniform(1.3, 2.2), 1))
        segs[sname] = SegmentConfig(shares[i], {g: float(r.randint(1, 3)) for g in wants}, wtp)
    goods = GoodsConfig(raws, fins, recipes)
    return goods, sup, segs


def generate(k: int):
    r = random.Random(1000 + k)
    default = load_config(ROOT / "config/default.yaml")
    base = default
    kind = r.choices(["perturb", "rename", "new"], weights=[0.55, 0.2, 0.25])[0]

    vol = _logu(r, 0.15, 3.0)       # material volume vs default (0.15 = scarce, 3 = abundant)
    price = None                    # material price level: set below, tied to willingness to pay
    cust = _logu(r, 0.25, 3.0)      # customers vs default
    wtp = _logu(r, 0.35, 2.5)       # willingness to pay level
    # organisers design playable markets: material prices follow customers' budgets (margin factor 0.4x-2x of default)
    price = wtp * _logu(r, 0.5, 2.0)
    beta = _logu(r, 0.003, 0.05)    # price sensitivity
    turns = r.choice([20, 25, 30, 35, 40, 40, 50, 60])
    capital = round(12000 * _logu(r, 0.25, 5.0), -2)

    if kind == "new":
        goods, sup, segs = _new_goods(r, r.randint(2, 5), r.randint(2, 6), default)
        sup = {m: _supplier(r, s, vol, price) for m, s in sup.items()}
    else:
        goods, sup, segs = base.goods, dict(base.suppliers), dict(base.consumer_market.segments)
        sup = {m: _supplier(r, s, vol, price) for m, s in sup.items()}
        new_segs = {}
        for name, sg in segs.items():
            w = {g: (round(a * wtp * r.uniform(0.8, 1.25), 1), round(b * wtp * r.uniform(0.8, 1.25), 1))
                 for g, (a, b) in sg.willingness_to_pay.items()}
            w = {g: (min(a, b - 1), b) for g, (a, b) in w.items()}
            pref = {g: max(0.2, v * r.uniform(0.5, 1.5)) for g, v in sg.preferences.items()}
            new_segs[name] = SegmentConfig(sg.share * r.uniform(0.5, 1.5), pref, w)
        segs = new_segs
        if r.random() < 0.3:  # tweak one recipe
            rec = dict(goods.recipes)
            n = r.choice(list(rec))
            ins = dict(rec[n].inputs)
            m = r.choice(goods.raw_materials)
            ins[m] = max(1, ins.get(m, 0) + r.choice([-1, 1, 1, 2]))
            rec[n] = RecipeConfig(rec[n].output_good, ins)
            goods = GoodsConfig(goods.raw_materials, goods.finished_goods, rec)
        if kind == "rename":
            rm = dict(zip(goods.raw_materials, r.sample(RAW_NAMES, len(goods.raw_materials))))
            fm = dict(zip(goods.finished_goods, r.sample(FIN_NAMES, len(goods.finished_goods))))
            goods = GoodsConfig([rm[m] for m in goods.raw_materials], [fm[g] for g in goods.finished_goods],
                                {"R_" + fm[rc.output_good]: RecipeConfig(fm[rc.output_good],
                                                                       {rm[m]: q for m, q in rc.inputs.items()})
                                 for rc in goods.recipes.values()})
            sup = {rm[m]: s for m, s in sup.items()}
            segs = {n: SegmentConfig(sg.share, {fm[g]: v for g, v in sg.preferences.items()},
                                     {fm[g]: v for g, v in sg.willingness_to_pay.items()}) for n, sg in segs.items()}

    # official validation: shares sum to 1, every finished good wanted by some segment
    covered = {g for sg in segs.values() for g in sg.preferences}
    for g in goods.finished_goods:
        if g not in covered:
            n = r.choice(list(segs))
            sg = segs[n]
            ref = max(b for _, b in sg.willingness_to_pay.values())
            segs[n] = SegmentConfig(sg.share, {**sg.preferences, g: 1.0},
                                    {**sg.willingness_to_pay, g: (round(ref * 0.5, 1), round(ref, 1))})
    tot = sum(sg.share for sg in segs.values())
    segs = {n: replace(sg, share=sg.share / tot) for n, sg in segs.items()}
    if abs(sum(sg.share for sg in segs.values()) - 1) > 1e-9:
        n0 = next(iter(segs))
        segs[n0] = replace(segs[n0], share=segs[n0].share + 1 - sum(sg.share for sg in segs.values()))
    bc = max(2, round(base.consumer_market.base_customers * cust))
    cm = replace(base.consumer_market, base_customers=bc,
                 amplitude=min(bc - 1, round(bc * r.uniform(0.0, 0.5))),
                 period_divisor=round(r.uniform(3.0, 8.0), 1), price_sensitivity_beta=round(beta, 4), segments=segs)
    cap = None if r.random() < 0.7 else r.randint(2, 10)
    inv = {}
    if r.random() < 0.2:
        inv = {m: r.randint(2, 20) for m in goods.raw_materials}
    cfg = replace(base, turns=turns, goods=goods, suppliers=sup, consumer_market=cm,
                  production=replace(base.production, capacity_per_turn=cap),
                  initial_state=replace(base.initial_state, starting_capital=capital, initial_inventory=inv),
                  agents=replace(base.agents, observe_all_transactions=r.random() < 0.2))
    cfg.validate()
    return cfg, turns


def describe(k: int) -> str:
    c, t = generate(k)
    cm = c.consumer_market
    vol = sum((s.production_min + s.production_max) / 2 for s in c.suppliers.values())
    return (f"gen{k}: {len(c.goods.raw_materials)} raw / {len(c.goods.finished_goods)} goods, turns {t}, "
            f"cash {c.initial_state.starting_capital:.0f}, supply {vol:.0f}/turn, customers {cm.base_customers}"
            f"+-{cm.amplitude}, beta {cm.price_sensitivity_beta}, cap {c.production.capacity_per_turn}, "
            f"openbook {c.agents.observe_all_transactions}")


if __name__ == "__main__":
    for k in range(int(sys.argv[1]) if len(sys.argv) > 1 else 12):
        print(describe(k))
