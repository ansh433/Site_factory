"use client";
// nav-azure-horizon-01-01 — smart-reveal sticky header (hide on scroll down, show on up), adapts to the
// data-tone of the section beneath; mobile "Menu" opens a full-screen drawer with staggered links.
import { AnimatePresence, motion, useMotionValueEvent, useScroll } from "motion/react";
import { useEffect, useState } from "react";
import { Cta, Mark } from "@/components/ui";
import { ease } from "@/lib/motion";

type C = { brand: string; links: { label: string; href: string }[]; cta: string; cta_href: string };
type Tone = "top" | "accent" | "dark" | "light";

const toneAt = (): Tone => {
  let tone: Tone = "light";
  document.querySelectorAll<HTMLElement>("[data-tone]").forEach((s) => {
    const r = s.getBoundingClientRect();
    if (r.top <= 34 && r.bottom > 34) tone = s.dataset.tone as Tone;
  });
  return tone;
};
const toneClass: Record<Tone, string> = {
  top: "bg-transparent text-on-accent",
  accent: "bg-accent text-on-accent",
  dark: "bg-accent-2 text-on-accent",
  light: "bg-[color-mix(in_srgb,var(--bg)_92%,transparent)] text-ink shadow-[0_1px_0_var(--border)] backdrop-blur-md",
};

export default function Nav({ c }: { c: C }) {
  const { scrollY } = useScroll();
  const [hidden, setHidden] = useState(false);
  const [tone, setTone] = useState<Tone>("top");
  const [open, setOpen] = useState(false);

  useMotionValueEvent(scrollY, "change", (y) => {
    const prev = scrollY.getPrevious() ?? 0;
    setHidden(y > prev && y > 120);
    setTone(y > 40 ? toneAt() : "top");
  });
  useEffect(() => {
    document.body.style.overflow = open ? "hidden" : "";
    const k = (e: KeyboardEvent) => e.key === "Escape" && setOpen(false);
    addEventListener("keydown", k);
    return () => removeEventListener("keydown", k);
  }, [open]);

  return (
    <>
      <motion.header
        className={`fixed inset-x-0 top-0 z-50 transition-colors duration-[240ms] ${toneClass[tone]}`}
        animate={{ y: hidden ? "-100%" : "0%" }}
        transition={{ duration: 0.24, ease }}
      >
        <div className="wrap flex h-[68px] items-center justify-between">
          <a href="#top" className="flex items-center gap-2.5 font-head text-xl font-medium" aria-label={`${c.brand} home`}>
            <Mark /> <span>{c.brand}</span>
          </a>
          <nav aria-label="Primary" className="hidden gap-7 text-[14.5px] font-medium min-[900px]:flex">
            {c.links.map((l) => <a key={l.label} href={l.href} className="opacity-85 transition-opacity hover:opacity-100">{l.label}</a>)}
          </nav>
          <div className="flex items-center gap-3.5">
            <Cta href={c.cta_href} small className="hidden min-[900px]:inline-flex">{c.cta}</Cta>
            <button onClick={() => setOpen(true)} aria-expanded={open} aria-controls="drawer" className="py-2 text-[15px] font-semibold transition-opacity hover:opacity-70 min-[900px]:hidden">Menu</button>
          </div>
        </div>
      </motion.header>

      <AnimatePresence>
        {open && (
          <motion.div
            id="drawer"
            className="fixed inset-0 z-[60] flex flex-col bg-accent p-5 text-on-accent"
            initial={{ y: "-100%" }} animate={{ y: 0 }} exit={{ y: "-100%" }}
            transition={{ duration: 0.5, ease }}
          >
            <div className="flex h-12 items-center justify-between">
              <span className="flex items-center gap-2.5 font-head text-xl"><Mark />{c.brand}</span>
              <button onClick={() => setOpen(false)} className="font-semibold">Close</button>
            </div>
            <motion.nav className="mt-12 flex flex-col gap-1.5" initial="h" animate="s" variants={{ h: {}, s: { transition: { staggerChildren: 0.06, delayChildren: 0.12 } } }}>
              {c.links.map((l) => (
                <motion.a key={l.label} href={l.href} onClick={() => setOpen(false)} className="font-head text-[34px] leading-tight"
                  variants={{ h: { opacity: 0, y: 12 }, s: { opacity: 1, y: 0, transition: { duration: 0.4, ease } } }}>
                  {l.label}
                </motion.a>
              ))}
            </motion.nav>
            <div className="mt-auto" onClick={() => setOpen(false)}><Cta href={c.cta_href}>{c.cta}</Cta></div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}
