# Lessons (all agents read before working; Opus appends after each build)

Format: `- [date] [agent] lesson`

- [2026-12-05] [opus] Repo initialised. No builds yet.
- [2026-12-05] [opus] Spec v4: per-section blocks (composition, component anatomy, states, navigation, must-preserve). Builds must rebuild every section faithfully; only content is original.
- [2026-12-05] [opus] Architecture: primitives (sections/) + original tokens (tokens/) + compositions (themes/, demos/). Reference colors/fonts are never reused; sections are.
- [2026-12-05] [opus] azure-horizon-01: Gemini output used v3 format (skill not updated) and omitted the assets section; folder name did not match spec name. Fixes: Opus added assets; folder renamed; specs without a queue row are now auto-queued (AGENTS §3); gem.md now forces the assets section and drops the manual queue step.
- [2026-12-05] [opus] azure-horizon-01 built: 10 primitives, token set dawn-ridge, theme dawn-ridge-01, demos saas/accounting/agency-premium. All M1–M10, I1–I6 and G (smart header) implemented. Card 1 and 4 widgets in S3 were not described in the spec; Opus invented task-rows and checklist loops.
- [2026-12-05] [opus] Codex images were excellent; the hero plate includes its own sky, so heroes should be composed as one full-bleed image with text over the sky zone. Ask for that explicitly in hero image prompts.
- [2026-12-05] [opus] Never put real awards, accreditation bodies or software brands in demo proof blocks; use generic invented labels. Compliance claims (SOC 2, ISO) are placeholders and must be verified before a client site goes live.
- [2026-12-05] [opus] Stack decision pending: demos stay single-file HTML (publishable as links, no build). Port primitives to Next.js + Tailwind + Motion only when a client buys, unless the human decides otherwise.
- [2026-12-05] [opus] Stack switched to Next.js + Tailwind v4 + Motion (human decision). azure-horizon-01 primitives ported 1:1 to `web/src/sections`. HTML prototypes frozen. Opus cannot `npm install` in its workspace: it verifies with esbuild + motion stubs + Tailwind compile + screenshots; animations are verified only when the human runs `npm run dev`.
- [2026-12-12] [opus] Pipeline automated (`tools/pipeline/factory.py`): Playwright records desktop + phone, Gemini API writes the spec with `system/gem.md` as system instruction (no manual recording, no 100 MB splitting, no pasting). Builder role moved from Opus to Codex (AGENTS.md §8). The Gem's HUMAN ACTIONS block is ignored by the pipeline; it still applies when the Gem is used by hand.
