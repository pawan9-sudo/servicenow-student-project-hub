(function () {
  const KEY = "sn-hub-faculty-names-v1";
  const rows = Array.prototype.slice.call(document.querySelectorAll("[data-student-row]"));
  if (!rows.length) return;

  function load() {
    try {
      return JSON.parse(localStorage.getItem(KEY) || "{}");
    } catch (err) {
      return {};
    }
  }

  function save(map) {
    localStorage.setItem(KEY, JSON.stringify(map));
  }

  const saved = load();
  rows.forEach(function (row) {
    const input = row.querySelector("input[data-name]");
    const slot = row.getAttribute("data-student-row");
    if (saved[slot]) input.value = saved[slot];
    input.addEventListener("input", function () {
      const map = load();
      map[slot] = input.value.trim();
      save(map);
    });
  });

  function csvEscape(value) {
    const text = String(value == null ? "" : value);
    if (/[",\n]/.test(text)) return '"' + text.replace(/"/g, '""') + '"';
    return text;
  }

  const exportBtn = document.getElementById("export-csv");
  if (exportBtn) {
    exportBtn.addEventListener("click", function () {
      const lines = [
        [
          "Student slot",
          "Student name",
          "Project number",
          "Project title",
          "Package",
          "Suggested repository",
        ].join(","),
      ];
      rows.forEach(function (row) {
        lines.push(
          [
            row.getAttribute("data-student-row"),
            row.querySelector("input[data-name]").value.trim(),
            row.getAttribute("data-project"),
            row.getAttribute("data-title"),
            row.getAttribute("data-package"),
            row.getAttribute("data-repo"),
          ]
            .map(csvEscape)
            .join(",")
        );
      });
      const blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "student-assignment-list.csv";
      a.click();
      URL.revokeObjectURL(url);
    });
  }

  const clearBtn = document.getElementById("clear-names");
  if (clearBtn) {
    clearBtn.addEventListener("click", function () {
      localStorage.removeItem(KEY);
      rows.forEach(function (row) {
        row.querySelector("input[data-name]").value = "";
      });
    });
  }
})();
