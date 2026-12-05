// Shared motion language: medium pace, smooth editorial ease-out, no overshoot.
export const ease = [0.22, 1, 0.36, 1] as const;
export const dur = 0.55;
export const fadeUp = {
  hidden: { opacity: 0, y: 20 },
  show: { opacity: 1, y: 0, transition: { duration: 0.5, ease } },
};
export const stagger = (step = 0.08) => ({ hidden: {}, show: { transition: { staggerChildren: step } } });
export const inView = { once: true, amount: 0.15 } as const;
