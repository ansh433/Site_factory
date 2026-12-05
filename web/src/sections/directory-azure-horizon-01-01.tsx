"use client";
// directory-azure-horizon-01-01 — muted one-line intro + large display-type list of links with ↗ on hairline rows;
// hover recolors, indents and nudges the arrow. Desktop: intro left (1fr), list right (2fr).
import { motion } from "motion/react";
import { ArrowUR, Reveal, Stagger, fadeUp } from "@/components/ui";

type C = { anchor?: string; intro: string; items: string[] };

export default function Directory({ c }: { c: C }) {
  return (
    <section id={c.anchor ?? "industries"} data-tone="light" className="sec grain">
      <div className="wrap grid gap-[22px] min-[900px]:grid-cols-[1fr_2fr] min-[900px]:gap-10">
        <Reveal><p className="max-w-[30ch] text-[15px] text-muted">{c.intro}</p></Reveal>
        <Stagger as="ul" step={0.05}>
          {c.items.map((t) => (
            <motion.li key={t} variants={fadeUp}>
              <a href="#" className="group flex items-center justify-between border-b border-line py-3.5 font-head text-[clamp(24px,2.8vw,34px)] tracking-[-.015em] transition-all duration-[550ms] ease-brand hover:pl-2.5 hover:text-accent [li:first-child>&]:border-t">
                {t}<ArrowUR className="size-5 transition-transform duration-[180ms] ease-brand group-hover:translate-x-[3px] group-hover:-translate-y-[3px]" />
              </a>
            </motion.li>
          ))}
        </Stagger>
      </div>
    </section>
  );
}
