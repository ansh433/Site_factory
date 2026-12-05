/* Shared behavior: reveal-on-scroll, in-view flags for looping widgets, reduced-motion flag. */
window.SF = window.SF || {};
SF.reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
SF.onView = function (el, enter, leave, opts) {
  const io = new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? enter(e.target) : leave && leave(e.target)), opts || { threshold: .25 });
  io.observe(el); return io;
};
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('[data-stagger]').forEach(g => {
    const step = +g.dataset.stagger || 80;
    g.querySelectorAll(':scope > .reveal, :scope .reveal-item').forEach((el, i) => { el.classList.add('reveal'); el.style.setProperty('--d', (i * step) + 'ms'); });
  });
  document.querySelectorAll('.reveal').forEach(el => {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .15 });
    io.observe(el);
  });
});
