"use client";
// case-study-azure-horizon-01-01 — one surface card: nested stage (photo header strip + auto-cycling panel:
// shift rows ↔ big KPI with 2 sub-metrics staggered 180ms (M8)), outcome headline, note, outline arrow pill.
import { AnimatePresence, motion, useInView, useReducedMotion } from "motion/react";
import { useEffect, useRef, useState } from "react";
import { OutlineButton, Reveal } from "@/components/ui";
import { useImages } from "@/lib/images";
import { ease } from "@/lib/motion";

type C = Record<string, any> & { anchor?: string; slots: { time: string; what: string; count: string }[]; subs: { v: string; k: string }[] };

export default function CaseStudy({ c }: { c: C }) {
  const img = useImages();
  const ref = useRef<HTMLDivElement>(null);
  const on = useInView(ref, { amount: 0.4 });
  const reduced = useReducedMotion();
  const [b, setB] = useState(false);
  useEffect(() => {
    if (!on || reduced) return;
    const id = setInterval(() => setB((v) => !v), 3950);
    return () => clearInterval(id);
  }, [on, reduced]);
  const showB = reduced || b;
  const tr = { duration: 0.45, ease };

  return (
    <section id={c.anchor ?? "results"} data-tone="light" className="sec grain">
      <div className="wrap">
        <Reveal><span className="eyebrow mb-[18px] block">{c.label}</span></Reveal>
        <Reveal className="grid gap-[clamp(20px,3vw,40px)] rounded-tk-lg border border-line bg-surface p-[clamp(12px,1.6vw,18px)] shadow-card min-[900px]:grid-cols-[1.05fr_1fr] min-[900px]:items-center">
          <div className="grid gap-3 rounded-tk-md bg-surface-2 p-3">
            <div className="flex items-center gap-3 rounded-tk-sm bg-surface p-2">
              <div role="img" aria-label={c.site_alt} className="aspect-[16/10] w-[92px] flex-none rounded-lg bg-cover bg-center" style={{ backgroundImage: img.case ? `url(${img.case})` : undefined }} />
              <div><b className="block text-sm">{c.site}</b><small className="text-xs text-muted">{c.site_meta}</small></div>
            </div>
            <div ref={ref} className="relative min-h-[220px] overflow-hidden rounded-tk-sm bg-surface">
              <AnimatePresence mode="wait" initial={false}>
                {!showB ? (
                  <motion.div key="a" className="absolute inset-0 p-4" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -6 }} transition={tr}>
                    {c.slots.map((s) => (
                      <div key={s.time} className="flex items-center justify-between border-b border-line py-3 text-sm last:border-0">
                        <div>{s.time}<small className="block text-xs text-muted">{s.what}</small></div>
                        <span className="rounded-full bg-[color-mix(in_srgb,var(--accent)_12%,var(--surface))] px-2.5 py-1 text-xs font-bold text-accent">{s.count}</span>
                      </div>
                    ))}
                  </motion.div>
                ) : (
                  <motion.div key="b" className="absolute inset-0 flex flex-col justify-center gap-3.5 p-4" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -6 }} transition={tr}>
                    <div className="font-head text-[clamp(52px,6vw,72px)] leading-none tracking-[-.03em] text-accent">
                      {c.kpi}<small className="mt-1.5 block font-copy text-[13px] tracking-normal text-muted">{c.kpi_label}</small>
                    </div>
                    <div className="flex gap-6">
                      {c.subs.map((s, i) => (
                        <motion.div key={s.k} initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ ...tr, delay: 0.18 * (i + 1) }}>
                          <b className="block text-lg">{s.v}</b><small className="text-xs text-muted">{s.k}</small>
                        </motion.div>
                      ))}
                    </div>
                  </motion.div>
                )}
              </AnimatePresence>
            </div>
          </div>
          <div className="grid content-center gap-3.5 p-[clamp(8px,2vw,24px)]">
            <h3 className="h2 !text-[clamp(26px,3vw,38px)]">{c.outcome}</h3>
            <p className="max-w-[46ch] text-[14.5px] text-muted">{c.note}</p>
            <div className="mt-1.5"><OutlineButton>{c.button}</OutlineButton></div>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
