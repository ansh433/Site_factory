"use client";
// process-azure-horizon-01-01 — 3 equal tall cards stepping accent → dark → surface; line icon top-left,
// "01." top-right, empty middle, H3 + copy bottom; 80ms entrance stagger (M9), lift on hover.
import { motion } from "motion/react";
import { Reveal, Stagger, icons, fadeUp } from "@/components/ui";
import { ease } from "@/lib/motion";

type C = { anchor?: string; headline: string; steps: { n: string; icon: string; title: string; body: string }[] };
const skin = ["bg-accent text-on-accent", "bg-accent-2 text-on-accent", "bg-surface text-ink border border-line shadow-card"];

export default function Process({ c }: { c: C }) {
  return (
    <section id={c.anchor ?? "process"} data-tone="light" className="sec grain">
      <div className="wrap">
        <Reveal><h2 className="h2 mb-[clamp(36px,5vw,64px)] max-w-[18ch]">{c.headline}</h2></Reveal>
        <Stagger className="grid gap-4 min-[900px]:grid-cols-3 min-[900px]:gap-5">
          {c.steps.map((s, i) => {
            const Icon = icons[s.icon] ?? icons.i_layers;
            return (
              <motion.article key={s.n} variants={fadeUp} whileHover={{ y: -4, transition: { duration: 0.4, ease } }}
                className={`flex min-h-[clamp(340px,36vw,440px)] flex-col justify-between rounded-tk-lg p-[clamp(24px,2.6vw,32px)] ${skin[i % 3]}`}>
                <div className="flex items-start justify-between"><Icon className="size-[34px]" /><span className="font-head text-lg opacity-80">{s.n}.</span></div>
                <div><h3 className="h3">{s.title}</h3><p className="mt-3 max-w-[34ch] text-[15px] opacity-80">{s.body}</p></div>
              </motion.article>
            );
          })}
        </Stagger>
      </div>
    </section>
  );
}
