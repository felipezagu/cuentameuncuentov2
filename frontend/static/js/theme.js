(() => {
  const btn = document.getElementById("toggle-theme");
  if (!btn) return;

  const apply = (mode) => {
    if (mode === "dark") {
      document.body.classList.add("dark-mode");
      btn.textContent = "☀️";
    } else {
      document.body.classList.remove("dark-mode");
      btn.textContent = "🌙";
    }
    btn.setAttribute("aria-label", mode === "dark" ? "Cambiar a modo día" : "Cambiar a modo noche");
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", mode === "dark" ? "#151238" : "#fff6e3");
    try {
      window.localStorage.setItem("cuc_theme", mode);
    } catch (e) {
      // sin storage
    }
  };

  let stored = null;
  try {
    stored = window.localStorage.getItem("cuc_theme");
  } catch (e) {
    stored = null;
  }
  if (stored === "dark" || stored === "light") {
    apply(stored);
  } else {
    apply("dark");
  }

  btn.addEventListener("click", () => {
    const nextMode = document.body.classList.contains("dark-mode") ? "light" : "dark";
    apply(nextMode);
  });
})();
