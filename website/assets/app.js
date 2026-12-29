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

  function openStudent() {
    var target = location.hash && document.getElementById(location.hash.slice(1));
    if (target && target.classList.contains("student")) {
      target.open = true;
      target.scrollIntoView();
    }
  }
  openStudent();
  window.addEventListener("hashchange", openStudent);
  document.querySelectorAll(".jump").forEach(function (link) {
    link.addEventListener("click", function () {
      var target = document.getElementById(link.getAttribute("href").slice(1));
      if (target) target.open = true;
    });
  });

  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var text = btn.parentNode.querySelector(".desc-text");
      function done(label) {
        btn.textContent = label;
        setTimeout(function () { btn.textContent = "Copy description"; }, 2000);
      }
      function selectText() {
        var range = document.createRange();
        range.selectNodeContents(text);
        var sel = window.getSelection();
        sel.removeAllRanges();
        sel.addRange(range);
        done("Selected, press Copy");
      }
      if (!navigator.clipboard) return selectText();
      navigator.clipboard.writeText(text.textContent).then(function () { done("Copied"); }, selectText);
    });
  });

  document.querySelectorAll("[data-readme]").forEach(function (btn) {
    var cached = null;
    function load() {
      if (cached) return Promise.resolve(cached);
      return fetch(btn.getAttribute("data-readme")).then(function (r) {
        if (!r.ok) throw new Error("fetch failed");
        return r.text();
      }).then(function (t) { cached = t; return t; });
    }
    var holder = btn.closest("details");
    function preload() { load().catch(function () {}); }
    if (!holder || holder.open) preload();
    else holder.addEventListener("toggle", function () { if (holder.open) preload(); });
    btn.addEventListener("click", function () {
      function done(label) {
        btn.textContent = label;
        setTimeout(function () { btn.textContent = "Copy README"; }, 2500);
      }
      var text = load();
      var copy;
      if (cached && navigator.clipboard) {
        copy = navigator.clipboard.writeText(cached);
      } else if (window.ClipboardItem && navigator.clipboard && navigator.clipboard.write) {
        copy = navigator.clipboard.write([new ClipboardItem({ "text/plain": text.then(function (t) { return new Blob([t], { type: "text/plain" }); }) })]);
      } else {
        copy = text.then(function (t) { return navigator.clipboard.writeText(t); });
      }
      copy.then(function () { done("Copied"); }, function () { done("Open View README text"); });
    });
  });

  function sizeDiagrams() {
    document.querySelectorAll(".diagram").forEach(function (panel) {
      var svg = panel.querySelector("svg");
      if (!svg) return;
      var box = svg.viewBox && svg.viewBox.baseVal;
      var natural = box && box.width ? box.width : svg.getBoundingClientRect().width;
      var available = panel.clientWidth - 24;
      panel.classList.remove("can-scroll");
      svg.style.width = Math.round(natural) + "px";
      svg.style.maxWidth = Math.round(natural) + "px";
      if (natural > available + 8) {
        svg.style.maxWidth = "none";
        panel.classList.add("can-scroll");
      }
    });
  }

  if (window.mermaid) {
    window.mermaid.initialize({
      startOnLoad: false,
      theme: "base",
      securityLevel: "strict",
      themeVariables: {
        background: "#f8fafc",
        primaryColor: "#ffffff",
        primaryTextColor: "#122033",
        primaryBorderColor: "#1c3d66",
        lineColor: "#1c3d66",
        secondaryColor: "#fff4ea",
        tertiaryColor: "#f6f8fb",
        textColor: "#122033",
        mainBkg: "#ffffff",
        nodeBorder: "#1c3d66",
        clusterBkg: "#f6f8fb",
        titleColor: "#0b1f3a",
        edgeLabelBackground: "#ffffff",
        actorBkg: "#ffffff",
        actorBorder: "#1c3d66",
        actorTextColor: "#122033",
        actorLineColor: "#1c3d66",
        signalColor: "#1c3d66",
        signalTextColor: "#122033",
        labelBoxBkgColor: "#ffffff",
        labelBoxBorderColor: "#1c3d66",
        labelTextColor: "#122033",
        loopTextColor: "#122033",
        noteBkgColor: "#fff4ea",
        noteTextColor: "#122033",
        noteBorderColor: "#e87722",
        activationBkgColor: "#fff4ea",
        sequenceNumberColor: "#ffffff"
      },
      flowchart: { htmlLabels: true, padding: 12, nodeSpacing: 36, rankSpacing: 48 },
      sequence: { actorMargin: 48, messageMargin: 36, mirrorActors: false }
    });
    window.mermaid.run({ querySelector: ".mermaid" }).then(function () {
      sizeDiagrams();
      window.addEventListener("resize", sizeDiagrams);
    }).catch(function () {
      sizeDiagrams();
    });
  }
})();
