"""Generate stress-test market configs in config/custom/ (official config/*.yaml stay untouched).

Each scenario = config/default.yaml + a few edits. Run: uv run python tools/make_configs.py
Use in the bench: --scen x_scarce,x_huge,...   (name = file name without .yaml)
Use with the official CLI: uv run dme-sim --config config/custom/x_scarce.yaml
"""

from __future__ import annotations

import copy
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = yaml.safe_load((ROOT / "config/default.yaml").read_text(encoding="utf-8"))
OUT = ROOT / "config/custom"


def sup_scale(c, k, goods=None, cap=True):
    """Multiply supplier production (and stock capacity) by k."""
    for g, s in c["suppliers"].items():
        if goods is None or g in goods:
            s["production_min"] = max(1, int(round(s["production_min"] * k)))
            s["production_max"] = max(s["production_min"], int(round(s["production_max"] * k)))
            if cap:
                s["stock_capacity"] = max(2, int(round(s["stock_capacity"] * k)))


def wtp_scale(c, k):
    for seg in c["consumer_market"]["segments"].values():
        seg["willingness_to_pay"] = {g: [lo * k, hi * k] for g, (lo, hi) in seg["willingness_to_pay"].items()}


def make():
    S = {}

    # --- supply side ---------------------------------------------------------------------------------------------
    c = copy.deepcopy(BASE)  # every material ~1/4 of default, suppliers do not ramp up
    sup_scale(c, 0.25)
    for s in c["suppliers"].values():
        s["adaptation"]["enabled"] = False
    S["x_scarce"] = ("Limited resources: suppliers produce ~1/4 of default and never adapt", c)

    c = copy.deepcopy(BASE)  # one bottleneck material: DISPLAY 1/6, CHIP 3x (unbalanced supply)
    sup_scale(c, 1 / 6, ["DISPLAY"])
    sup_scale(c, 3.0, ["CHIP"])
    S["x_bottleneck"] = ("Unbalanced supply: DISPLAY ~1/6 of default, CHIP 3x (phones/laptops/tablets choke)", c)

    c = copy.deepcopy(BASE)  # glut: 4x supply, low price floors -> materials nearly free
    sup_scale(c, 4.0)
    for s in c["suppliers"].values():
        s["price_floor_multiplier"] = 0.25
    S["x_glut"] = ("Material glut: 4x supply, reserve can fall to 25% of base (cheap inputs, price war on goods)", c)

    c = copy.deepcopy(BASE)  # expensive materials, thin margins
    for s in c["suppliers"].values():
        s["base_price"] *= 4
    wtp_scale(c, 0.8)
    S["x_thin"] = ("Thin margins: materials 4x dearer, customers pay 20% less", c)

    # --- demand side ---------------------------------------------------------------------------------------------
    c = copy.deepcopy(BASE)  # huge market: 6x customers, 4x supply, more cash
    c["consumer_market"]["base_customers"] = 150
    c["consumer_market"]["amplitude"] = 40
    sup_scale(c, 4.0)
    c["initial_state"]["starting_capital"] = 30000.0
    S["x_huge"] = ("Huge market: 150 +-40 customers/turn, 4x supply, 30k starting cash", c)

    c = copy.deepcopy(BASE)  # huge demand but default supply -> the auction is the battleground
    c["consumer_market"]["base_customers"] = 120
    c["consumer_market"]["amplitude"] = 30
    S["x_hungry"] = ("Demand >> supply: 120 customers/turn on default supply (sellers' market)", c)

    c = copy.deepcopy(BASE)  # premium-heavy: rich segment dominates
    segs = c["consumer_market"]["segments"]
    segs["BUDGET"]["share"], segs["MAINSTREAM"]["share"], segs["PREMIUM"]["share"] = 0.1, 0.2, 0.7
    S["x_premium"] = ("Unbalanced demand: 70% premium customers (laptops/consoles), 10% budget", c)

    c = copy.deepcopy(BASE)  # budget-heavy: cheap goods only
    segs = c["consumer_market"]["segments"]
    segs["BUDGET"]["share"], segs["MAINSTREAM"]["share"], segs["PREMIUM"]["share"] = 0.85, 0.12, 0.03
    S["x_budget"] = ("Unbalanced demand: 85% budget customers (smartwatches/phones), 3% premium", c)

    c = copy.deepcopy(BASE)  # one-product market
    for seg in c["consumer_market"]["segments"].values():
        seg["preferences"] = {"PHONE": 1}
        seg["willingness_to_pay"] = {"PHONE": seg["willingness_to_pay"].get("PHONE", [200.0, 400.0])}
    c["goods"]["finished_goods"] = ["PHONE"]
    c["goods"]["recipes"] = {"RECIPE_PHONE": c["goods"]["recipes"]["RECIPE_PHONE"]}
    S["x_monogood"] = ("Single product: PHONE is the only good; every team fights over the same customers", c)

    c = copy.deepcopy(BASE)  # boom and bust: customers swing 0..55, fast cycle
    c["consumer_market"]["base_customers"] = 28
    c["consumer_market"]["amplitude"] = 27
    c["consumer_market"]["period_divisor"] = 2.0
    S["x_boombust"] = ("Boom/bust: customers swing ~1..55 per turn on a fast cycle (stock timing matters)", c)

    c = copy.deepcopy(BASE)  # very price-sensitive customers
    c["consumer_market"]["price_sensitivity_beta"] = 0.05
    S["x_pricewar"] = ("Very price-sensitive customers (beta 0.05): cheapest listing takes almost everything", c)

    c = copy.deepcopy(BASE)  # price barely matters
    c["consumer_market"]["price_sensitivity_beta"] = 0.001
    S["x_loyal"] = ("Price-insensitive customers (beta 0.001): high prices barely lose share", c)

    c = copy.deepcopy(BASE)  # luxury niche: few customers, very high WTP
    c["consumer_market"]["base_customers"] = 8
    c["consumer_market"]["amplitude"] = 3
    wtp_scale(c, 3.0)
    S["x_luxury"] = ("Luxury niche: 8 customers/turn, willingness to pay x3", c)

    # --- production / horizon / money ----------------------------------------------------------------------------
    c = copy.deepcopy(BASE)
    c["production"]["capacity_per_turn"] = 3
    S["x_tightcap"] = ("Tight factory: at most 3 units built per team per turn", c)

    c = copy.deepcopy(BASE)
    c["turns"] = 80
    S["x_long"] = ("Long game: 80 turns (suppliers adapt, prices settle)", c)

    c = copy.deepcopy(BASE)
    c["initial_state"]["starting_capital"] = 150000.0
    S["x_whale"] = ("Rich teams: 150k starting cash (anyone can hoard the whole auction)", c)

    c = copy.deepcopy(BASE)
    c["initial_state"]["starting_capital"] = 12000.0
    c["initial_state"]["initial_inventory"] = {"PHONE": 10, "LAPTOP": 5, "CHIP": 20, "DISPLAY": 10}
    S["x_headstart"] = ("Everyone starts with stock (10 phones, 5 laptops, some parts)", c)

    c = copy.deepcopy(BASE)
    c["agents"]["observe_all_transactions"] = True
    sup_scale(c, 0.5)
    c["consumer_market"]["base_customers"] = 15
    S["x_openlean"] = ("All transactions visible + half supply + 15 customers (transparent, tight market)", c)

    # --- different goods / recipes -------------------------------------------------------------------------------
    c = copy.deepcopy(BASE)  # deep recipes: everything needs many units
    for r in c["goods"]["recipes"].values():
        r["inputs"] = {m: q * 2 for m, q in r["inputs"].items()}
    wtp_scale(c, 1.6)
    S["x_deeprecipe"] = ("Deep recipes: every recipe needs 2x the inputs, customers pay 1.6x", c)
    return S


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (desc, cfg) in make().items():
        cfg["output"]["directory"] = f"outputs/{name}"
        cfg["output"]["render_plots"] = False
        text = f"# {desc}\n# Generated by tools/make_configs.py from config/default.yaml - edit the script, not this file.\n"
        text += yaml.safe_dump(cfg, sort_keys=False, default_flow_style=None, width=120)
        (OUT / f"{name}.yaml").write_text(text, encoding="utf-8")
        print(f"{name:14s} {desc}")


if __name__ == "__main__":
    main()
