// Renders maths on pages with `math: true` in front matter. kramdown turns
// $$...$$ into \(...\) inline and \[...\] for display maths; KaTeX's
// auto-render finds those delimiters. KaTeX is vendored in assets/vendor/.
// A display that is wider than the column (on a phone) is set a little smaller,
// down to 70 per cent. What is still too wide then scrolls (see .katex-display
// in site.css). Inside a closed fold nothing has a width yet, so the displays
// there are measured when the fold opens.
const SMALLEST = 0.7;

function fitDisplays(root) {
  const displays = [...root.querySelectorAll(".katex-display")];
  displays.forEach((d) => (d.style.fontSize = ""));
  const sizes = displays.map((d) => [d, d.clientWidth, d.scrollWidth]);
  for (const [d, column, formula] of sizes) {
    if (column && formula > column + 1) d.style.fontSize = `${Math.max(SMALLEST, (column - 1) / formula) * 100}%`;
  }
}

// A browser may break the line between a formula and the full stop after it.
// It does not when the last piece of the formula sits in a box without breaks.
function keepPunctuation(root) {
  root.querySelectorAll(".katex").forEach((formula) => {
    if (formula.closest(".katex-display")) return;
    const next = formula.parentElement.nextSibling;
    if (!next || next.nodeType !== Node.TEXT_NODE || !/^[.,;:?!)%\u201d\u2019]/.test(next.data)) return;
    const last = [...formula.querySelectorAll(".katex-html > .base")].pop();
    if (!last) return;
    const box = document.createElement("span");
    box.style.whiteSpace = "nowrap";
    last.before(box);
    box.append(last);
  });
}

document.addEventListener("DOMContentLoaded", () => {
  if (!window.renderMathInElement) return;
  const page = document.querySelector(".prose") || document.body;
  window.renderMathInElement(page, {
    delimiters: [
      { left: "\\[", right: "\\]", display: true },
      { left: "\\(", right: "\\)", display: false },
    ],
    throwOnError: false,
  });
  keepPunctuation(page);

  document.fonts.ready.then(() => fitDisplays(page));
  document.addEventListener("toggle", (e) => e.target.open && fitDisplays(e.target), true);
  let width = window.innerWidth;
  let waiting = 0;
  window.addEventListener("resize", () => {
    if (window.innerWidth === width) return;
    width = window.innerWidth;
    clearTimeout(waiting);
    waiting = setTimeout(() => fitDisplays(page), 150);
  });
});
