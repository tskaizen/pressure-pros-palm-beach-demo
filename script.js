/* ===== Site config (edit here, nothing buried in markup logic) ===== */
const CONFIG = {
  BUSINESS: "Pressure Pros of Palm Beach, Inc.",
  PHONE: "561-718-9851",
  PHONE_TEL: "+15617189851",
  // Form endpoint for the demo. Swap for the owner's own endpoint before launch.
  FORM_ENDPOINT: "https://formspree.io/f/xkolwdag",
  // Public demo copy: show a call prompt instead of sending real customer requests.
  DEMO_MODE: true,
};

(function () {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

  // Year
  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  // Mobile menu
  const toggle = $(".nav-toggle");
  const nav = $("#primary-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("open", !open);
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });
  }

  // Services dropdown
  $$(".dd-btn").forEach((btn) => {
    const menu = document.getElementById(btn.getAttribute("aria-controls"));
    const set = (v) => { btn.setAttribute("aria-expanded", String(v)); menu.classList.toggle("open", v); };
    btn.addEventListener("click", () => set(btn.getAttribute("aria-expanded") !== "true"));
    const li = btn.closest("li");
    li.addEventListener("focusout", (e) => { if (!li.contains(e.relatedTarget) && window.innerWidth >= 1080) set(false); });
    document.addEventListener("click", (e) => { if (!li.contains(e.target) && window.innerWidth >= 1080) set(false); });
    li.addEventListener("keydown", (e) => { if (e.key === "Escape") { set(false); btn.focus(); } });
  });

  // Reveal on scroll
  const reveals = $$(".reveal");
  if ("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("in"));
  }

  // Hide images that fail to load (keeps the tinted placeholder instead of a broken icon)
  const onFail = (img) => {
    if (img.closest(".brand, .footer-logo")) { // fall back to a text wordmark if the logo can't load
      const t = document.createElement("span"); t.className = "brand-text";
      t.innerHTML = "Pressure Pros<small>of Palm Beach</small>"; img.replaceWith(t);
    } else { img.style.visibility = "hidden"; }
  };
  $$("img").forEach((img) => {
    if (img.complete && img.naturalWidth === 0 && img.getAttribute("src")) onFail(img); // failed before this script ran
    else img.addEventListener("error", () => onFail(img));
  });

  // Before / after slider
  const ba = document.querySelector(".ba");
  if (ba) {
    const r = ba.querySelector(".ba-range");
    const set = () => ba.style.setProperty("--pos", r.value + "%");
    r.addEventListener("input", set); set();
  }

  // Gallery filters + lightbox
  const gallery = $(".gallery");
  if (gallery) {
    const items = $$("button[data-cat]", gallery);
    $$(".filter").forEach((f) => f.addEventListener("click", () => {
      $$(".filter").forEach((x) => x.setAttribute("aria-pressed", String(x === f)));
      const cat = f.dataset.filter;
      items.forEach((it) => (it.hidden = !(cat === "all" || it.dataset.cat === cat)));
    }));
    const lb = $(".lightbox");
    const lbImg = $("img", lb);
    const lbCap = $("figcaption", lb);
    let idx = 0, lastFocus = null;
    const visible = () => items.filter((i) => !i.hidden);
    const show = (i) => {
      const list = visible(); idx = (i + list.length) % list.length;
      const b = list[idx]; lbImg.src = b.dataset.full; lbImg.alt = b.querySelector("img").alt; lbCap.textContent = b.querySelector("img").alt;
    };
    items.forEach((b) => b.addEventListener("click", () => {
      lastFocus = b; show(visible().indexOf(b)); lb.classList.add("open"); lb.setAttribute("aria-hidden", "false"); $(".lb-close", lb).focus();
    }));
    const close = () => { lb.classList.remove("open"); lb.setAttribute("aria-hidden", "true"); if (lastFocus) lastFocus.focus(); };
    $(".lb-close", lb).addEventListener("click", close);
    $(".lb-prev", lb).addEventListener("click", () => show(idx - 1));
    $(".lb-next", lb).addEventListener("click", () => show(idx + 1));
    lb.addEventListener("click", (e) => { if (e.target === lb) close(); });
    document.addEventListener("keydown", (e) => {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") show(idx - 1);
      if (e.key === "ArrowRight") show(idx + 1);
      if (e.key === "Tab") { // keep focus inside the lightbox
        const f = $$("button", lb); const first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  // Estimate form: ?service= prefill, inline validation, async submit
  const form = $("#estimate-form");
  if (form) {
    const svc = new URLSearchParams(location.search).get("service");
    const sel = $("#service", form);
    if (svc && sel && $$("option", sel).some((o) => o.value === svc)) sel.value = svc;
    form.action = CONFIG.FORM_ENDPOINT;
    const status = $("#form-status");
    const req = $$("[required]", form);
    const msg = (el) => {
      if (el.validity.valueMissing) return "Please fill this in.";
      if (el.validity.typeMismatch) return el.type === "email" ? "Enter an email like name@example.com." : "Check this entry.";
      if (el.validity.patternMismatch) return "Enter a 10 digit phone number.";
      return "";
    };
    const check = (el) => {
      const err = document.getElementById(el.id + "-error");
      const m = el.checkValidity() ? "" : msg(el);
      el.setAttribute("aria-invalid", m ? "true" : "false");
      if (err) err.textContent = m;
      return !m;
    };
    req.forEach((el) => el.addEventListener("blur", () => check(el)));
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const bad = req.filter((el) => !check(el));
      if (bad.length) { bad[0].focus(); return; }
      const btn = $("button[type=submit]", form);
      if (CONFIG.DEMO_MODE) { status.className = "form-status err"; status.textContent = "This is a demo site, so this form does not send. Please call Pressure Pros at " + CONFIG.PHONE + "."; status.hidden = false; status.focus(); return; }
      btn.disabled = true; btn.textContent = "Sending...";
      status.hidden = true;
      try {
        const res = await fetch(CONFIG.FORM_ENDPOINT, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
        if (!res.ok) throw new Error();
        form.reset();
        status.className = "form-status ok";
        status.textContent = "Thanks. We got your request and will call you back with your estimate.";
      } catch (_) {
        status.className = "form-status err";
        status.textContent = "That didn't go through. Please call us at " + CONFIG.PHONE + ".";
      }
      status.hidden = false; status.focus();
      btn.disabled = false; btn.textContent = "Send my estimate request";
    });
  }
})();
