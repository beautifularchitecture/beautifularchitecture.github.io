// Moves a blurred copy of the mouse pointer behind the page and lights the buttons near the pointer.
// The script does nothing on touch screens or when the visitor asks the device for less motion.
(function () {
  "use strict";

  const REACH = 260; // px: buttons further from the pointer than REACH are not lit
  const LIT =
    ".btn, .social-icons li a, .share-icons .share-link, .header .nav-link";

  if (
    !matchMedia("(prefers-reduced-motion: no-preference) and (hover: hover)")
      .matches
  ) {
    return;
  }

  const layer = (name) => {
    const el = document.createElement("div");
    el.className = name;
    el.setAttribute("aria-hidden", "true");
    document.body.append(el);
    return el;
  };
  const glow = layer("pointer-glow");
  const reflection = layer("pointer-reflection");

  let x = 0;
  let y = 0;
  let toX = 0;
  let toY = 0;
  let started = false;
  let moving = false;

  const step = () => {
    x += (toX - x) * 0.18;
    y += (toY - y) * 0.18;
    glow.style.transform = `translate(${x}px, ${y}px)`;
    reflection.style.transform = `translate(${x + 9}px, ${y + 11}px)`;
    for (const el of document.querySelectorAll(LIT)) {
      const r = el.getBoundingClientRect();
      const near =
        r.width &&
        x > r.left - REACH &&
        x < r.right + REACH &&
        y > r.top - REACH &&
        y < r.bottom + REACH;
      el.style.setProperty("--x", near ? `${x - r.left}px` : "-999px");
      el.style.setProperty("--y", near ? `${y - r.top}px` : "-999px");
    }
    moving = Math.hypot(toX - x, toY - y) > 0.5;
    if (moving) requestAnimationFrame(step);
  };

  addEventListener(
    "pointermove",
    (event) => {
      if (event.pointerType === "touch") return;
      toX = event.clientX;
      toY = event.clientY;
      if (!started) {
        started = true;
        x = toX;
        y = toY;
        document.body.classList.add("pointer-seen");
      }
      if (!moving) {
        moving = true;
        requestAnimationFrame(step);
      }
    },
    { passive: true },
  );
})();
