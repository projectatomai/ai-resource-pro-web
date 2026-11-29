// Shared moves, so every scene lands and leaves the same way.
window.Film = (tl) => ({
  land(targets, at, options = {}) {
    tl.fromTo(targets, { opacity: 0, filter: "blur(8px)", ...options.from }, { opacity: 1, filter: "blur(0px)", duration: 0.26, ease: "power4.out", stagger: options.stagger || 0, ...options.to }, at);
  },
  rise(targets, at) {
    tl.fromTo(targets, { opacity: 0, y: 40, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.32, ease: "power4.out" }, at);
  },
  leave(targets, at) {
    tl.to(targets, { opacity: 0, filter: "blur(8px)", duration: 0.2, ease: "power2.in" }, at);
  },
  card(card, body, at) {
    tl.fromTo(card, { opacity: 0, scale: 0.92, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.55, ease: "expo.out" }, at);
    tl.fromTo(body, { clipPath: "inset(0% 0% 100% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 0.8, ease: "power2.inOut" }, at + 0.25);
  },
  cardOut(card, at) {
    tl.to(card, { opacity: 0, scale: 1.08, filter: "blur(12px)", duration: 0.3, ease: "power3.in" }, at);
  },
  mark(targets, at) {
    tl.fromTo(targets, { color: "#f8fafc" }, { color: "#7cc4f2", duration: 0.2, ease: "power2.out" }, at);
  },
  open(frame, at) {
    tl.fromTo(frame, { opacity: 0 }, { opacity: 1, duration: 0.45, ease: "power2.out" }, at);
  },
  camera(mover, at, scale, x, y, duration = 0.9) {
    tl.to(mover, { scale, x, y, duration, ease: "power2.inOut", transformOrigin: "0px 0px" }, at);
  },
});
