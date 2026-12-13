"use client";

import Image from "next/image";
import { motion } from "motion/react";
import { useImages } from "@/lib/images";

type Category = { title: string; image: string; alt: string };
type ServicesContent = { headline: string; categories: Category[] };

export default function ArchitecturalServices({ c }: { c: ServicesContent }): React.ReactElement {
  const img = useImages();
  return <section id="offer" className="bg-bg px-5 pb-24 pt-16 min-[900px]:px-12"><div className="mx-auto max-w-[1694px]"><h2 className="mb-12 text-center font-head text-[clamp(2.5rem,5vw,4rem)] leading-none tracking-[-.05em]">{c.headline}</h2><div className="grid grid-cols-2 gap-x-4 gap-y-10 min-[900px]:grid-cols-3 min-[900px]:gap-x-8 min-[900px]:gap-y-14">{c.categories.map((category, i) => <motion.a href="#contact" key={category.title} initial={{ opacity: 0 }} whileInView={{ opacity: 1 }} viewport={{ once: true, amount: .2 }} transition={{ duration: .3, delay: i * .04 }} className="group"><div className="relative aspect-square overflow-hidden"><Image src={img[category.image] ?? ""} alt={category.alt} fill sizes="(min-width: 900px) 33vw, 50vw" className="object-cover transition-[filter,transform] duration-[180ms] group-hover:scale-[1.02] group-hover:brightness-105" /></div><h3 className="pt-4 text-center font-mono text-[11px] uppercase tracking-[.08em] transition-opacity duration-[180ms] group-hover:opacity-55">{category.title}</h3></motion.a>)}</div></div></section>;
}
