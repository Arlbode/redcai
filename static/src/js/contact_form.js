/** redcai_website/static/src/js/contact_form.js **/
(function () {
  "use strict";

  function qs(sel, root) {
    return (root || document).querySelector(sel);
  }

  function qsa(sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  }

  function setBtnLoading(btn, isLoading) {
    if (!btn) return;
    btn.disabled = isLoading;

    // Guardar texto original
    if (!btn.dataset.originalText) {
      btn.dataset.originalText = btn.textContent.trim();
    }
    btn.textContent = isLoading ? "Enviando..." : btn.dataset.originalText;
  }

  function showInlineError(container, msg) {
    if (!container) return;
    let box = qs(".redcai-form__error", container);
    if (!box) {
      box = document.createElement("div");
      box.className = "alert alert-danger redcai-form__error mt-3";
      container.prepend(box);
    }
    box.textContent = msg;
    box.style.display = "";
  }

  function clearInlineError(container) {
    const box = container ? qs(".redcai-form__error", container) : null;
    if (box) box.style.display = "none";
  }

  function requiredFilled(input) {
    if (!input) return true;
    return String(input.value || "").trim().length > 0;
  }

  function validateForm(form) {
    // Campos esperados por nuestro template
    const name = qs('input[name="name"]', form);
    const email = qs('input[name="email"]', form);
    const service = qs('select[name="service_interest"]', form);

    if (!requiredFilled(name)) return "Por favor indique su nombre.";
    if (!requiredFilled(email)) return "Por favor indique su email.";
    // Validación mínima de email
    const emailVal = String(email.value || "").trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailVal)) {
      return "Por favor indique un email válido.";
    }
    if (!requiredFilled(service)) return "Por favor seleccione el servicio de interés.";

    return null;
  }

  function enhanceContactForm() {
    // Si luego cambias el selector en el template, actualiza aquí
    const form = qs("form.redcai-form");
    if (!form) return;

    // Evitar doble binding
    if (form.dataset.enhanced === "1") return;
    form.dataset.enhanced = "1";

    const submitBtn = qs('button[type="submit"]', form);

    // Limpia error al escribir/cambiar
    qsa("input, select, textarea", form).forEach((el) => {
      el.addEventListener("input", () => clearInlineError(form));
      el.addEventListener("change", () => clearInlineError(form));
    });

    form.addEventListener("submit", function (ev) {
      clearInlineError(form);

      const msg = validateForm(form);
      if (msg) {
        ev.preventDefault();
        showInlineError(form, msg);
        return;
      }

      // UX: bloquear botón para evitar duplicados
      setBtnLoading(submitBtn, true);

      // Si el POST falla por alguna razón, re-habilitar
      // (timeout defensivo)
      window.setTimeout(() => setBtnLoading(submitBtn, false), 10000);
    });
  }

  // DOM Ready
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", enhanceContactForm);
  } else {
    enhanceContactForm();
  }
})();
