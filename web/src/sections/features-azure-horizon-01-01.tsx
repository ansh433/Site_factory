"use client";
// features-azure-horizon-01-01 — 4 showcase modules: rounded scenic plate hosting a floating white window with a
// live looping widget (C1 task rows, C2 KPI → compact strip via layout FLIP → chart stroke (M6), C3 typing prompt (M7),
// C4 checklist), then eyebrow / H3 / body / arrow link. Loops run only while in view.
import { AnimatePresence, LayoutGroup, animate, motion, useInView, useReducedMotion } from "motion/react";
import Image from "next/image";
import { useEffect, useRef, useState, type ReactNode } from "react";
import { ArrowLink, ArrowUR, Check, Stagger, Item, fadeUp, Reveal } from "@/components/ui";
import { useImages } from "@/lib/images";
import { ease } from "@/lib/motion";

type Row = { label: string; meta: string; pill_a: string; pill_b: string };
type C = Record<string, any> & {
  anchor?: string; headline: string; lead: string; link: string;
  c1_rows: Row[]; c2_strip: { k: string; v: string }[]; c4_items: string[];
};

/** Calls step() repeatedly while el is in view; step returns ms until the next call. */
function useLoop(ref: React.RefObject<Element | null>, step: () => number, reset?: () => void) {
  const on = useInView(ref, { amount: 0.3 });
  const reduced = useReducedMotion();
  const s = useRef(step); s.current = step;
  useEffect(() => {
    if (!on || reduced) return;
    let t: ReturnType<typeof setTimeout>;
    const tick = () => { t = setTimeout(tick, s.current()); };
    t = setTimeout(tick, 400);
    return () => { clearTimeout(t); reset?.(); };
  }, [on, reduced]); // eslint-disable-line react-hooks/exhaustive-deps
  return reduced;
}

const Win = ({ title, children }: { title?: string; children: ReactNode }) => (
  <div className="relative w-full max-w-[380px] overflow-hidden rounded-tk-md bg-surface text-[13px] text-ink shadow-lift">
    {title && (
      <div className="flex items-center gap-1.5 border-b border-line px-3 py-2.5">
        <i className="size-[9px] rounded-full bg-[#E8857A]" /><i className="size-[9px] rounded-full bg-[#E9C46A]" /><i className="size-[9px] rounded-full bg-[#8DBF85]" />
        <b className="mr-[33px] flex-1 text-center text-[11.5px] font-semibold text-muted">{title}</b>
      </div>
    )}
    <div className="p-3.5">{children}</div>
  </div>
);

function Rows({ rows }: { rows: Row[] }) {
  const ref = useRef<HTMLDivElement>(null);
  const [done, setDone] = useState(0);
  const d = useRef(0);
  const reduced = useLoop(ref, () => {
    if (d.current >= rows.length) { d.current = 0; setDone(0); return 900; }
    d.current += 1; setDone(d.current);
    return d.current === rows.length ? 2200 : 1100;
  }, () => { d.current = 0; setDone(0); });
  const n = reduced ? rows.length : done;
  return (
    <div ref={ref}>
      {rows.map((r, i) => (
        <div key={r.label} className="flex items-center justify-between border-b border-line py-[9px] last:border-0">
          <div>{r.label}<small className="block text-[11px] text-muted">{r.meta}</small></div>
          <span className={`relative overflow-hidden rounded-full px-[9px] py-[3px] text-[11px] font-bold transition-colors duration-300 ${i < n ? "bg-[color-mix(in_srgb,var(--accent)_12%,var(--surface))] text-accent" : "bg-surface-2 text-muted"}`}>
            <AnimatePresence mode="popLayout" initial={false}>
              <motion.span key={i < n ? "b" : "a"} className="block" initial={{ y: 10, opacity: 0 }} animate={{ y: 0, opacity: 1 }} exit={{ y: -10, opacity: 0 }} transition={{ duration: 0.3, ease }}>
                {i < n ? r.pill_b : r.pill_a}
              </motion.span>
            </AnimatePresence>
          </span>
        </div>
      ))}
    </div>
  );
}

function Kpi({ c }: { c: C }) {
  const ref = useRef<HTMLDivElement>(null);
  const num = useRef<HTMLElement>(null);
  const [phase, setPhase] = useState(0); // 0 big · 1 compact strip · 2 chart
  const timers = useRef<ReturnType<typeof setTimeout>[]>([]);
  useEffect(() => () => timers.current.forEach(clearTimeout), []);
  const from = parseFloat(c.c2_from), to = parseFloat(c.c2_to), dec = (String(c.c2_to).split(".")[1] || "").length;
  const reduced = useLoop(ref, () => {
    setPhase(0);
    if (num.current) num.current.textContent = from.toFixed(dec);
    const a = animate(from, to, { duration: 0.8, ease: [0.33, 1, 0.68, 1], delay: 0.4, onUpdate: (v) => num.current && (num.current.textContent = v.toFixed(dec)) });
    timers.current.forEach(clearTimeout);
    timers.current = [setTimeout(() => setPhase(1), 1500), setTimeout(() => setPhase(2), 2350)];
    void a;
    return 5400;
  });
  const p = reduced ? 2 : phase;
  return (
    <div ref={ref} className="relative h-[178px]">
      <LayoutGroup>
        <motion.div layout transition={{ duration: 0.55, ease }} className={p ? "absolute top-0 left-0 w-[34%]" : "absolute top-[18px] left-0"}>
          <motion.small layout className={`block font-semibold text-muted ${p ? "truncate text-[10.5px]" : "text-[11px]"}`}>{c.c2_label}</motion.small>
          <motion.b layout className={`font-head font-medium tracking-tight ${p ? "text-lg" : "text-[42px]"}`}>
            <span ref={num}>{reduced ? c.c2_to : c.c2_from}</span>{c.c2_unit}
          </motion.b>
        </motion.div>
      </LayoutGroup>
      <div className="absolute inset-x-0 top-0 grid grid-cols-2 gap-2 pl-[38%]">
        {c.c2_strip.map((s, i) => (
          <motion.div key={s.k} animate={p ? { opacity: 1, y: 0 } : { opacity: 0, y: -6 }} transition={{ duration: 0.45, ease, delay: p ? 0.1 + i * 0.08 : 0 }}>
            <small className="block text-[10.5px] font-semibold text-muted">{s.k}</small><b className="text-[15px]">{s.v}</b>
          </motion.div>
        ))}
      </div>
      <svg viewBox="0 0 300 110" preserveAspectRatio="none" className="absolute inset-x-0 bottom-0 h-[110px] w-full">
        <motion.path d="M0 92 C40 88 60 70 95 72 S150 58 185 48 S240 36 300 14 L300 110 L0 110Z" className="fill-accent" animate={{ opacity: p === 2 ? 0.09 : 0 }} transition={{ duration: 0.7, ease }} />
        <motion.path d="M0 92 C40 88 60 70 95 72 S150 58 185 48 S240 36 300 14" className="fill-none stroke-accent" strokeWidth={2}
          initial={{ pathLength: 0 }} animate={{ pathLength: p === 2 ? 1 : 0 }} transition={{ duration: p === 2 ? 0.7 : 0, ease }} />
      </svg>
    </div>
  );
}

function Typing({ c }: { c: C }) {
  const ref = useRef<HTMLDivElement>(null);
  const lines: string[] = String(c.c3_prompts).split("|");
  const [st, setSt] = useState({ li: 0, wi: 0 });
  const cur = useRef({ li: 0, wi: 0 });
  const reduced = useLoop(ref, () => {
    const { li, wi } = cur.current;
    if (wi < lines[li].split(" ").length) { cur.current = { li, wi: wi + 1 }; setSt(cur.current); return 140; }
    cur.current = { li: (li + 1) % lines.length, wi: 0 }; setSt(cur.current); return 2000;
  });
  const words = lines[st.li].split(" ").slice(0, reduced ? undefined : st.wi);
  return (
    <div ref={ref}>
      <div className="min-h-[116px] font-head text-lg leading-snug">
        {words.map((w, i) => (
          <motion.span key={`${st.li}-${i}`} initial={{ color: "var(--accent)" }} animate={{ color: "var(--text)" }} transition={{ duration: 0.35, delay: 0.1 }}>{w} </motion.span>
        ))}
      </div>
      <div className="mt-2.5 flex items-center justify-between text-[11.5px] text-muted">
        <span>{c.c3_hint}</span><i className="grid size-7 place-items-center rounded-full bg-accent-2 text-on-accent"><ArrowUR /></i>
      </div>
    </div>
  );
}

function Checklist({ items }: { items: string[] }) {
  const ref = useRef<HTMLDivElement>(null);
  const [k, setK] = useState(0);
  const v = useRef(0);
  const reduced = useLoop(ref, () => {
    if (v.current >= items.length) { v.current = 0; setK(0); return 700; }
    v.current += 1; setK(v.current);
    return v.current === items.length ? 2000 : 750;
  }, () => { v.current = 0; setK(0); });
  const n = reduced ? items.length : k;
  return (
    <div ref={ref}>
      {items.map((t, i) => (
        <div key={t} className="flex items-center gap-2.5 py-2">
          <motion.i className="grid size-[18px] place-items-center rounded-md border-[1.5px]"
            animate={i < n ? { backgroundColor: "var(--accent)", borderColor: "var(--accent)", color: "var(--on-accent)", scale: [0.8, 1] } : { backgroundColor: "rgba(0,0,0,0)", borderColor: "var(--border)", color: "rgba(0,0,0,0)", scale: 1 }}
            transition={{ duration: 0.3, ease }}><Check /></motion.i>
          <span className={`transition-colors duration-300 ${i < n ? "text-muted" : ""}`}>{t}</span>
        </div>
      ))}
    </div>
  );
}

function Card({ img, flip, widget, eyebrow, title, body, link }: { img?: string; flip?: boolean; widget: ReactNode; eyebrow: string; title: string; body: string; link: string }) {
  return (
    <Item variants={fadeUp} className="group">
      <div className="relative grid aspect-[4/3.4] place-items-center overflow-hidden rounded-tk-sm bg-[linear-gradient(180deg,var(--sky-top),var(--sky-low))] p-[clamp(18px,4vw,40px)]">
        {img && <Image src={img} alt="" fill sizes="(min-width:760px) 50vw, 100vw" className={`object-cover transition-transform duration-[1200ms] ease-brand group-hover:scale-[1.03] ${flip ? "-scale-x-100 group-hover:-scale-x-[1.03]" : ""}`} />}
        {widget}
      </div>
      <div className="mt-5 grid gap-2">
        <span className="eyebrow">{eyebrow}</span>
        <h3 className="h3">{title}</h3>
        <p className="max-w-[44ch] text-muted">{body}</p>
        <ArrowLink className="mt-1.5 justify-self-start">{link}</ArrowLink>
      </div>
    </Item>
  );
}

export default function Features({ c }: { c: C }) {
  const img = useImages();
  return (
    <section id={c.anchor ?? "platform"} data-tone="light" className="sec grain">
      <div className="wrap">
        <Reveal className="mb-[clamp(40px,6vw,72px)] grid gap-[18px] min-[900px]:grid-cols-[1.2fr_1fr] min-[900px]:items-end">
          <h2 className="h2">{c.headline}</h2>
          <p className="max-w-[56ch] text-[clamp(15px,1.4vw,18px)] text-muted">{c.lead}</p>
        </Reveal>
        <Stagger className="grid gap-x-7 gap-y-12 min-[760px]:grid-cols-2">
          <Card img={img.plate1} eyebrow={c.c1_eyebrow} title={c.c1_title} body={c.c1_body} link={c.link} widget={<Win title={c.c1_window}><Rows rows={c.c1_rows} /></Win>} />
          <Card img={img.plate2} eyebrow={c.c2_eyebrow} title={c.c2_title} body={c.c2_body} link={c.link} widget={<Win title={c.c2_window}><Kpi c={c} /></Win>} />
          <Card img={img.plate3} eyebrow={c.c3_eyebrow} title={c.c3_title} body={c.c3_body} link={c.link} widget={<Win><Typing c={c} /></Win>} />
          <Card img={img.plate3} flip eyebrow={c.c4_eyebrow} title={c.c4_title} body={c.c4_body} link={c.link} widget={<Win title={c.c4_window}><Checklist items={c.c4_items} /></Win>} />
        </Stagger>
      </div>
    </section>
  );
}
