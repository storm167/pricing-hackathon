# Official simulator = this repo (fork of AIRIC-Polimi/pmds-pricing-hackathon). Our bot: src/dme_simulator/agents/dme_bot/agent.py.
# make setup | make dme-test | make dme-bench B="ours:down=0.2" | make dme-vs-head | make diag
S ?= 6
SCEN ?= default,scaled,short,lean,sensitive,tut_pricing,tut_auction,pricey,openbook,capacity,stocked,tiny,poor,scarce,fewcust,poorcust,richcust
setup:      # once: install the simulator + deps (Python 3.12)
	uv sync --locked --python 3.12
dme-test:   # smoke test: our bot plays every scenario once (raises on any exception in our decide)
	uv run python tools/dme_bench.py base=ours --seeds 1 --fields official3,crowd34 --scen default,scaled,short,lean,sensitive,tut_pricing,tut_auction,pricey,openbook | tail -3
dme-bench:  # is a change better? make dme-bench B="ours:split=0"  (base = working-tree defaults)
	uv run python tools/dme_bench.py base=ours cand=$(B) --seeds $(S) --scen $(SCEN)
dme-vs-head:  # working-tree agent.py vs the committed one (git HEAD); SELF clones = HEAD
	uv run python tools/dme_bench.py head=prev new=ours --self prev --seeds $(S) --scen $(SCEN)
dme-gen:    # robustness on 30 generated scenarios, crowded fields, working tree vs git HEAD
	uv run python tools/dme_bench.py head=prev new=ours --self prev --seeds $(or $(S),3) --fields crowd34,real34h,real34 --scen GEN | tail -8
dme-final:  # final-like test: candidate vs v13 (final upload) in a 12- and a 33-seller field, default + 80-turn extended + 12 unknown
	uv run python tools/dme_bench.py v13=v13 cand=$(or $(B),ours) --self v13 --seeds $(or $(S),3) --fields final12,final33 --scen FINAL | tail -22
diag:       # who beats us and why, turn by turn
	uv run python tools/dme_diag.py --field $(or $(FIELD),crowd34) --scen $(or $(SCEN1),short) --seed $(or $(SEED),101) --trace
upstream-check:  # did the organisers change the official repo? lists new upstream commits + official files that differ
	git remote get-url upstream >/dev/null 2>&1 || git remote add upstream https://github.com/AIRIC-Polimi/pmds-pricing-hackathon.git
	git fetch -q upstream
	git log -5 --format='%h %ad %s' --date=format:'%d %b %H:%M' upstream/main
	@git ls-tree -r --name-only upstream/main | while read f; do git diff --quiet upstream/main -- "$$f" 2>/dev/null || echo "DIFFERS: $$f"; done; echo "(.gitignore differs on purpose: our additions)"
.PHONY: upstream-check setup dme-test dme-bench dme-vs-head diag
