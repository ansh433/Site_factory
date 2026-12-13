"use client";

import { useEffect, useState } from "react";
import { ArrowR } from "@/components/ui";

type LinkItem = { label: string; href: string };
type NavContent = { brand: string; links: LinkItem[]; cta: string; cta_href: string };

export default function ArchitecturalNav({ c }: { c: NavContent }): React.ReactElement {
  const [menuOpen, setMenuOpen] = useState(false);
  const [cookieOpen, setCookieOpen] = useState(true);
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    const onScroll = (): void => setScrolled(window.scrollY > 36);
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <>
      <header className={`absolute inset-x-0 top-0 z-30 border-b transition-colors duration-[180ms] ${scrolled ? "border-line bg-surface text-ink" : "border-[color-mix(in_srgb,var(--surface)_65%,transparent)] text-on-accent"}`}>
        <div className="mx-auto flex max-w-[1694px] items-center justify-between gap-5 px-5 py-4 min-[900px]:px-12">
          <a href="#top" className="font-head text-xl font-semibold tracking-[-.04em] min-[900px]:w-40">{c.brand}</a>
          <nav aria-label="Primary" className="hidden items-center gap-6 font-mono text-[11px] uppercase tracking-[.08em] min-[900px]:flex">
            {c.links.map((link) => <a key={link.href} href={link.href} className="transition-opacity duration-[180ms] hover:opacity-55">{link.label}</a>)}
          </nav>
          <div className="flex items-center gap-3 min-[900px]:w-40 min-[900px]:justify-end">
            <a href={c.cta_href} className="hidden border border-current px-3 py-2 font-mono text-[11px] uppercase tracking-[.08em] transition-colors duration-[180ms] hover:bg-current hover:text-bg min-[900px]:inline-flex">{c.cta}</a>
            <button type="button" aria-label="Open menu" aria-expanded={menuOpen} onClick={() => setMenuOpen(!menuOpen)} className="grid min-h-11 min-w-11 place-items-center border border-current font-mono text-[11px] uppercase min-[900px]:hidden">{menuOpen ? "×" : "Menu"}</button>
          </div>
        </div>
      </header>

      {menuOpen && <div className="fixed inset-0 z-20 bg-surface px-6 pt-28 text-ink min-[900px]:hidden"><nav aria-label="Mobile" className="grid gap-5 font-head text-4xl">{c.links.map((link) => <a key={link.href} href={link.href} onClick={() => setMenuOpen(false)}>{link.label}</a>)}<a href={c.cta_href} onClick={() => setMenuOpen(false)} className="mt-5 inline-flex items-center gap-3 font-mono text-sm uppercase">{c.cta}<ArrowR /></a></nav></div>}

      {cookieOpen && <div role="dialog" aria-modal="true" aria-labelledby="cookie-title" className="fixed bottom-5 left-5 z-40 max-w-[360px] border border-line bg-surface p-5 text-ink shadow-card min-[700px]:left-auto min-[700px]:right-5"><h2 id="cookie-title" className="font-head text-2xl">Votre confidentialité</h2><p className="mt-2 text-sm text-muted">Nous utilisons des témoins essentiels pour faire fonctionner ce site.</p><div className="mt-4 flex gap-2"><button type="button" onClick={() => setCookieOpen(false)} className="border border-ink px-3 py-2 text-sm">Refuser</button><button type="button" onClick={() => setCookieOpen(false)} className="bg-ink px-3 py-2 text-sm text-surface">Accepter</button></div></div>}
    </>
  );
}
