"use client";
// manifesto-azure-horizon-01-01 — full-viewport accent canvas; phrases reveal blur→sharp with 90ms stagger (M3);
// one-shot halftone dot wave behind the text (M4); center hairline scroll cue.
import { motion, useInView, useReducedMotion } from "motion/react";
import { useEffect, useRef } from "react";
import { ease } from "@/lib/motion";

type Seg = { t: string; cls: "em" | "soft" };
type C = { anchor?: string; p1: Seg[]; p2: Seg[] };

function DotWave({ play }: { play: boolean }) {
  const ref = useRef<HTMLCanvasElement>(null);
  const reduced = useReducedMotion();
  useEffect(() => {
    const cv = ref.current; if (!cv || !play) return;
    const ctx = cv.getContext("2d")!; const dpr = Math.min(2, devicePixelRatio || 1);
    const w = (cv.width = cv.offsetWidth * dpr), h = (cv.height = cv.offsetHeight * dpr);
    let raf = 0, start = 0;
    const draw = (ts: number) => {
      if (!start) start = ts;
      const t = reduced ? 9 : (ts - start) / 1100, gap = 16 * dpr, cx = w / 2, cy = h / 2, maxR = Math.hypot(cx, cy);
      ctx.clearRect(0, 0, w, h); ctx.fillStyle = "#fff";
      for (let y = gap / 2; y < h; y += gap) for (let x = gap / 2; x < w; x += gap) {
        const k = Math.exp(-(((Math.hypot(x - cx, y - cy) / maxR - t * 1.2) * 6) ** 2));
        ctx.globalAlpha = 0.06 + 0.5 * k * Math.max(0, 1 - t * 0.7);
        ctx.beginPath(); ctx.arc(x, y, (0.6 + 1.6 * k) * dpr, 0, 6.283); ctx.fill();
      }
      if (t < 1.6) raf = requestAnimationFrame(draw);
    };
    const id = setTimeout(() => (raf = requestAnimationFrame(draw)), 200);
    return () => { clearTimeout(id); cancelAnimationFrame(raf); };
  }, [play, reduced]);
  return <canvas ref={ref} aria-hidden className="pointer-events-none absolute inset-0 size-full" />;
}

const seg = {
  hidden: { opacity: 0, filter: "blur(8px)" },
  show: { opacity: 1, filter: "blur(0px)", transition: { duration: 0.65, ease } },
};

export default function Manifesto({ c }: { c: C }) {
  const ref = useRef<HTMLElement>(null);
  const seen = useInView(ref, { amount: 0.35 });
  const para = (segs: Seg[]) => (
    <p className="[&+p]:mt-[1.1em]">
      {segs.map((s, i) => (
        <motion.span key={i} variants={seg} className={`${s.cls === "em" ? "font-semibold" : "font-light text-muted-on-accent"}`}>{s.t + " "}</motion.span>
      ))}
    </p>
  );
  return (
    <section ref={ref} id={c.anchor ?? "manifesto"} data-tone="accent" className="relative grid min-h-svh place-items-center overflow-hidden bg-accent text-on-accent">
      <DotWave play={seen} />
      <motion.div className="wrap relative z-10 max-w-[30ch] py-[120px] text-center font-head text-[clamp(24px,3.4vw,40px)] leading-[1.28] tracking-[-.015em]"
        initial="hidden" animate={seen ? "show" : "hidden"} variants={{ hidden: {}, show: { transition: { staggerChildren: 0.09 } } }}>
        {para(c.p1)}
        {para(c.p2)}
      </motion.div>
      <motion.span aria-hidden className="absolute bottom-7 left-1/2 h-14 w-px origin-top bg-[linear-gradient(var(--on-accent),transparent)]"
        animate={{ scaleY: [0, 1, 1], opacity: [0.7, 0.7, 0] }} transition={{ duration: 2.4, ease, repeat: Infinity }} />
    </section>
  );
}
