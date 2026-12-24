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
It opens each site as a phone (swipes, taps, measures layout and motion) and on desktop, Codex writes `sites/<name>/spec.md` with `system/gem.md`, then runs `run queue` (images) and `build queue` (demos in `web/`), then it commits and pushes to main. Review with `cd web && npm run dev`.
