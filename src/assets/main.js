/* Lumio Builders — menu, before/after slider, estimate form, mobile action bar, analytics hooks */
(function () {
  "use strict";

  /* ---------- analytics: sends only event name, service and page path. Never name, phone or email. */
  var sent = {};
  function track(name, params, onceKey) {
    if (onceKey) { if (sent[onceKey]) return; sent[onceKey] = true; }
    var data = Object.assign({ page_path: location.pathname }, params || {});
    if (typeof window.gtag === "function") window.gtag("event", name, data);
    else if (Array.isArray(window.dataLayer)) window.dataLayer.push(Object.assign({ event: name }, data));
  }
  var lastPhone = 0;
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href^='tel:']");
    if (!a) return;
    var now = Date.now();
    if (now - lastPhone < 2000) return;          // ignore double taps
    lastPhone = now;
    var svc = document.querySelector("#f-service");
    track("phone_click", { service: svc ? svc.value : "" });
  });
  // generate_lead fires once, on the thank-you page, only after a successful submission.
  try {
    var pending = sessionStorage.getItem("lumio_lead");
    if (pending && location.pathname === "/thank-you/") {
      sessionStorage.removeItem("lumio_lead");
      var lead = JSON.parse(pending);
      track("generate_lead", { service: lead.service, landing_page: lead.page });
    }
  } catch (err) { /* storage unavailable */ }

  /* ---------- mobile menu */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  function setMenu(open, focusBack) {
    nav.setAttribute("data-open", String(open));
    toggle.setAttribute("aria-expanded", String(open));
    if (!open && focusBack) toggle.focus();
  }
  if (toggle && nav) {
    toggle.addEventListener("click", function () { setMenu(nav.getAttribute("data-open") !== "true"); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.getAttribute("data-open") === "true") setMenu(false, true);
    });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    document.addEventListener("click", function (e) {
      if (nav.getAttribute("data-open") === "true" && !nav.contains(e.target) && !toggle.contains(e.target)) setMenu(false);
    });
  }

  /* ---------- before / after slider (native range input: keyboard + touch) */
  document.querySelectorAll(".ba").forEach(function (ba) {
    var range = ba.querySelector("input[type=range]");
    function update() {
      ba.style.setProperty("--pos", range.value + "%");
      range.setAttribute("aria-valuetext", range.value + "% before");
    }
    range.addEventListener("input", update);
    // Tap or drag anywhere on the photo (touch, pen, mouse); vertical page scrolling still works (touch-action: pan-y).
    var dragging = false;
    function fromPointer(e) {
      var r = ba.getBoundingClientRect();
      range.value = String(Math.round(Math.max(0, Math.min(100, (e.clientX - r.left) / r.width * 100))));
      update();
    }
    ba.addEventListener("pointerdown", function (e) {
      dragging = true; fromPointer(e);
      try { ba.setPointerCapture(e.pointerId); } catch (err) {}
      range.focus({ preventScroll: true });
      e.preventDefault();
    });
    ba.addEventListener("pointermove", function (e) { if (dragging) fromPointer(e); });
    ["pointerup", "pointercancel"].forEach(function (t) { ba.addEventListener(t, function () { dragging = false; }); });
    update();
  });

  /* ---------- estimate links: move focus to the form section */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href='#estimate']");
    var target = document.getElementById("estimate");
    if (!a || !target) return;
    e.preventDefault();
    target.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
    history.replaceState(null, "", "#estimate");
    var first = target.querySelector("select, input:not([type=hidden]):not([tabindex='-1'])");
    setTimeout(function () { (first || target).focus({ preventScroll: true }); }, 350);
  });

  /* ---------- mobile action bar: hidden while the form is visible or any field has focus (keyboard open) */
  var bar = document.querySelector("[data-action-bar]");
  if (bar) {
    var formInView = false, fieldFocus = false;
    function sync() {
      var hide = formInView || fieldFocus;
      bar.setAttribute("data-hidden", String(hide));
      if (hide) bar.setAttribute("aria-hidden", "true"); else bar.removeAttribute("aria-hidden");
      bar.querySelectorAll("a").forEach(function (a) { if (hide) a.setAttribute("tabindex", "-1"); else a.removeAttribute("tabindex"); });
    }
    var est = document.getElementById("estimate");
    if (est && "IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) { formInView = entries[0].isIntersecting; sync(); }, { rootMargin: "0px 0px -10% 0px" }).observe(est);
    }
    document.addEventListener("focusin", function (e) { fieldFocus = !!e.target.matches("input, select, textarea"); sync(); });
    document.addEventListener("focusout", function () { setTimeout(function () {
      var a = document.activeElement; fieldFocus = !!(a && a.matches("input, select, textarea")); sync(); }, 0); });
    sync();
  }

  /* ---------- estimate form */
  function digits(s) { return (s || "").replace(/\D/g, ""); }
  function fieldError(el) {
    var v = el.value.trim();
    if (el.type === "checkbox") return el.checked ? "" : "Please confirm we may contact you about this request.";
    if (el.required && !v) {
      if (el.tagName === "SELECT") return "Choose the service you need.";
      return { name: "Enter your name.", phone: "Enter your phone number.", zip: "Enter your 5-digit ZIP code." }[el.name] || "This field is required.";
    }
    if (el.name === "name" && v.length < 2) return "Enter your name.";
    if (el.name === "phone") { var d = digits(v); if (d.length === 11 && d[0] === "1") d = d.slice(1); if (d.length !== 10) return "Enter a 10-digit phone number, like (781) 555-0123."; }
    if (el.name === "zip" && !/^\d{5}$/.test(v)) return "Enter a 5-digit ZIP code.";
    if (el.name === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) return "Enter a valid email, like name@example.com, or leave it blank.";
    return "";
  }
  function show(el) {
    var msg = fieldError(el);
    var box = document.getElementById(el.id + "-error");
    el.setAttribute("aria-invalid", msg ? "true" : "false");
    if (box) box.textContent = msg;
    return msg;
  }

  document.querySelectorAll("form[data-quote-form]").forEach(function (form) {
    var status = form.querySelector(".form-status");
    var summary = form.querySelector(".error-summary");
    var submit = form.querySelector("[type=submit]");
    var started = form.querySelector("[name=_started]");
    var sending = false;
    if (started) started.value = String(Date.now());
    var fields = Array.prototype.filter.call(form.querySelectorAll("input, select"), function (el) {
      return el.id && el.type !== "hidden" && !el.closest(".hp");
    });
    function svc() { var s = form.querySelector("[name=service]"); return s ? s.value : ""; }
    fields.forEach(function (el) {
      el.addEventListener("input", function () { track("form_start", { service: svc() }, "form_start"); if (el.getAttribute("aria-invalid") === "true") show(el); });
      el.addEventListener("change", function () { track("form_start", { service: svc() }, "form_start"); if (el.getAttribute("aria-invalid") === "true") show(el); });
      el.addEventListener("blur", function () { if (el.value && el.type !== "checkbox") show(el); });
    });
    function setStatus(state, html) { status.setAttribute("data-state", state); status.innerHTML = html; }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (sending) return;                                   // no double submissions
      var trap = form.querySelector(".hp input");
      if (trap && (trap.type === "checkbox" ? trap.checked : trap.value)) return;   // bot filled the hidden trap
      var errors = [];
      fields.forEach(function (el) { var m = show(el); if (m) errors.push([el, m]); });
      if (errors.length) {
        summary.innerHTML = "<strong>Please fix " + (errors.length === 1 ? "1 field" : errors.length + " fields") + ":</strong><ul>" +
          errors.map(function (x) { return '<li><a href="#' + x[0].id + '">' + x[1] + "</a></li>"; }).join("") + "</ul>";
        summary.hidden = false;
        summary.querySelectorAll("a").forEach(function (a) {
          a.addEventListener("click", function (ev) { ev.preventDefault(); var t = document.getElementById(a.getAttribute("href").slice(1)); if (t) t.focus(); });
        });
        setStatus("", "");
        errors[0][0].focus();
        return;
      }
      summary.hidden = true; summary.innerHTML = "";
      sending = true;
      submit.setAttribute("aria-busy", "true"); submit.disabled = true;
      var label = submit.textContent; submit.textContent = "Sending…";
      setStatus("", "Sending your request…");
      var endpoint = form.getAttribute("data-endpoint");
      var req = endpoint
        // Web3Forms (GitHub Pages hosting): JSON in, JSON out, {success: true} when delivered
        ? fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" },
                            body: JSON.stringify(Object.fromEntries(new FormData(form))) })
            .then(function (res) { return res.json().catch(function () { return {}; }).then(function (j) {
              if (!res.ok || !j.success) throw new Error("HTTP " + res.status); return res; }); })
        // Netlify Forms
        : fetch("/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
                       body: new URLSearchParams(new FormData(form)).toString() });
      req
        .then(function (res) {
          if (!res.ok) throw new Error("HTTP " + res.status);
          try { sessionStorage.setItem("lumio_lead", JSON.stringify({ service: svc(), page: location.pathname })); } catch (err) {}
          window.location.assign(form.getAttribute("data-success") || "/thank-you/");
        })
        .catch(function () {
          // Keep everything the visitor typed. Explain and offer the phone.
          sending = false;
          submit.removeAttribute("aria-busy"); submit.disabled = false; submit.textContent = label;
          setStatus("error", "Sorry, your request was not sent. Your details are still in the form, so please try again, or call us at " +
            '<a href="tel:' + form.getAttribute("data-tel") + '">' + form.getAttribute("data-phone") + "</a>.");
        });
    });
  });
})();
