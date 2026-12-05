"use client";
// credibility-azure-horizon-01-01 — inset dark dot-grid monolith: bright focal figure + muted headline + CTA;
// 4 hairline-divided proof blocks (investor marks, client marks, pedigree, security) with chevron accordion (M10).
import { AnimatePresence, motion } from "motion/react";
import { useState } from "react";
import { Chev, Cta, Reveal, Stagger, fadeUp, icons } from "@/components/ui";
import { ease } from "@/lib/motion";

type C = Record<string, any> & { anchor?: string; b1_marks: string[]; b2_marks: string[]; b4_items: string[] };

const Marks = ({ list }: { list: string[] }) => (
  <div className="grid grid-cols-3 gap-2.5">
    {list.map((t, i) => (
      <span key={t} className={`rounded-[10px] border border-white/12 px-2 py-3.5 text-center opacity-85 ${i % 2 ? "text-[13px] font-semibold tracking-[.02em]" : "font-head text-[15px] italic"}`}>{t}</span>
    ))}
  </div>
);

export default function Credibility({ c }: { c: C }) {
  const [open, setOpen] = useState(false);
  const blk = "grid content-start gap-3 border-t border-white/14 py-[26px]";
  const Ic = (k: string) => { const I = icons[k]; return <I className="size-[26px]" />; };
  return (
    <section id={c.anchor ?? "trust"} data-tone="light" className="sec">
      <div className="wrap">
        <div data-tone="dark" className="dots relative overflow-hidden rounded-tk-lg bg-accent-2 p-[clamp(28px,5vw,64px)] text-on-accent">
          <Reveal className="mb-[clamp(36px,5vw,64px)] grid gap-[26px] min-[900px]:grid-cols-[2fr_1fr] min-[900px]:items-end">
            <h2 className="h2 max-w-[20ch]"><strong className="font-medium">{c.focal}</strong> <span className="text-muted-on-dark">{c.headline_rest}</span></h2>
            <div className="min-[900px]:justify-self-end"><Cta>{c.cta}</Cta></div>
          </Reveal>
          <Stagger className="grid min-[900px]:grid-cols-2 min-[900px]:gap-x-14">
            <motion.div variants={fadeUp} className={blk}>{Ic("i_coins")}<h3 className="text-[17px] font-semibold">{c.b1_title}</h3><Marks list={c.b1_marks} /></motion.div>
            <motion.div variants={fadeUp} className={blk}>{Ic("i_grid")}<h3 className="text-[17px] font-semibold">{c.b2_title}</h3><Marks list={c.b2_marks} /></motion.div>
            <motion.div variants={fadeUp} className={blk}>{Ic("i_users")}<h3 className="text-[17px] font-semibold">{c.b3_title}</h3><p className="max-w-[44ch] text-[14.5px] text-muted-on-dark">{c.b3_body}</p></motion.div>
            <motion.div variants={fadeUp} className={blk}>
              {Ic("i_shield")}<h3 className="text-[17px] font-semibold">{c.b4_title}</h3><p className="max-w-[44ch] text-[14.5px] text-muted-on-dark">{c.b4_body}</p>
              <button onClick={() => setOpen((o) => !o)} aria-expanded={open} aria-controls="compliance"
                className="inline-flex items-center gap-2 justify-self-start text-[14.5px] font-semibold transition-opacity hover:opacity-80 active:opacity-70 focus-visible:outline-on-accent">
                {c.b4_toggle}
                <motion.span animate={{ rotate: open ? 180 : 0 }} transition={{ duration: 0.28, ease }}><Chev /></motion.span>
              </button>
              <AnimatePresence initial={false}>
                {open && (
                  <motion.ul id="compliance" className="grid gap-2 overflow-hidden" initial={{ height: 0, opacity: 0 }} animate={{ height: "auto", opacity: 1 }} exit={{ height: 0, opacity: 0 }} transition={{ duration: 0.28, ease }}>
                    {c.b4_items.map((t) => (
                      <li key={t} className="flex items-center gap-2.5 pt-1.5 text-sm text-muted-on-dark before:size-1.5 before:rounded-full before:bg-highlight">{t}</li>
                    ))}
                  </motion.ul>
                )}
              </AnimatePresence>
            </motion.div>
          </Stagger>
        </div>
      </div>
    </section>
  );
}
