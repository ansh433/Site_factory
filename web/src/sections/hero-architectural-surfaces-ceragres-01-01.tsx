"use client";

import Image from "next/image";
import { motion } from "motion/react";
import { ArrowR } from "@/components/ui";
import { useImages } from "@/lib/images";
import { ease } from "@/lib/motion";

type HeroContent = { badge: string; headline: string; manifesto: string; cta: string; cta_href: string };

export default function ArchitecturalHero({ c }: { c: HeroContent }): React.ReactElement {
  const img = useImages();
  return <section id="top" className="relative flex min-h-[750px] items-end overflow-hidden bg-ink text-surface"><Image src={img.hero ?? ""} alt="Warm terracotta tiled architectural bathroom" fill priority sizes="100vw" className="object-cover" /><div aria-hidden className="absolute inset-0 bg-[color-mix(in_srgb,var(--text)_58%,transparent)]" /><div className="relative z-10 mx-auto flex w-full max-w-[1694px] flex-col gap-8 px-5 pb-12 pt-36 min-[900px]:gap-10 min-[900px]:px-12 min-[900px]:pb-16"><motion.a href="#offer" initial={{ opacity: 0, transform: "translateY(12px)" }} animate={{ opacity: 1, transform: "translateY(0)" }} transition={{ duration: 0.3, ease }} className="flex w-fit items-center gap-3 border border-surface px-3 py-2 font-mono text-[11px] uppercase tracking-[.08em] transition-colors duration-[180ms] hover:bg-surface hover:text-ink"><span className="size-8 bg-accent" />{c.badge}<ArrowR className="transition-transform duration-[180ms] group-hover:translate-x-1" /></motion.a><motion.h1 initial={{ opacity: 0, transform: "translateY(18px)" }} animate={{ opacity: 1, transform: "translateY(0)" }} transition={{ duration: 0.45, delay: 0.06, ease }} className="max-w-[1200px] font-head text-[clamp(3.5rem,12vw,11.5rem)] font-medium uppercase leading-[.86] tracking-[-.075em] text-balance">{c.headline}</motion.h1><motion.div initial={{ opacity: 0, transform: "translateY(14px)" }} animate={{ opacity: 1, transform: "translateY(0)" }} transition={{ duration: 0.35, delay: 0.14, ease }} className="max-w-[560px]"><p className="text-base leading-6 text-[color-mix(in_srgb,var(--surface)_88%,transparent)] min-[700px]:text-lg">{c.manifesto}</p><a href={c.cta_href} className="group mt-6 inline-flex items-center gap-4 border border-surface px-4 py-3 font-mono text-xs uppercase tracking-[.08em] transition-colors duration-[180ms] hover:bg-surface hover:text-ink">{c.cta}<ArrowR className="transition-transform duration-[180ms] group-hover:translate-x-1" /></a></motion.div></div></section>;
}
