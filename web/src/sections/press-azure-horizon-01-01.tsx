"use client";
// press-azure-horizon-01-01 — split header + horizontal scroll-snap track of tall press cards (80% peek on mobile,
// 3-up on desktop, mouse drag); publication mark centered top, headline, ↗ bottom-right. Rounded bottom over footer.
import { motion } from "motion/react";
import { useRef } from "react";
import { ArrowLink, ArrowUR, Reveal, Stagger, fadeUp } from "@/components/ui";
import { ease } from "@/lib/motion";

type C = { anchor?: string; headline: string; link: string; items: { pub: string; title: string }[] };
const pubStyle = ["font-head text-[28px] italic", "text-base font-extrabold uppercase tracking-[.18em]", "font-head text-[26px] font-semibold tracking-[-.03em]"];

export default function Press({ c }: { c: C }) {
  const track = useRef<HTMLDivElement>(null);
  const drag = useRef({ down: false, x: 0, s: 0, moved: false });
  const onDown = (e: React.PointerEvent) => {
    if (e.pointerType !== "mouse" || !track.current) return;
    drag.current = { down: true, x: e.clientX, s: track.current.scrollLeft, moved: false };
    const move = (ev: PointerEvent) => {
      const d = drag.current, dx = ev.clientX - d.x;
      if (Math.abs(dx) > 4) { d.moved = true; track.current!.style.scrollSnapType = "none"; }
      track.current!.scrollLeft = d.s - dx;
    };
    const up = () => { drag.current.down = false; track.current!.style.scrollSnapType = ""; removeEventListener("pointermove", move); removeEventListener("pointerup", up); };
    addEventListener("pointermove", move); addEventListener("pointerup", up);
  };
  return (
    <section id={c.anchor ?? "press"} data-tone="light" className="sec relative z-10 rounded-b-tk-lg bg-bg">
      <div className="wrap">
        <Reveal className="mb-8 flex items-end justify-between gap-5"><h2 className="h2">{c.headline}</h2><ArrowLink>{c.link}</ArrowLink></Reveal>
        <Stagger>
          <div ref={track} onPointerDown={onDown} onClickCapture={(e) => { if (drag.current.moved) { e.preventDefault(); drag.current.moved = false; } }}
            className="no-scrollbar -mx-5 grid cursor-grab snap-x snap-mandatory auto-cols-[80%] grid-flow-col gap-4 overflow-x-auto px-5 pb-2 active:cursor-grabbing min-[760px]:mx-0 min-[760px]:auto-cols-[calc((100%-32px)/3)] min-[760px]:px-0">
            {c.items.map((it, i) => (
              <motion.a key={i} href="#" variants={fadeUp} whileHover={{ y: -4, boxShadow: "var(--shadow-float)", transition: { duration: 0.4, ease } }}
                className="group grid min-h-[380px] snap-start grid-rows-[1fr_auto_auto] rounded-[20px] border border-line bg-surface p-6">
                <span className={`grid place-items-center ${pubStyle[i % 3]}`}>{it.pub}</span>
                <p className="max-w-[28ch] text-base font-medium leading-[1.45]">{it.title}</p>
                <span className="mt-5 grid size-9 place-items-center justify-self-end rounded-full border border-line transition duration-[180ms] ease-brand group-hover:border-accent-2 group-hover:bg-accent-2 group-hover:text-on-accent">
                  <ArrowUR className="transition-transform duration-[180ms] group-hover:translate-x-0.5 group-hover:-translate-y-0.5" />
                </span>
              </motion.a>
            ))}
          </div>
        </Stagger>
      </div>
    </section>
  );
}
