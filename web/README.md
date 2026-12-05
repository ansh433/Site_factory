# Site Factory — Next.js app

Next.js (App Router) + Tailwind CSS v4 + Motion. Every theme and demo in the repo is a route.

## Run
```
cd web
npm install
npm run dev          # http://localhost:3000  → index of all demos
npm run build        # static export to web/out (deploy anywhere, e.g. Vercel)
```

## How it is organised (same three layers as AGENTS.md)
- `src/tokens/*.css` — token sets, scoped by `[data-tokens="<name>"]`; mapped to Tailwind utilities in `src/app/globals.css` (`bg-accent`, `text-muted`, `rounded-tk-lg`, `font-head`, `shadow-lift`…).
- `src/sections/<primitive-id>.tsx` — one React component per primitive, registered in `src/sections/registry.ts`.
- `src/content/<slug>.json` — compositions (token set + ordered primitives + content). Generated from `themes/*/recipe.md` and `demos/*/recipe.md` with `npm run content`.
- `public/img/<site>/` — images (webp).
