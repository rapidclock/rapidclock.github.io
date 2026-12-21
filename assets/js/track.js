// Track pages: remember which pages the reader has finished, and show where
// the current page sits on the route they picked on the track's map.
//
// localStorage keys (shared with learning-map.js):
//   cs_visited          JSON list of page URLs read as far as "Check yourself"
//   cs_route_<track>    id of the route picked on the map, if any

const VISITED = "cs_visited";

export function visited() {
  try {
    return new Set(JSON.parse(localStorage.getItem(VISITED) || "[]"));
  } catch (_) {
    return new Set();
  }
}

export function markVisited(url) {
  const v = visited();
  if (v.has(url)) return;
  v.add(url);
  localStorage.setItem(VISITED, JSON.stringify([...v]));
}

function main() {
  const dataEl = document.getElementById("track-data");
  if (!dataEl) return;
  const data = JSON.parse(dataEl.textContent);
  const here = location.pathname.replace(/index\.html$/, "");

  // A page counts as read once its "Check yourself" heading comes into view.
  const check = document.getElementById("check-yourself") || Array.from(document.querySelectorAll(".prose h2")).find((h) => /^Check yourself/.test(h.textContent));
  if (check && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting)) {
        markVisited(here);
        io.disconnect();
      }
    });
    io.observe(check);
  }

  const bar = document.querySelector(".route-bar");
  const routeId = localStorage.getItem(`cs_route_${data.id}`);
  const route = data.routes.find((r) => r.id === routeId);
  if (!bar || !route) return;
  const i = route.pages.indexOf(here);
  if (i < 0) return;
  const title = (u) => data.pages.find((p) => p.url === u)?.title || u;
  const link = (u, label, rel) => {
    const a = document.createElement("a");
    a.href = u;
    a.rel = rel;
    a.textContent = label;
    return a;
  };
  const text = document.createElement("span");
  text.className = "route-bar-text";
  text.textContent = `${route.title}: step ${i + 1} of ${route.pages.length}`;
  bar.append(text);
  if (i > 0) bar.append(link(route.pages[i - 1], `Previous: ${title(route.pages[i - 1])}`, "prev"));
  if (i < route.pages.length - 1) bar.append(link(route.pages[i + 1], `Next: ${title(route.pages[i + 1])}`, "next"));
  const leave = document.createElement("button");
  leave.type = "button";
  leave.className = "route-bar-leave";
  leave.textContent = "Leave route";
  leave.addEventListener("click", () => {
    localStorage.removeItem(`cs_route_${data.id}`);
    bar.hidden = true;
  });
  bar.append(leave);
  bar.hidden = false;
}

main();
