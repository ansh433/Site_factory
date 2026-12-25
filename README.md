# Site Factory

Original website themes x 20 verticals x 3 tones. Rules for all agents: see `AGENTS.md`.

## Run the pipeline
One-time setup:
```
pip install -r tools/pipeline/requirements.txt && playwright install chromium
codex login                 # uses your ChatGPT plan, no API key; and `cd web && npm install` once
```
Each batch: add reference URLs to `urls.txt`, then
```
python3 tools/pipeline/factory.py --record-only   # optional free check: look at .work/<site>/phone-*.png
python3 tools/pipeline/factory.py
```
It opens each site as a phone (swipes, taps, measures layout and motion) and on desktop, Codex writes `sites/<name>/spec.md` with `system/gem.md`, then runs `run queue` (images) and `build queue` (demos in `web/`), then it commits and pushes to main. 

Compare a built page with its reference (free), or let Codex fix the differences once:
```
python3 tools/pipeline/factory.py --compare <site name>
python3 tools/pipeline/factory.py --fix <site name>
```

Add a section in a page's own design:
```
python3 tools/pipeline/factory.py --add-section "pricing, 3 plans" --to saas-premium
```
Design system pages: `/system/<token-set>/`. Check a section for one-off values: `python3 tools/check_system.py <section id>`.

Review with `cd web && npm run dev`.
