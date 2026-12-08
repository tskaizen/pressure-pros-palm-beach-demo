/* ===== Site config (edit here, nothing buried in markup logic) ===== */
const CONFIG = {
  BUSINESS: "Pressure Wash of Palm Beach",
  PHONE: "(561) 603-3499",
  PHONE_TEL: "+15616033499",
  // Form endpoint for the demo. Swap for the owner's own endpoint before launch.
  FORM_ENDPOINT: "",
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
      t.innerHTML = "Pressure Wash<small>of Palm Beach</small>"; img.replaceWith(t);
    } else { img.style.visibility = "hidden"; }
  };
  $$("img").forEach((img) => {
    if (img.closest(".lightbox")) return; // the photo viewer handles its own loading and errors
    if (img.complete && img.naturalWidth === 0 && img.getAttribute("src")) onFail(img); // failed before this script ran
    else img.addEventListener("error", () => onFail(img));
    img.addEventListener("load", () => { img.style.visibility = ""; }); // a later successful load shows it again
  });

  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Free consultation questionnaire (home hero)
  const cf = $("#consult-form");
  if (cf) {
    const steps = $$(".q-step", cf);
    const bar = $(".consult-bar");
    const num = $("[data-step-num]");
    const label = $(".consult-step-label");
    const back = $(".q-back", cf), next = $(".q-next", cf), submit = $(".q-submit", cf);
    const done = $(".q-done", cf);
    let cur = 0;
    const go = (i, dir) => {
      steps[cur].hidden = true; steps[cur].classList.remove("is-active", "anim", "back");
      cur = i;
      const st = steps[cur];
      st.hidden = false; st.classList.add("is-active", "anim"); st.classList.toggle("back", dir < 0);
      bar.style.width = ((cur + 1) / steps.length) * 100 + "%";
      num.textContent = cur + 1;
      back.hidden = cur === 0;
      next.hidden = cur === steps.length - 1;
      submit.hidden = cur !== steps.length - 1;
      const first = $("input, select", st); if (first && dir) first.focus({ preventScroll: true });
    };
    const err = (st, m) => { $(".q-error", st).textContent = m; return !m; };
    const valid = (st) => {
      const n = +st.dataset.step;
      if (n === 1) return err(st, $$("input:checked", st).length ? "" : "Pick at least one service.");
      if (n === 2) {
        const p = $("input[name=property]:checked", st), t = $("input[name=timing]:checked", st);
        return err(st, p && t ? "" : !p ? "Choose a property type." : "Choose when you need it.");
      }
      const name = $("[name=name]", st), phone = $("[name=phone]", st), town = $("[name=town]", st);
      const digits = phone.value.replace(/\D/g, "");
      const okName = name.value.trim().length > 1, okPhone = digits.length >= 10, okTown = !!town.value;
      name.setAttribute("aria-invalid", String(!okName)); phone.setAttribute("aria-invalid", String(!okPhone)); town.setAttribute("aria-invalid", String(!okTown));
      return err(st, !okName ? "Enter your name." : !okPhone ? "Enter a 10 digit phone number." : !okTown ? "Choose your town." : "");
    };
    next.addEventListener("click", () => { if (valid(steps[cur])) go(cur + 1, 1); });
    back.addEventListener("click", () => go(cur - 1, -1));
    $$("input", steps[1]).forEach((r) => r.addEventListener("change", () => {
      if ($("input[name=property]:checked", steps[1]) && $("input[name=timing]:checked", steps[1])) { err(steps[1], ""); }
    }));
    $$("input", steps[0]).forEach((c) => c.addEventListener("change", () => err(steps[0], "")));
    cf.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && e.target.tagName === "INPUT" && cur < steps.length - 1) { e.preventDefault(); next.click(); }
    });
    cf.addEventListener("submit", (e) => {
      e.preventDefault();
      if (!valid(steps[cur])) return;
      const fd = new FormData(cf);
      const svcs = fd.getAll("services").join(", ").toLowerCase();
      const first = String(fd.get("name")).trim().split(" ")[0];
      $(".q-summary", done).textContent = `Thanks ${first}. ${svcs.charAt(0).toUpperCase() + svcs.slice(1)} for a ${String(fd.get("property")).toLowerCase()} in ${fd.get("town")}, timing: ${String(fd.get("timing")).toLowerCase()}.`;
      steps.forEach((st) => (st.hidden = true));
      $(".q-nav", cf).hidden = true;
      bar.style.width = "100%"; label.textContent = "All set";
      done.hidden = false; done.focus();
    });
  }

  // Review decks: click, swipe, arrows (one per page section)
  $$(".rv").forEach((rv) => {
    const deck = $(".rv-deck", rv);
    const cards = $$(".rv-card", deck);
    const n = cards.length;
    const count = $("[data-rv-num]", rv);
    let top = 0, busy = false;
    const place = (c, i) => { const p = (i - top + n) % n; c.dataset.pos = p < 3 ? String(p) : "hidden"; c.setAttribute("aria-hidden", String(p !== 0)); };
    const layout = () => { cards.forEach(place); count.textContent = top + 1; };
    const step = (dir) => {
      if (busy) return; busy = true;
      if (dir > 0) {
        const c = cards[top];
        c.classList.add("fly-out");
        top = (top + 1) % n;
        cards.forEach((x, i) => { if (x !== c) place(x, i); });
        count.textContent = top + 1;
        setTimeout(() => { c.classList.remove("fly-out"); layout(); busy = false; }, calm ? 0 : 450);
      } else {
        top = (top - 1 + n) % n;
        const c = cards[top];
        c.classList.add("fly-back");
        layout();
        void c.offsetWidth; // commit the off-screen start position before animating in
        c.classList.remove("fly-back");
        setTimeout(() => { busy = false; }, calm ? 0 : 450);
      }
    };
    layout();
    deck.addEventListener("click", () => step(1));
    deck.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight" || e.key === "Enter" || e.key === " ") { e.preventDefault(); step(1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); step(-1); }
    });
    $(".rv-next", rv).addEventListener("click", () => step(1));
    $(".rv-prev", rv).addEventListener("click", () => step(-1));
    let sx = null;
    deck.addEventListener("touchstart", (e) => { sx = e.touches[0].clientX; }, { passive: true });
    deck.addEventListener("touchend", (e) => {
      if (sx === null) return; const dx = e.changedTouches[0].clientX - sx; sx = null;
      if (Math.abs(dx) > 40) { e.preventDefault(); step(dx < 0 ? 1 : -1); }
    });
  });

  // Work tiles: rotate photos per service, update the town label, sheen sweep
  const tiles = $$(".work-tile");
  if (tiles.length && !calm) {
    tiles.forEach((t, k) => {
      const imgs = $$(".wt-media img", t);
      const town = $("[data-wt-town]", t);
      if (imgs.length < 2) return;
      let i = 0, paused = false;
      t.addEventListener("mouseenter", () => (paused = true));
      t.addEventListener("mouseleave", () => (paused = false));
      setTimeout(() => setInterval(() => {
        if (paused || document.hidden) return;
        imgs[i].classList.remove("is-on");
        i = (i + 1) % imgs.length;
        imgs[i].classList.add("is-on");
        town.classList.add("swap");
        setTimeout(() => { town.textContent = imgs[i].dataset.town; town.classList.remove("swap"); }, 300);
        t.classList.remove("sweep"); void t.offsetWidth; t.classList.add("sweep");
      }, 4200), k * 650);
    });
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
    const frame = $(".lb-frame", lb);
    const lbErr = $(".lb-error", lb);
    const preload = (b) => { if (b) { const im = new Image(); im.src = b.dataset.full; } };
    let want = "";
    const ready = () => { frame.classList.toggle("loading", false); lbImg.style.visibility = "visible"; };
    lbImg.addEventListener("load", () => { if (lbImg.src === want) ready(); });
    lbImg.addEventListener("error", () => {
      if (lbImg.src !== want) return;
      frame.classList.toggle("loading", false); lbImg.style.visibility = "hidden"; lbErr.hidden = false;
    });
    const show = (i) => {
      const list = visible(); idx = (i + list.length) % list.length;
      const b = list[idx]; const alt = b.querySelector("img").alt;
      lbErr.hidden = true; frame.classList.toggle("loading", true); lbImg.style.visibility = "hidden";
      want = new URL(b.dataset.full, location.href).href;
      lbImg.alt = alt; lbCap.textContent = alt; lbImg.src = want;
      if (lbImg.complete && lbImg.naturalWidth) ready(); // already cached
      preload(list[(idx + 1) % list.length]); preload(list[(idx - 1 + list.length) % list.length]);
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
      if (CONFIG.DEMO_MODE) { status.className = "form-status err"; status.textContent = "This is a demo site, so this form does not send. Please call Pressure Wash of Palm Beach at " + CONFIG.PHONE + "."; status.hidden = false; status.focus(); return; }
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

  // Before and after sliders: drag or arrow keys to compare, one gentle demo sweep when scrolled into view
  const sliders = $$("[data-ba]");
  if (sliders.length) {
    const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    sliders.forEach((box) => {
      const range = $(".ba-range", box);
      let raf = 0, used = false;
      const set = (v) => { box.style.setProperty("--p", v + "%"); range.value = v; range.setAttribute("aria-valuetext", Math.round(v) + "% before"); };
      const stop = () => { cancelAnimationFrame(raf); if (!used) { used = true; box.classList.add("is-used"); } };
      range.addEventListener("input", () => { stop(); set(+range.value); });
      range.addEventListener("pointerdown", () => { stop(); box.classList.add("is-drag"); });
      ["pointerup", "pointercancel", "blur"].forEach((ev) => range.addEventListener(ev, () => box.classList.remove("is-drag")));
      set(50);
      if (calm || !("IntersectionObserver" in window)) return;
      const io = new IntersectionObserver((es) => {
        if (!es[0].isIntersecting) return;
        io.disconnect();
        const keys = [50, 12, 88, 50], seg = 900, t0 = performance.now();
        const ease = (x) => 0.5 - Math.cos(Math.PI * x) / 2;
        const tick = (now) => {
          const t = (now - t0) / seg, k = Math.floor(t);
          if (k >= keys.length - 1) { set(keys[keys.length - 1]); return; }
          const f = ease(t - k);
          set(keys[k] + (keys[k + 1] - keys[k]) * f);
          raf = requestAnimationFrame(tick);
        };
        setTimeout(() => { if (!used) raf = requestAnimationFrame(tick); }, 400);
      }, { threshold: 0.6 });
      io.observe(box);
    });
  }
})();
