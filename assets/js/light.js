// Moves a blurred copy of the mouse pointer behind the page and lights the buttons near the pointer.
// The copy takes the shape of the real pointer: an arrow, a hand over links or an I-beam over text.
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
  let pressed = false;
  let moving = false;

  // True when the point is on a line of selectable text that belongs directly to el.
  const onText = (el, px, py) => {
    if (getComputedStyle(el).userSelect === "none") return false;
    const range = document.createRange();
    for (const node of el.childNodes) {
      if (node.nodeType !== Node.TEXT_NODE || !node.data.trim()) continue;
      range.selectNodeContents(node);
      for (const r of range.getClientRects()) {
        if (px >= r.left && px < r.right && py >= r.top && py < r.bottom) {
          return true;
        }
      }
    }
    return false;
  };

  // Browsers do not report the pointer they draw for "cursor: auto", so text is detected from its position.
  const shapeAt = (px, py) => {
    const el = document.elementFromPoint(px, py);
    if (!el) return "arrow";
    const { cursor } = getComputedStyle(el);
    if (cursor === "pointer") return "hand";
    if (cursor === "text") return "text";
    return cursor === "auto" && onText(el, px, py) ? "text" : "arrow";
  };

  const step = () => {
    // The real pointer keeps its shape while a button is held, for example during a text selection.
    if (!pressed) reflection.dataset.shape = shapeAt(toX, toY);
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

  const wake = () => {
    if (moving) return;
    moving = true;
    requestAnimationFrame(step);
  };

  addEventListener(
    "pointermove",
    (event) => {
      if (event.pointerType === "touch") return;
      toX = event.clientX;
      toY = event.clientY;
      pressed = event.buttons !== 0;
      if (!started) {
        started = true;
        x = toX;
        y = toY;
        document.body.classList.add("pointer-seen");
      }
      wake();
    },
    { passive: true },
  );

  // Scrolling moves new content under a pointer that stays still.
  addEventListener("scroll", () => started && wake(), { passive: true });
})();
