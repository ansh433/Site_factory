"use client";
// footer-azure-horizon-01-01 — accent canvas crowned by painterly clouds + dot texture; 2-line H2 + signature CTA;
// 4-column sitemap; hairline legal bar with brand, ©, faint utility code, uppercase links.
import { motion } from "motion/react";
import { Cta, Mark, Reveal, Stagger, fadeUp } from "@/components/ui";
import { useImages } from "@/lib/images";

type C = { anchor?: string; brand: string; headline: string; cta: string; year: string; util: string; groups: { label: string; links: string[] }[] };

export default function Footer({ c }: { c: C }) {
  const img = useImages();
  return (
    <footer id={c.anchor ?? "contact"} data-tone="accent" className="dots relative -mt-6 overflow-hidden bg-accent pt-[calc(24px+clamp(120px,16vw,200px))] text-on-accent">
      <div aria-hidden className="pointer-events-none absolute inset-x-0 top-0 h-[clamp(140px,22vw,300px)] bg-cover bg-top opacity-95"
        style={{ backgroundImage: img.clouds ? `url(${img.clouds})` : "radial-gradient(60% 80% at 20% 0, rgba(255,255,255,.5), transparent 70%)" }} />
      <div className="wrap relative">
        <Reveal className="mb-[clamp(56px,8vw,96px)] grid gap-6"><h2 className="h2 max-w-[16ch]">{c.headline}</h2><div><Cta>{c.cta}</Cta></div></Reveal>
        <Stagger step={0.06} className="grid grid-cols-2 gap-x-5 gap-y-8 pb-12 min-[900px]:grid-cols-4">
          {c.groups.map((g) => (
            <motion.div key={g.label} variants={fadeUp}>
              <h4 className="mb-3.5 text-xs font-semibold uppercase tracking-[.06em] text-muted-on-accent">{g.label}</h4>
              {g.links.map((l) => <a key={l} href="#" className="block py-1 text-[15px] opacity-90 transition-opacity hover:opacity-65">{l}</a>)}
            </motion.div>
          ))}
        </Stagger>
        <div className="flex flex-wrap items-center justify-between gap-x-6 gap-y-3.5 border-t border-white/16 pt-5 pb-7 text-[12.5px]">
          <span className="flex items-center gap-2 font-head text-base"><Mark className="size-5" />{c.brand}</span>
          <span>© {c.year} {c.brand}</span>
          <span className="tabular-nums opacity-35">{c.util}</span>
          <nav className="flex gap-[18px] text-[11.5px] uppercase tracking-[.06em]"><a href="#" className="hover:opacity-70">Privacy</a><a href="#" className="hover:opacity-70">Terms</a></nav>
        </div>
      </div>
    </footer>
  );
}
