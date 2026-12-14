/* ==========================================================================
   Transport Truck and Trailer Services — Navigation & Working Fleet Form
   ========================================================================== */
(function () {
  "use strict";

  // 1. Mobile navigation drawer
  var menuBtn = document.querySelector("[data-menu-toggle]");
  var drawer = document.querySelector("[data-mobile-drawer]");
  if (menuBtn && drawer) {
    menuBtn.addEventListener("click", function () {
      var expanded = menuBtn.getAttribute("aria-expanded") === "true";
      menuBtn.setAttribute("aria-expanded", String(!expanded));
      drawer.classList.toggle("is-open", !expanded);
    });
  }

  // 2. Working Fleet Inquiry Form (with honeypot + timing spam protection)
  var form = document.querySelector("[data-fleet-form]");
  if (!form) return;

  var loadedAt = Date.now();
  var statusBox = document.querySelector("[data-form-status]");
  var submitBtn = form.querySelector('button[type="submit"]');
  var cfg = window.TTTS_CONFIG || {};
  var confirmCopy =
    cfg.confirmationMessage ||
    "Got it. We will get back to you during shop hours, Monday to Friday 8am to 5pm. Need us sooner? Call 417-991-6323.";

  function showStatus(kind, html) {
    if (!statusBox) return;
    statusBox.className = "form-status is-visible form-status--" + kind;
    statusBox.innerHTML = html;
    statusBox.focus();
  }

  function resolveEndpoint() {
    if (cfg.endpoint && cfg.endpoint.trim()) {
      return { url: cfg.endpoint.trim(), mode: cfg.provider || "endpoint" };
    }
    if (cfg.provider === "formsubmit" && cfg.recipientEmail && cfg.recipientEmail.trim()) {
      return {
        url: "https://formsubmit.co/ajax/" + encodeURIComponent(cfg.recipientEmail.trim()),
        mode: "formsubmit"
      };
    }
    var attrAction = form.getAttribute("data-endpoint");
    if (attrAction && attrAction.trim()) {
      return { url: attrAction.trim(), mode: "endpoint" };
    }
    return null;
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();

    // Basic HTML5 validity check
    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }

    // Spam check 1: honeypot field must stay empty
    var honey = form.querySelector('input[name="_honey"]');
    if (honey && honey.value.trim() !== "") {
      showStatus("ok", confirmCopy);
      form.reset();
      return;
    }

    // Spam check 2: reject instant bot submission (< 1.2s)
    if (Date.now() - loadedAt < 1200) {
      showStatus(
        "err",
        "Please take a second to review your details and submit again, or call <a href=\"tel:+14179916323\">417-991-6323</a>."
      );
      return;
    }

    var formData = new FormData(form);
    var payload = {
      name: (formData.get("name") || "").toString().trim(),
      company: (formData.get("company") || "").toString().trim(),
      phone: (formData.get("phone") || "").toString().trim(),
      email: (formData.get("email") || "").toString().trim(),
      fleet_size: (formData.get("fleet_size") || "").toString().trim(),
      town: (formData.get("town") || "").toString().trim(),
      message: (formData.get("message") || "").toString().trim(),
      preferred_contact: (formData.get("preferred_contact") || "Phone").toString().trim(),
      source_page: window.location.href,
      submitted_at: new Date().toISOString(),
      _subject: "Fleet Inquiry — " + (formData.get("company") || "Transport Truck Website"),
      _template: "table",
      _autoresponse: confirmCopy
    };

    if (payload.email) {
      payload._replyto = payload.email;
    }

    var target = resolveEndpoint();
    if (!target) {
      showStatus(
        "err",
        "Form destination inbox is awaiting owner confirmation in <code>assets/js/site-config.js</code>. Please call the shop directly at <a href=\"tel:+14179916323\">417-991-6323</a> (Mon to Fri, 8am to 5pm)."
      );
      return;
    }

    var originalLabel = submitBtn ? submitBtn.textContent : "Send fleet inquiry";
    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.textContent = "Sending...";
    }

    fetch(target.url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json"
      },
      body: JSON.stringify(payload)
    })
      .then(function (res) {
        if (!res.ok) {
          throw new Error("HTTP " + res.status);
        }
        return res.json().catch(function () {
          return { ok: true };
        });
      })
      .then(function () {
        showStatus("ok", confirmCopy);
        form.reset();
      })
      .catch(function () {
        showStatus(
          "err",
          "We could not deliver your inquiry right now. Please call the shop at <a href=\"tel:+14179916323\">417-991-6323</a> during shop hours (Monday to Friday, 8am to 5pm)."
        );
      })
      .finally(function () {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = originalLabel;
        }
      });
  });
})();
