"use client";
import { motion } from "motion/react";
import type { ReactNode, SVGProps } from "react";
import { fadeUp, inView, stagger } from "@/lib/motion";

/* ---------- icons ---------- */
const S = { fill: "none", stroke: "currentColor", strokeLinecap: "round", strokeLinejoin: "round" } as const;
type P = SVGProps<SVGSVGElement>;
export const ArrowUR = (p: P) => <svg width="14" height="14" viewBox="0 0 14 14" {...S} strokeWidth={1.6} {...p}><path d="M4 10 10 4M5 4h5v5" /></svg>;
export const ArrowR = (p: P) => <svg width="14" height="14" viewBox="0 0 14 14" {...S} strokeWidth={1.6} {...p}><path d="M2 7h10M8 3l4 4-4 4" /></svg>;
export const ArrowD = (p: P) => <svg width="14" height="14" viewBox="0 0 14 14" {...S} strokeWidth={1.6} {...p}><path d="M7 2v10M3 8l4 4 4-4" /></svg>;
export const Chev = (p: P) => <svg width="14" height="14" viewBox="0 0 14 14" {...S} strokeWidth={1.6} {...p}><path d="M3 5l4 4 4-4" /></svg>;
export const Check = (p: P) => <svg width="11" height="11" viewBox="0 0 12 12" {...S} strokeWidth={2} {...p}><path d="M2.5 6.5l2.5 2.5 4.5-5" /></svg>;
export const Mark = (p: P) => <svg width="26" height="26" viewBox="0 0 26 26" {...S} strokeWidth={1.6} {...p}><circle cx="13" cy="13" r="11.5" /><path d="M4 16c3-2.5 6-3.5 9-1.5s6 1 9-1.5" /><circle cx="13" cy="10" r="3" /></svg>;
const I = (d: ReactNode) => (p: P) => <svg viewBox="0 0 32 32" {...S} strokeWidth={1.25} {...p}>{d}</svg>;
export const icons: Record<string, (p: P) => ReactNode> = {
  i_layers: I(<><path d="M16 4 4 10l12 6 12-6-12-6Z" /><path d="m4 16 12 6 12-6M4 22l12 6 12-6" /></>),
  i_flow: I(<><circle cx="7" cy="8" r="3" /><circle cx="25" cy="16" r="3" /><circle cx="7" cy="24" r="3" /><path d="M10 8h5a4 4 0 0 1 4 4v1M10 24h5a4 4 0 0 0 4-4v-1M19 16h3" /></>),
  i_spark: I(<><path d="M16 3v6M16 23v6M3 16h6M23 16h6M7 7l4 4M21 21l4 4M25 7l-4 4M11 21l-4 4" /><circle cx="16" cy="16" r="3" /></>),
  i_coins: I(<><ellipse cx="13" cy="9" rx="8" ry="3.5" /><path d="M5 9v6c0 2 3.6 3.5 8 3.5s8-1.5 8-3.5V9" /><path d="M11 21.5c.6 1.7 3.9 3 8 3 4.4 0 8-1.5 8-3.5v-6c0-1.6-2.3-2.9-5.5-3.3" /></>),
  i_grid: I(<><rect x="4" y="4" width="10" height="10" rx="2" /><rect x="18" y="4" width="10" height="10" rx="2" /><rect x="4" y="18" width="10" height="10" rx="2" /><rect x="18" y="18" width="10" height="10" rx="2" /></>),
  i_users: I(<><circle cx="12" cy="11" r="4.5" /><path d="M3.5 26c1-4.5 4.4-7 8.5-7s7.5 2.5 8.5 7" /><circle cx="23" cy="12" r="3.5" /><path d="M22 19c3.4 0 5.8 2 6.5 5.5" /></>),
  i_shield: I(<><path d="M16 3 5 7v8c0 7 4.7 11.8 11 14 6.3-2.2 11-7 11-14V7L16 3Z" /><path d="m11 16 3.5 3.5L21 13" /></>),
};

/* ---------- signature controls ---------- */
// Surface pill + dark arrow box. Hover: surface darkens, arrow nudges up-right. Active: scale .98.
export function Cta({ href = "#", children, small, className = "" }: { href?: string; children: ReactNode; small?: boolean; className?: string }) {
  return (
    <a href={href} className={`group inline-flex items-center gap-3.5 rounded-tk-sm bg-surface font-semibold leading-none text-ink transition duration-[180ms] ease-brand hover:bg-[color-mix(in_srgb,var(--surface)_93%,var(--text))] active:scale-[.98] ${small ? "py-1 pr-1 pl-3.5 text-sm" : "py-1.5 pr-1.5 pl-[18px] text-[15px]"} ${className}`}>
      {children}
      <span className={`grid place-items-center overflow-hidden rounded-lg bg-accent-2 text-on-accent ${small ? "size-[30px]" : "size-9"}`}>
        <ArrowUR className="transition-transform duration-[180ms] ease-brand group-hover:translate-x-0.5 group-hover:-translate-y-0.5" />
      </span>
    </a>
  );
}

export function ArrowLink({ href = "#", children, dir = "r", className = "" }: { href?: string; children: ReactNode; dir?: "r" | "ur" | "d"; className?: string }) {
  const Icon = dir === "ur" ? ArrowUR : dir === "d" ? ArrowD : ArrowR;
  const move = dir === "ur" ? "group-hover:translate-x-[3px] group-hover:-translate-y-[3px]" : dir === "d" ? "group-hover:translate-y-[3px]" : "group-hover:translate-x-[3px]";
  return (
    <a href={href} className={`group inline-flex items-center gap-2 text-[15px] font-semibold transition-colors duration-[180ms] hover:text-accent active:opacity-60 ${className}`}>
      {children}
      <Icon className={`transition-transform duration-[180ms] ease-brand ${move}`} />
    </a>
  );
}

export function OutlineButton({ href = "#", children }: { href?: string; children: ReactNode }) {
  return (
    <a href={href} className="group inline-flex items-center gap-2.5 justify-self-start rounded-full border border-line bg-surface px-[18px] py-[11px] text-sm font-semibold transition duration-[180ms] ease-brand hover:border-ink hover:bg-bg active:scale-[.98]">
      {children}
      <ArrowR className="transition-transform duration-[180ms] ease-brand group-hover:translate-x-[3px]" />
    </a>
  );
}

/* ---------- entrance helpers ---------- */
export function Reveal({ children, className = "", delay = 0, as = "div" }: { children: ReactNode; className?: string; delay?: number; as?: "div" | "li" | "article" | "span" }) {
  const M = motion[as] as typeof motion.div;
  return (
    <M className={className} initial="hidden" whileInView="show" viewport={inView} variants={fadeUp} transition={{ delay }}>
      {children}
    </M>
  );
}

export function Stagger({ children, className = "", step = 0.08, as = "div" }: { children: ReactNode; className?: string; step?: number; as?: "div" | "ul" }) {
  const M = motion[as] as typeof motion.div;
  return (
    <M className={className} initial="hidden" whileInView="show" viewport={inView} variants={stagger(step)}>
      {children}
    </M>
  );
}
export const Item = motion.div;
export const ItemLi = motion.li;
export const ItemArticle = motion.article;
export const ItemA = motion.a;
export { fadeUp };
