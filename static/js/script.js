// =============================================================
// AndesCode Summit 2026 — Interacciones UI
// =============================================================

document.addEventListener("DOMContentLoaded", () => {
  // ---------- Menú móvil ----------
  const toggle = document.getElementById("menu-toggle");
  const menu = document.getElementById("mobile-menu");
  if (toggle && menu) {
    toggle.addEventListener("click", () => menu.classList.toggle("hidden"));
  }

  // ---------- Flash messages auto-hide ----------
  const flashes = document.querySelectorAll(".flash-msg");
  flashes.forEach((el) => {
    setTimeout(() => {
      el.style.transition = "opacity 0.4s, transform 0.4s";
      el.style.opacity = "0";
      el.style.transform = "translateX(20px)";
      setTimeout(() => el.remove(), 400);
    }, 4500);
  });

  // ---------- Radios de modalidad: feedback visual ----------
  const radios = document.querySelectorAll('input[name="modalidad"]');
  radios.forEach((r) => {
    r.addEventListener("change", () => {
      radios.forEach((other) => {
        const card = other.closest("label");
        if (!card) return;
        if (other.checked) {
          card.classList.add("border-andes-500", "bg-andes-50");
          card.classList.remove("border-grafito-200");
        } else {
          card.classList.remove("border-andes-500", "bg-andes-50");
          card.classList.add("border-grafito-200");
        }
      });
    });
  });

  // ---------- Contador de talleres seleccionados ----------
  const checkTalleres = document.querySelectorAll('input[name="talleres"]');
  if (checkTalleres.length) {
    const update = () => {
      const n = document.querySelectorAll('input[name="talleres"]:checked').length;
      const titulo = document.querySelector("h2.text-xl.font-display");
      // opcional: se podría mostrar un badge, lo dejamos simple
      document.querySelectorAll('input[name="talleres"]').forEach((c) => {
        const lbl = c.closest("label");
        if (!lbl) return;
        if (c.checked) {
          lbl.classList.add("border-andes-500", "bg-andes-50/60");
          lbl.classList.remove("border-grafito-200");
        } else {
          lbl.classList.remove("border-andes-500", "bg-andes-50/60");
          lbl.classList.add("border-grafito-200");
        }
      });
    };
    checkTalleres.forEach((c) => c.addEventListener("change", update));
    update();
  }

  // ---------- Scroll suave a anclas ----------
  document.querySelectorAll('a[href^="#"]').forEach((a) => {
    a.addEventListener("click", (e) => {
      const id = a.getAttribute("href");
      if (id.length > 1) {
        const target = document.querySelector(id);
        if (target) {
          e.preventDefault();
          target.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      }
    });
  });
});
