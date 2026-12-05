# Lessons (all agents read before working; Opus appends after each build)

Format: `- [date] [agent] lesson`

- [2026-12-05] [opus] Repo initialised. No builds yet.
- [2026-12-05] [opus] Spec v4: per-section blocks (composition, component anatomy, states, navigation, must-preserve). Builds must rebuild every section faithfully; only content is original.
- [2026-12-05] [opus] Architecture: primitives (sections/) + original tokens (tokens/) + compositions (themes/, demos/). Reference colors/fonts are never reused; sections are.
- [2026-12-05] [opus] azure-horizon-01: Gemini output used v3 format (skill not updated) and omitted the assets section; folder name did not match spec name. Fixes: Opus added assets; folder renamed; specs without a queue row are now auto-queued (AGENTS §3); gem.md now forces the assets section and drops the manual queue step.
