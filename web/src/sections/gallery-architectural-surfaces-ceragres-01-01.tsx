"use client";

import Image from "next/image";
import { motion } from "motion/react";
import { ArrowR } from "@/components/ui";
import { useImages } from "@/lib/images";
import { ease } from "@/lib/motion";

type Project = { category: string; year: string; location: string; name: string; image: string; alt: string };
type GalleryContent = { headline: string; link: string; projects: Project[] };

export default function ArchitecturalGallery({ c }: { c: GalleryContent }): React.ReactElement {
  const img = useImages();
  return <section id="projects" className="bg-bg px-5 py-20 min-[900px]:px-12"><div className="mx-auto max-w-[1694px]"><div className="mb-12 flex items-end justify-between gap-5 border-b border-line pb-5"><h2 className="font-head text-[clamp(2.5rem,5vw,4rem)] leading-none tracking-[-.05em]">{c.headline}</h2><a href="#contact" className="hidden items-center gap-2 font-mono text-xs uppercase min-[700px]:inline-flex">{c.link}<ArrowR /></a></div><div className="grid gap-x-10 gap-y-14 min-[760px]:grid-cols-2">{c.projects.map((project, i) => <motion.article key={project.name} initial={{ opacity: 0, transform: "translateY(18px)" }} whileInView={{ opacity: 1, transform: "translateY(0)" }} viewport={{ once: true, amount: .2 }} transition={{ duration: .35, delay: i * .05, ease }}><div className="group relative aspect-[3/2] overflow-hidden"><Image src={img[project.image] ?? ""} alt={project.alt} fill sizes="(min-width: 760px) 50vw, 100vw" className="object-cover transition-[filter,transform] duration-[180ms] ease-brand group-hover:scale-[1.02] group-hover:brightness-105" /></div><div className="grid grid-cols-3 gap-2 border-b border-line py-3 font-mono text-[10px] uppercase tracking-[.08em] text-muted"><span>{project.category}</span><span className="text-center">{project.year}</span><span className="text-right">{project.location}</span></div><div className="flex items-start justify-between gap-4 pt-3"><h3 className="font-head text-2xl tracking-[-.035em]">{project.name}</h3><a href="#contact" aria-label={`View ${project.name}`} className="group grid size-11 shrink-0 place-items-center border border-ink transition-colors duration-[180ms] hover:bg-ink hover:text-surface"><ArrowR className="transition-transform duration-[180ms] group-hover:translate-x-1" /></a></div></motion.article>)}</div><a href="#contact" className="mt-12 flex items-center justify-center gap-2 border border-ink px-4 py-3 font-mono text-xs uppercase min-[700px]:hidden">{c.link}<ArrowR /></a></div></section>;
}
