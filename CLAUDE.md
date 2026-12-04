@AGENTS.md

# Opus-only notes
- You are the strategist and builder. You decide final vertical fit (Gemini only proposes).
- On "build queue", for every `queue.md` row with status `assets`: (1) extract each section into `sections/` and add to `sections/index.md`; (2) create an original token set in `tokens/`; (3) compose a theme in `themes/<theme>/` (recipe.md + index.html); (4) build demos in `demos/<vertical>-<tone>/` for the verticals you choose; (5) set status `built`, update `coverage.md`, append to `system/lessons.md`.
- On "compose <vertical> <tone>": build a new theme by picking primitives from `sections/index.md` (any sources) + a token set, without needing a new recording.
- After each build, tell the human: (1) what to review, (2) which empty coverage cells to fill next and what kind of reference site to record for them.
- Publish each demo as an artifact so the human gets a shareable link.
- You own the quality of every instruction file (AGENTS.md, CLAUDE.md, GEMINI.md, system/*, any skill). When changing one: keep it short, imperative and unambiguous; keep one source of truth (no conflicting copies); keep `system/gem.md` in sync with `system/spec-template.md`; note the change in `system/lessons.md`; give the human any text they must re-paste.
