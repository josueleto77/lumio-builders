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
    var svc = document.querySelector("input[name=service]:checked");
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
    solid();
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

  /* ---------- header: transparent over the home photo, solid once the page scrolls (or the menu is open) */
  var head = document.querySelector("[data-header]");
  function solid() {
    if (!head) return;
    var on = window.scrollY > 24 || (nav && nav.getAttribute("data-open") === "true");
    if (on) head.setAttribute("data-solid", ""); else head.removeAttribute("data-solid");
  }
  window.addEventListener("scroll", solid, { passive: true });
  solid();

  /* ---------- Services dropdown (desktop) */
  var subBtn = document.querySelector(".sub-toggle");
  if (subBtn) {
    var subWrap = subBtn.closest(".has-sub");
    function setSub(open, focusBack) {
      subBtn.setAttribute("aria-expanded", String(open));
      if (!open && focusBack) subBtn.focus();
    }
    subBtn.addEventListener("click", function () { setSub(subBtn.getAttribute("aria-expanded") !== "true"); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && subBtn.getAttribute("aria-expanded") === "true") setSub(false, true); });
    document.addEventListener("click", function (e) { if (!subWrap.contains(e.target)) setSub(false); });
    subWrap.addEventListener("focusout", function () { setTimeout(function () { if (!subWrap.contains(document.activeElement)) setSub(false); }, 0); });
  }

  /* ---------- before / after slider (native range input: keyboard + touch) */
  document.querySelectorAll(".ba").forEach(function (ba) {
    var range = ba.querySelector("input[type=range]");
    function update() {
      ba.style.setProperty("--pos", range.value + "%");
      range.setAttribute("aria-valuetext", range.value + "% before");
    }
    range.addEventListener("input", function () { update(); syncButtons(); });
    var fig = ba.closest(".showcase-media");
    var btns = fig ? fig.querySelectorAll("[data-ba]") : [];
    function syncButtons() {
      Array.prototype.forEach.call(btns, function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-ba") === range.value)); });
    }
    Array.prototype.forEach.call(btns, function (b) {
      b.addEventListener("click", function () { range.value = b.getAttribute("data-ba"); update(); syncButtons(); });
    });
    // Tap or drag anywhere on the photo (touch, pen, mouse); vertical page scrolling still works (touch-action: pan-y).
    var dragging = false;
    function fromPointer(e) {
      var r = ba.getBoundingClientRect();
      range.value = String(Math.round(Math.max(0, Math.min(100, (e.clientX - r.left) / r.width * 100))));
      update(); syncButtons();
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

  /* ---------- before & after tabs (one project at a time; all panels show without JavaScript) */
  document.querySelectorAll("[data-tabs]").forEach(function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll("[role=tab]"));
    function select(t, focus) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute("aria-selected", String(on));
        x.tabIndex = on ? 0 : -1;
        document.getElementById(x.getAttribute("aria-controls")).hidden = !on;
      });
      if (focus) t.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t); });
      t.addEventListener("keydown", function (e) {
        var j = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
        if (j === undefined) return;
        e.preventDefault();
        select(tabs[(j + tabs.length) % tabs.length], true);
      });
    });
    select(tabs[0]);
  });

  /* ---------- interactive house: numbered points highlight the matching item in the list */
  var spots = document.querySelectorAll("[data-hotspot]");
  Array.prototype.forEach.call(spots, function (b) {
    b.hidden = false;
    b.addEventListener("click", function () {
      var item = document.getElementById(b.getAttribute("aria-controls"));
      Array.prototype.forEach.call(spots, function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      document.querySelectorAll(".house-item").forEach(function (li) { li.classList.toggle("is-active", li === item); });
      if (matchMedia("(max-width: 1023px)").matches) item.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "center" });
      item.focus({ preventScroll: true });
    });
  });

  /* ---------- "Get a similar estimate" links preselect the service */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-service]");
    if (!a) return;
    var r = document.querySelector('input[name=service][value="' + a.getAttribute("data-service") + '"]');
    if (r) { r.checked = true; r.form.dispatchEvent(new Event("lumio:service")); }
  });

  /* ---------- estimate links: move focus to the form section */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href='#estimate']");
    var target = document.getElementById("estimate");
    if (!a || !target) return;
    e.preventDefault();
    target.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
    history.replaceState(null, "", "#estimate");
    var first = target.querySelector(".step[data-active] input:checked, .step[data-active] input:not([type=hidden]):not([tabindex='-1'])") ||
                target.querySelector("input:not([type=hidden]):not([tabindex='-1'])");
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
    if (el.type === "radio") return el.form.querySelector("input[name=" + el.name + "]:checked") ? "" : "Choose the service you need.";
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
    var key = el.type === "radio" ? "f-" + el.name : el.id;
    var box = document.getElementById(key + "-error");
    (el.type === "radio" ? document.getElementById(key) : el).setAttribute("aria-invalid", msg ? "true" : "false");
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
    var all = Array.prototype.filter.call(form.querySelectorAll("input, select"), function (el) {
      return el.id && el.type !== "hidden" && !el.closest(".hp");
    });
    var fields = all.filter(function (el) { return el.type !== "radio" || el === form.querySelector("input[name=" + el.name + "]"); });
    function svc() { var s = form.querySelector("[name=service]:checked"); return s ? s.value : ""; }

    /* steps: one at a time with JavaScript; Next checks the current step, Back keeps what was typed */
    var steps = Array.prototype.slice.call(form.querySelectorAll(".step"));
    var next = form.querySelector("[data-next]"), back = form.querySelector("[data-back]");
    var progress = form.querySelector("[data-progress]");
    var cur = 0;
    function stepOf(el) { return steps.indexOf(el.closest(".step")); }
    function go(i, focus) {
      cur = i;
      steps.forEach(function (st, k) { if (k === i) st.setAttribute("data-active", ""); else st.removeAttribute("data-active"); });
      next.hidden = i === steps.length - 1;
      submit.hidden = i !== steps.length - 1;
      back.hidden = i === 0;
      progress.textContent = "Step " + (i + 1) + " of " + steps.length;
      if (focus) {
        var t = steps[i].querySelector("input:checked") || steps[i].querySelector("input:not([type=hidden])");
        if (t) t.focus();
      }
    }
    function showErrors(errors) {
      summary.innerHTML = "<strong>Please fix " + (errors.length === 1 ? "1 field" : errors.length + " fields") + ":</strong><ul>" +
        errors.map(function (x) { return '<li><a href="#' + x[0].id + '">' + x[1] + "</a></li>"; }).join("") + "</ul>";
      summary.hidden = false;
      summary.querySelectorAll("a").forEach(function (a) {
        a.addEventListener("click", function (ev) { ev.preventDefault(); var t = document.getElementById(a.getAttribute("href").slice(1)); if (t) t.focus(); });
      });
      errors[0][0].focus();
    }
    function check(list) {
      var errors = [];
      list.forEach(function (el) { var m = show(el); if (m) errors.push([el, m]); });
      return errors;
    }
    if (steps.length && next) {
      form.setAttribute("data-js", "");
      next.addEventListener("click", function () {
        var errors = check(fields.filter(function (el) { return stepOf(el) === cur; }));
        if (errors.length) { showErrors(errors); return; }
        summary.hidden = true; summary.innerHTML = "";
        go(cur + 1, true);
      });
      back.addEventListener("click", function () { summary.hidden = true; summary.innerHTML = ""; go(cur - 1, true); });
      go(0, false);
    }
    // a service chosen elsewhere on the page (e.g. "Get a similar estimate") shows step 1 again
    form.addEventListener("lumio:service", function () {
      var g = document.getElementById("f-service");
      if (g && g.getAttribute("aria-invalid") === "true") show(form.querySelector("input[name=service]"));
      if (steps.length && next && cur !== 0) go(0, false);
    });

    function invalid(el) { return (el.type === "radio" ? document.getElementById("f-" + el.name) : el).getAttribute("aria-invalid") === "true"; }
    all.forEach(function (el) {
      el.addEventListener("input", function () { track("form_start", { service: svc() }, "form_start"); if (invalid(el)) show(el); });
      el.addEventListener("change", function () { track("form_start", { service: svc() }, "form_start"); if (invalid(el)) show(el); });
      el.addEventListener("blur", function () { if (el.value && el.type !== "checkbox" && el.type !== "radio") show(el); });
    });
    function setStatus(state, html) { status.setAttribute("data-state", state); status.innerHTML = html; }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (sending) return;                                   // no double submissions
      var trap = form.querySelector(".hp input");
      if (trap && (trap.type === "checkbox" ? trap.checked : trap.value)) return;   // bot filled the hidden trap
      if (steps.length && next && cur < steps.length - 1) { next.click(); return; }   // Enter on an early step = Next
      var errors = check(fields);
      if (errors.length) {
        if (steps.length && next) go(stepOf(errors[0][0]), false);
        setStatus("", "");
        showErrors(errors);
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
