// Conference, employer, project and tag lists: the name-filter box above the
// table. Typing keeps only rows whose first-column name contains the text
// (case-insensitive). A filter with `data-page-size` also splits the list into
// pages; the filter always looks at every row, whatever page is open. Both are
// kept in the address (?q=…&page=…), so going back from a project returns to
// the same place. With instant navigation the page is swapped without a
// reload, so wire on every visit, exactly like video.js does.
const wireConfFilter = () => {
  const input = document.querySelector(".conf-filter input[type='search']");
  if (!input || input.dataset.wired) return;
  const scope = input.closest(".md-content") || document;
  const table = scope.querySelector("table");
  if (!table) return;
  input.dataset.wired = "1";
  const filter = input.closest(".conf-filter");
  const rows = table.tBodies.length ? Array.from(table.tBodies[0].rows) : [];
  const nameOf = (row) => (row.cells[0] ? row.cells[0].textContent.trim() : "");
  const size = Number(filter.dataset.pageSize) || rows.length || 1;
  const paged = rows.length > size;
  const asked = new URLSearchParams(location.search);
  let page = 1;

  const pagers = paged ? ["Pages", "Pages, below the list"].map((label) => {
    const nav = document.createElement("nav");
    nav.className = "conf-pager";
    nav.setAttribute("aria-label", label);
    return nav;
  }) : [];
  const count = document.createElement("p");
  count.className = "conf-count";
  count.setAttribute("role", "status");
  if (paged) {
    filter.after(count, pagers[0]);
    table.closest(".conf-filter ~ *").after(pagers[1]);
  }

  const show = () => {
    const q = input.value.trim().toLowerCase();
    const found = rows.filter((row) => nameOf(row).toLowerCase().includes(q));
    const pages = Math.ceil(found.length / size);   // 0 without a match
    page = Math.max(1, Math.min(page, pages));
    const open = new Set(found.slice((page - 1) * size, page * size));
    for (const row of rows) row.style.display = open.has(row) ? "" : "none";
    if (!paged) return;
    const first = (page - 1) * size;
    count.textContent = found.length
      ? `${first + 1}–${first + open.size} of ${found.length.toLocaleString("en")}`
      : "No match";
    for (const nav of pagers) {
      nav.hidden = pages < 2;
      nav.replaceChildren(...Array.from({ length: pages }, (_, i) => {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = i + 1;
        button.title = `From ${nameOf(found[i * size])}`;
        button.setAttribute("aria-label", `Page ${i + 1}, from ${nameOf(found[i * size])}`);
        if (i + 1 === page) button.setAttribute("aria-current", "page");
        button.addEventListener("click", () => {
          page = i + 1;
          show();
          remember();
          nav.children[i].focus({ preventScroll: true });
          if (nav === pagers[1]) filter.scrollIntoView({ block: "center" });
        });
        return button;
      }));
    }
  };
  const remember = () => {
    if (!paged) return;
    const url = new URL(location.href);
    for (const [key, value] of [["q", input.value.trim()], ["page", page > 1 ? page : ""]]) {
      if (value) url.searchParams.set(key, value);
      else url.searchParams.delete(key);
    }
    history.replaceState(history.state, "", url);
  };

  input.addEventListener("input", () => { page = 1; show(); remember(); });
  if (paged) {
    input.value = asked.get("q") || "";
    page = Number.parseInt(asked.get("page"), 10) || 1;
    show();
  }
};
if (typeof document$ !== "undefined") document$.subscribe(wireConfFilter);
else document.addEventListener("DOMContentLoaded", wireConfFilter);
