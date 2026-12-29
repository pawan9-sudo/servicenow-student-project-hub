(function () {
  const toggle = document.querySelector("[data-nav-toggle]");
  const nav = document.querySelector("[data-nav]");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  const grid = document.getElementById("project-grid");
  if (grid && window.HUB_PROJECTS) {
    const search = document.getElementById("search");
    const filters = document.querySelectorAll("[data-filter]");
    const count = document.getElementById("result-count");
    const empty = document.getElementById("empty-state");
    let active = "all";

    function render() {
      const q = (search.value || "").trim().toLowerCase();
      const items = window.HUB_PROJECTS.filter(function (p) {
        const hay = [p.number, p.title, p.category, p.description, p.skills.join(" "), p.difficulty]
          .join(" ")
          .toLowerCase();
        const catOk = active === "all" || p.category === active;
        return catOk && (!q || hay.indexOf(q) !== -1);
      });
      grid.innerHTML = items
        .map(function (p, i) {
          return (
            '<article class="card" style="animation-delay:' +
            i * 30 +
            'ms">' +
            '<div class="card-top"><span class="num">' +
            p.slot +
            '</span><span class="pill">' +
            p.difficulty +
            "</span></div>" +
            "<h3>" +
            p.title +
            "</h3>" +
            "<p>" +
            p.description +
            "</p>" +
            '<div class="meta"><span class="pill navy">' +
            p.category +
            '</span><span class="pill navy">Student ' +
            p.slot +
            "</span></div>" +
            "<p><strong>Skills:</strong> " +
            p.skills.join(", ") +
            "</p>" +
            '<div class="card-actions">' +
            '<a class="btn btn-navy" href="projects/' +
            p.page +
            '">Open project</a>' +
            '<a class="btn btn-line" href="' +
            p.download +
            '" download>Download package</a>' +
            "</div></article>"
          );
        })
        .join("");
      if (count) count.textContent = String(items.length);
      if (empty) empty.style.display = items.length ? "none" : "block";
    }

    search.addEventListener("input", render);
    filters.forEach(function (btn) {
      btn.addEventListener("click", function () {
        active = btn.getAttribute("data-filter");
        filters.forEach(function (b) {
          b.classList.toggle("active", b === btn);
        });
        render();
      });
    });
    render();
  }

  if (window.mermaid) {
    window.mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "strict" });
  }
})();
