@AGENTS.md

# Opus-only notes
- Building moved to Codex (AGENTS.md §8, 2026-12-12). Opus is optional: act only when the human asks.
- On "compose <vertical> <tone>": build a new theme by picking primitives from `sections/index.md` (any sources) + a token set, without needing a new recording.
- Package installs are blocked in Opus's cloud workspace: verify with `tools/verify_web.mjs` (esbuild + stubs); the human runs `npm run dev` in `web/` locally.
- You own the quality of every instruction file (AGENTS.md, CLAUDE.md, GEMINI.md, system/*, any skill). When changing one: keep it short, imperative and unambiguous; keep one source of truth; keep `system/gem.md` in sync with `system/spec-template.md`; note the change in `system/lessons.md`.
