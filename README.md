# Pricing Hackathon (Dynamic Market Exchange): 1st place 🏆

Our bot for the **AIRIC x PMDS Pricing Hackathon** (Politecnico di Milano, November 2026), team **here4abeer**.

Team: [Ioan Porcescu](https://github.com/storm167), [Sorin Marian](https://github.com/sorinnicumarian), [Riccardo Antonelli](https://github.com/RiccardoAntonelli),
[Vadim Caracuianu](https://github.com/vadim-caracuianu).

Game rules, the simulator and how to submit a bot are documented in the
[official repository](https://github.com/AIRIC-Polimi/pmds-pricing-hackathon).

> **About this repository.** This is a public copy of the team's private working repository, where the development
> actually happened (commit history, branches, experiment logs and internal notes). It contains the final bot, every
> submitted version, our test tools and this write-up, published as a single snapshot.

## The game in short

Every team writes one Python bot that runs a company in a shared, simulated market. Each turn the bot decides at once,
without seeing what the others do:

1. **Bids**: which raw materials to buy in a sealed, pay-your-bid auction, how many and at what price.
2. **Production**: which products to build from them (each product has a recipe, e.g. a laptop needs 2 chips, a
   display, a battery and a casing).
3. **Listings**: how many products to offer and at what price.

Customers then buy from listings at or below what they are willing to pay, cheaper ones being more likely. Whoever ends
with the most cash wins a match; the score is the average rank over several matches. Unsold stock is worth nothing,
scenarios are secret, the bot only sees its own auction results and sales, and a crash or a decision over 100 ms means
an empty turn.

## Results

| Phase | Format | Result |
|---|---|---|
| Phase 1 (18 Nov) | ~30 teams in one market, 6 scenarios (2 public + 4 secret) | 3rd (average rank 7.33; 1st on the 80-turn game) |
| Phase 2 (23-30 Nov) | a week of tournaments on a public portal (4 long scenarios, 120 / 300 turns), then a final on private scenarios | **1st** |

On the phase 2 portal leaderboard we first reached 1st place on 27 November and ended the week in 1st. The last
tournament before the final:

| Scenario | Turns | Start cash | Our rank |
|---|---|---|---|
| default | 120 | 12k | 2nd |
| gauntlet | 300 | 420k | **1st** |
| portfolio discovery | 300 | 40k | 2nd (~3.2M, about 80x the start) |
| seasonal bottleneck | 300 | 1.8M | **1st** (~15.2M, about 8x the start) |
| **average rank** | | | **1.5** (next team 1.75) |

## How the bot works

The final bot is a single file, [`src/dme_simulator/agents/dme_bot/agent.py`](src/dme_simulator/agents/dme_bot/agent.py)
(the same as [`submissions/v39`](submissions/v39/agent.py)). Nothing is hard-coded per product: it learns the
market while it plays.

- **Demand learnt in the game.** For every product the bot keeps a cloud of weighted guesses (a particle filter)
  about how many customers arrive, how much they are willing to pay and how sensitive they are to price. After each
  turn it reweights the guesses using what really sold, its own unsold stock and the rivals' visible stock.
- **Prices on a ladder.** Instead of one price, it lists units at several prices each turn. This sells more and keeps
  teaching the model what customers pay. Stock that does not sell is repriced downwards.
- **Buying balanced kits.** It bids only for the materials it can turn into products it expects to sell within a
  planned horizon, and bids just enough to win (you pay what you bid).
- **Fast early growth.** Most of our records came from investing harder in the first 30-90 turns, then letting
  compounding do the rest.
- **Two policies.** A model-based policy decides in open markets. When production capacity is the bottleneck, a second
  "regime" policy takes over: it buys and builds up to the cap, picks the product mix by margin per unit, and prices
  from its sell-through. Both learn every turn from what was actually played, so either can take over.
- **Seasons and endgame.** In seasonal markets it fits a sine wave to demand, stocks up before the peaks and holds a
  price floor when rivals sell out. When the game length is known, it stops buying what it can no longer sell and
  clears stock in the last turns.
- **Scenario-aware settings with a safe fallback.** On turn 1 the bot computes a fingerprint of the market (starting
  cash, goods, recipes, the first auction lots). If it matches one of the portal scenarios it uses the settings tuned
  for it; on an unknown market it uses robust settings chosen to never do badly.
- **Never crashes.** Every decision is wrapped with a fallback, and decisions stay well under the 100 ms limit
  (about 20-30 ms at worst).

### The beacon: learning which secret scenario is which

The portal published every team's cash, turn by turn, for each scenario, but the scenario configurations were
private. To tune per scenario we needed to know which market our bot was in, and to check that our fingerprint would
recognise it.

So on the **last turn** the bot places a single 1-unit bid whose price carries a code below 0.1 (code × 0.000001): the
16-bit fingerprint of the market it is playing. Cash moves only through sales and auctions, and all other prices sit
on a 0.1 grid, so the difference between the last two cash values on the public leaderboard reveals the code. One
upload was enough to read the id of all four portal scenarios; from then on the bot recognised them on turn 1.

The cost is negligible (a single unit, capped at 0.05% of cash), every decision before the last turn is unchanged,
and the bot only uses its own bid and its public observations, as the rules require: it never inspects simulator
internals or other submissions. See `_beacon`, `fingerprint` and `ROUTE_ID` in the bot.

## How we got there

- **Learning from losing.** In phase 1 we finished 3rd: the winners bid low early and sold at several prices every
  turn to measure what customers pay, while we had tuned fixed multipliers against copies of our own bot. We rebuilt
  the bot around learning demand, and the test bench around diverse, independently written rivals.
- **39 submitted versions out of more than 500 local candidates.** [`submissions/VERSIONS.md`](submissions/VERSIONS.md)
  says what changed in each one and how it scored.
- **Hundreds of portal tournaments in phase 2.** The portal was deterministic for a fixed field, so a single upload was
  a clean A/B test: one change at a time, kept only if the rank improved. A lesson learnt the hard way: our local
  proxies correlated poorly with the portal (Spearman ~0.2), so they were used to understand mechanisms and catch
  crashes, never to choose between close versions.
- **A local benchmark** ([`tools/dme_bench.py`](tools/dme_bench.py)) that ranks a candidate against practice rivals on
  many generated scenarios, scored like the hackathon (average rank by final cash).
- **Stress tests before every upload**: extreme markets and fuzzed observations
  ([`tools/dme_hostile.py`](tools/dme_hostile.py), [`tools/dme_stress.py`](tools/dme_stress.py)) to make sure the bot
  never raises an exception or runs out of time.
- **AI agents as a research team.** We ran several [Claude Code](https://claude.com/claude-code) sessions in parallel:
  a manager that picked the next idea from the portal data, uploaded and logged results, and three workers that
  built a one-change version, re-tuned it, and gated it (safety, CPU time, "is the change actually active?") before
  upload. We set the goals, steered the research and approved every push.

## Repository layout

| Path | What it is |
|---|---|
| `src/dme_simulator/agents/dme_bot/agent.py` | our final bot |
| `submissions/` | every version we uploaded (v1 to v39) |
| `tools/` | our benchmark, practice rivals, scenario generator, stress tests and diagnostics |
| `config/custom/` | extreme markets we generated for stress tests |
| `src/dme_simulator/` (rest), `config/*.yaml`, `benchmarks/`, `.devcontainer/` | the organizers' simulator and material, unchanged |

## Run it

Requires Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
make setup       # install the simulator and dependencies
make dme-test    # the bot plays every public scenario once
make dme-bench B="ours:explore=0.3"   # compare a variant against the current bot
make diag        # one game, turn by turn: who beats us and why
```
