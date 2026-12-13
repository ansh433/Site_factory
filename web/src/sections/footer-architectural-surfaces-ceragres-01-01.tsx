"use client";

type FooterContent = { brand: string; links: string[]; copyright: string };

export default function ArchitecturalFooter({ c }: { c: FooterContent }): React.ReactElement {
  return <footer className="relative bg-bg px-5 pb-7 pt-10 min-[900px]:px-12"><button type="button" aria-label="Accessibility options" className="fixed bottom-5 left-5 z-20 grid size-10 place-items-center rounded-full bg-ink text-surface" onClick={() => alert("Options d'accessibilité disponibles sur demande.")}>◒</button><div className="mx-auto max-w-[1694px]"><div className="text-center font-head text-[clamp(4.5rem,15vw,13rem)] font-semibold uppercase leading-[.78] tracking-[-.09em]">{c.brand}</div><nav aria-label="Legal" className="mt-14 flex flex-wrap justify-center gap-x-6 gap-y-3 font-mono text-[11px] uppercase tracking-[.08em]">{c.links.map((link) => <a key={link} href="#top" className="transition-opacity duration-[180ms] hover:opacity-55">{link}</a>)}</nav><div className="mt-10 flex items-center justify-between border-t border-line pt-4 font-mono text-[11px] uppercase tracking-[.06em] text-muted"><span>{c.copyright}</span><a href="#top" className="text-ink underline-offset-4 hover:underline">EN</a></div></div></footer>;
}
