# Site Factory

Original website themes x 20 verticals x 3 tones. Rules for all agents: see `AGENTS.md`.

## Run the pipeline
One-time setup:
```
pip install -r tools/pipeline/requirements.txt && playwright install chromium
cp .env.example .env        # paste your Gemini API key (aistudio.google.com)
codex login                 # and `cd web && npm install` once
```
Each batch: add reference URLs to `urls.txt`, then
```
python3 tools/pipeline/factory.py
```
It records each site (desktop + phone), Gemini writes `sites/<name>/spec.md` with `system/gem.md`, Codex runs `run queue` (images) and `build queue` (demos in `web/`), then it commits and pushes to main. Review with `cd web && npm run dev`.
