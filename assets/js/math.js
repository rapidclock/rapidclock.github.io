// Renders maths on pages with `math: true` in front matter. kramdown turns
// $$...$$ into \(...\) inline and \[...\] for display maths; KaTeX's
// auto-render finds those delimiters. KaTeX is vendored in assets/vendor/.
document.addEventListener("DOMContentLoaded", () => {
  if (!window.renderMathInElement) return;
  window.renderMathInElement(document.querySelector(".prose") || document.body, {
    delimiters: [
      { left: "\\[", right: "\\]", display: true },
      { left: "\\(", right: "\\)", display: false },
    ],
    throwOnError: false,
  });
});
