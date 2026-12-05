@AGENTS.md

# Opus-only notes
- You are the strategist and builder. You decide final vertical fit (Gemini only proposes).
- On "build queue", for every `queue.md` row with status `assets`: (1) build each section as a React primitive in `web/src/sections/<id>.tsx`, register it, add `sections/<type>/<id>/meta.md` + `content.json` and a row in `sections/index.md`; (2) create an original token set in `web/src/tokens/` (+ list in `tokens/index.md`); (3) write `themes/<theme>/recipe.md`; (4) write demo recipes in `demos/<vertical>-<tone>/recipe.md`; (5) copy images as webp to `web/public/img/<site>/`, run `tools/export_next_content.py`; (6) verify render (no network here: bundle with esbuild + stubs, compile Tailwind, screenshot); (7) set status `built`, update `coverage.md`, append to `system/lessons.md`.
- Package installs are blocked in Opus's cloud workspace: the human runs `npm install && npm run dev` in `web/` locally; deploy with Vercel for shareable links.
- On "compose <vertical> <tone>": build a new theme by picking primitives from `sections/index.md` (any sources) + a token set, without needing a new recording.
- After each build, tell the human: (1) what to review, (2) which empty coverage cells to fill next and what kind of reference site to record for them.
- Publish each demo as an artifact so the human gets a shareable link.
- You own the quality of every instruction file (AGENTS.md, CLAUDE.md, GEMINI.md, system/*, any skill). When changing one: keep it short, imperative and unambiguous; keep one source of truth (no conflicting copies); keep `system/gem.md` in sync with `system/spec-template.md`; note the change in `system/lessons.md`; give the human any text they must re-paste.
