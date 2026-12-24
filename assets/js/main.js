// OllyTech Hub — shared site behavior. No framework, no build step.
(function () {
  "use strict";

  // Mobile nav toggle
  var toggle = document.querySelector(".nav-toggle");
  var mobileNav = document.querySelector(".nav-mobile");
  if (toggle && mobileNav) {
    var closeMenu = function (returnFocus) {
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-label", "Open menu");
      mobileNav.classList.remove("is-open");
      if (returnFocus) toggle.focus();
    };
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      if (open) {
        closeMenu(false);
      } else {
        toggle.setAttribute("aria-expanded", "true");
        toggle.setAttribute("aria-label", "Close menu");
        mobileNav.classList.add("is-open");
      }
    });
    mobileNav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") closeMenu(false);
    });
    document.addEventListener("click", function (e) {
      var isOpen = mobileNav.classList.contains("is-open");
      if (isOpen && !mobileNav.contains(e.target) && !toggle.contains(e.target)) {
        closeMenu(false);
      }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && mobileNav.classList.contains("is-open")) {
        closeMenu(true);
      }
    });
  }

  // Contact form -> opens the visitor's email app via mailto (no third-party backend)
  var form = document.querySelector("[data-contact-form]");
  if (form) {
    var status = form.querySelector(".form-status");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var to = form.getAttribute("data-mailto");
      var data = new FormData(form);
      var name = (data.get("name") || "").trim();
      var email = (data.get("email") || "").trim();
      var whatsapp = (data.get("whatsapp") || "").trim();
      var business = (data.get("business") || "").trim();
      var message = (data.get("message") || "").trim();

      var subject = "New project enquiry — OllyTech Hub website";
      var bodyLines = [
        "Name: " + name,
        "Email: " + email,
      ];
      if (whatsapp) bodyLines.push("WhatsApp: " + whatsapp);
      if (business) bodyLines.push("Business: " + business);
      bodyLines.push("", message);
      var body = bodyLines.join("\n");

      var mailto =
        "mailto:" + encodeURIComponent(to) +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);

      window.location.href = mailto;
      status.dataset.state = "ok";
      status.textContent = "Opening your email app — just hit send there.";
    });
  }
})();
