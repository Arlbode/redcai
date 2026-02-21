/** redcai_website/static/src/js/snippets.js **/
(function () {
  "use strict";

  // En Sprint 1 lo mantenemos simple:
  // - añade una clase al body si detecta bloques RED CAI
  // - permite mejoras progresivas sin dependencias

  function hasRedcaiBlocks() {
    return !!document.querySelector(".redcai-hero, .redcai-authority, .service-card, .redcai-cta");
  }

  function init() {
    if (!hasRedcaiBlocks()) return;

    document.documentElement.classList.add("has-redcai");

    // Micro-mejora UX: scroll suave para anchors internos (si existen)
    document.addEventListener("click", function (e) {
      const a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null;
      if (!a) return;
      const href = a.getAttribute("href");
      if (!href || href.length < 2) return;

      const target = document.getElementById(href.slice(1));
      if (!target) return;

      e.preventDefault();
      target.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
/** Scroll reveal for RED CAI (no deps) */
(function () {
  function initScrollReveal() {
    const nodes = document.querySelectorAll("[data-anim]");
    if (!nodes.length) return;

    const reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduceMotion) {
      nodes.forEach((el) => el.classList.add("is-visible"));
      return;
    }

    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        const delay = el.getAttribute("data-anim-delay");
        if (delay) el.style.transitionDelay = `${parseInt(delay, 10)}ms`;
        el.classList.add("is-visible");
        io.unobserve(el);
      });
    }, { threshold: 0.12 });

    nodes.forEach((el) => io.observe(el));
  }

  // Odoo website: DOM ready
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initScrollReveal);
  } else {
    initScrollReveal();
  }
})();