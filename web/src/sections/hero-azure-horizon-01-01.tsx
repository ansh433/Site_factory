"use client";
// hero-azure-horizon-01-01 — centered stack over a full-bleed painterly horizon; scroll-scrubbed scenery
// (M2), infinite logo marquee (M1), signature CTA + secondary ↓ link.
import { motion, useScroll, useTransform } from "motion/react";
import { useRef } from "react";
import { ArrowLink, Cta } from "@/components/ui";
import { useImages } from "@/lib/images";
import { ease } from "@/lib/motion";

type C = { headline: string; sub: string; cta: string; cta_href: string; link: string; link_href: string; proof: string; logos: { name: string }[] };
const logoStyle = ["font-head italic", "text-[13px] font-bold uppercase tracking-[.12em] md:text-base", "font-semibold tracking-tight"];

export default function Hero({ c }: { c: C }) {
  const ref = useRef<HTMLElement>(null);
  const img = useImages();
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start start", "end start"] });
  const sceneY = useTransform(scrollYProgress, [0, 1], ["0%", "-18%"]);
  const sceneScale = useTransform(scrollYProgress, [0, 1], [1, 1.06]);
  const cloudX = useTransform(scrollYProgress, [0, 1], ["0%", "-8%"]);
  const cloudY = useTransform(scrollYProgress, [0, 1], ["0%", "-40%"]);
  const rise = (i: number) => ({ initial: { opacity: 0, y: 16 }, animate: { opacity: 1, y: 0 }, transition: { duration: 0.9, ease, delay: i * 0.12 } });

  return (
    <section ref={ref} id="top" data-tone="accent" className="relative flex min-h-svh flex-col overflow-hidden bg-[linear-gradient(180deg,var(--sky-top),var(--sky-mid)_55%,var(--sky-low))] text-on-accent">
      <motion.div aria-hidden className="absolute inset-0 origin-bottom bg-cover bg-bottom" style={{ y: sceneY, scale: sceneScale, backgroundImage: img.hero ? `url(${img.hero})` : undefined }} />
      {img.clouds && (
        <motion.div aria-hidden className="pointer-events-none absolute -inset-x-[10%] top-[30%] h-[30%] bg-cover bg-center opacity-20 mix-blend-screen [mask-image:linear-gradient(180deg,transparent,#000_35%,#000_55%,transparent)]"
          style={{ x: cloudX, y: cloudY, backgroundImage: `url(${img.clouds})` }} />
      )}
      <div aria-hidden className="absolute inset-x-0 bottom-0 h-[34%] bg-[linear-gradient(180deg,transparent,color-mix(in_srgb,var(--accent)_35%,transparent)_55%,var(--accent))]" />

      <div className="wrap relative z-10 flex flex-col items-center gap-[22px] pt-[clamp(120px,18vh,180px)] text-center">
        <motion.h1 className="h1 max-w-[14ch] text-balance" {...rise(0)}>{c.headline}</motion.h1>
        <motion.p className="max-w-[46ch] text-[clamp(15px,1.5vw,18px)] text-muted-on-accent" {...rise(1)}>{c.sub}</motion.p>
        <motion.div className="mt-1.5 flex flex-wrap items-center justify-center gap-5" {...rise(2)}>
          <Cta href={c.cta_href}>{c.cta}</Cta>
          <ArrowLink href={c.link_href} dir="d" className="text-on-accent hover:text-on-accent hover:opacity-85">{c.link}</ArrowLink>
        </motion.div>
      </div>

      <div className="relative z-10 mt-auto pb-7 text-center">
        <p className="mb-4 text-[13px] font-medium opacity-90 [text-shadow:0_1px_8px_rgba(0,0,0,.25)]">{c.proof}</p>
        <div aria-label="Clients" className="overflow-hidden [mask-image:linear-gradient(90deg,transparent,#000_12%,#000_88%,transparent)]">
          <motion.div className="flex w-max" animate={{ x: ["0%", "-50%"] }} transition={{ duration: 24, ease: "linear", repeat: Infinity }}>
            {[...c.logos, ...c.logos].map((l, i) => (
              <span key={i} aria-hidden={i >= c.logos.length} className={`whitespace-nowrap px-[clamp(22px,3vw,40px)] text-[clamp(17px,1.8vw,22px)] opacity-90 [text-shadow:0_1px_10px_rgba(0,0,0,.25)] ${logoStyle[i % 3]}`}>{l.name}</span>
            ))}
          </motion.div>
        </div>
      </div>
    </section>
  );
}
