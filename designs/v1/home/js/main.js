/* Adtrix Technology: home page interactions (vanilla JS, no libraries) */
(function () {
  "use strict";
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var mobileNav = window.matchMedia("(max-width: 1180px)");

  /* ---------- Sticky header shadow + back-to-top ---------- */
  var header = $("#header");
  var toTop = $("#toTop");
  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle("is-scrolled", y > 20);
    if (toTop) toTop.classList.toggle("is-visible", y > 600);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (toTop) toTop.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });

  /* ---------- Mobile menu ---------- */
  var burger = $("#burger");
  var nav = $("#nav");
  function setNav(open) {
    if (!nav || !burger) return;
    nav.classList.toggle("is-open", open);
    document.body.classList.toggle("nav-open", open);
    burger.setAttribute("aria-expanded", String(open));
    burger.querySelector("use").setAttribute("href", open ? "#i-close" : "#i-menu");
  }
  if (burger) burger.addEventListener("click", function () { setNav(!nav.classList.contains("is-open")); });
  var navClose = $(".nav__close");
  if (navClose) navClose.addEventListener("click", function () { setNav(false); });
  document.addEventListener("click", function (e) {
    if (document.body.classList.contains("nav-open") && !nav.contains(e.target) && !burger.contains(e.target)) setNav(false);
  });
  $$(".nav a").forEach(function (a) { a.addEventListener("click", function () { setNav(false); }); });

  /* ---------- Dropdowns (tap on mobile, keyboard on desktop) ---------- */
  $$(".has-drop > .nav__link").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      var li = btn.parentElement;
      var open = !li.classList.contains("is-open");
      $$(".has-drop.is-open").forEach(function (o) { if (o !== li) { o.classList.remove("is-open"); o.firstElementChild.setAttribute("aria-expanded", "false"); } });
      li.classList.toggle("is-open", open);
      btn.setAttribute("aria-expanded", String(open));
    });
  });
  document.addEventListener("click", function (e) {
    if (mobileNav.matches) return;
    $$(".has-drop.is-open").forEach(function (li) { if (!li.contains(e.target)) li.classList.remove("is-open"); });
  });

  /* ---------- Hero slider (V1) ---------- */
  var slides = $$(".hero__slide");
  if (slides.length > 1) {
    var dotsWrap = $(".hero__dots");
    var current = 0, timer;
    slides.forEach(function (_, i) {
      var d = document.createElement("button");
      d.setAttribute("aria-label", "Go to slide " + (i + 1));
      if (i === 0) d.classList.add("is-active");
      d.addEventListener("click", function () { go(i); restart(); });
      dotsWrap.appendChild(d);
    });
    var dots = $$("button", dotsWrap);
    function go(n) {
      slides[current].classList.remove("is-active");
      dots[current].classList.remove("is-active");
      current = (n + slides.length) % slides.length;
      slides[current].classList.add("is-active");
      dots[current].classList.add("is-active");
    }
    function restart() { clearInterval(timer); timer = setInterval(function () { go(current + 1); }, 6500); }
    var prev = $(".hero__arrow--prev"), next = $(".hero__arrow--next");
    if (prev) prev.addEventListener("click", function () { go(current - 1); restart(); });
    if (next) next.addEventListener("click", function () { go(current + 1); restart(); });
    restart();
  }

  /* ---------- Tabs ---------- */
  $$(".tab").forEach(function (tab) {
    tab.addEventListener("click", function () {
      $$(".tab").forEach(function (t) { t.classList.remove("is-active"); t.setAttribute("aria-selected", "false"); });
      $$(".tab-panel").forEach(function (p) { p.classList.remove("is-active"); p.hidden = true; });
      tab.classList.add("is-active");
      tab.setAttribute("aria-selected", "true");
      var panel = $("#tab-" + tab.dataset.tab);
      panel.hidden = false;
      panel.classList.add("is-active");
    });
  });

  /* ---------- Testimonial slider ---------- */
  var track = $(".tslider__track");
  if (track) {
    $$(".tslider__btn").forEach(function (b) {
      b.addEventListener("click", function () {
        var card = track.firstElementChild;
        var step = card.getBoundingClientRect().width + parseFloat(getComputedStyle(track).columnGap || 24);
        var max = track.scrollWidth - track.clientWidth - 4;
        var dir = Number(b.dataset.dir);
        if (dir > 0 && track.scrollLeft >= max) track.scrollTo({ left: 0 });
        else if (dir < 0 && track.scrollLeft <= 0) track.scrollTo({ left: track.scrollWidth });
        else track.scrollBy({ left: dir * step });
      });
    });
  }

  /* ---------- Demo forms (mockup only: nothing is sent) ---------- */
  $$(".demo-form").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      form.classList.add("is-sent");
      var ok = $(".qform__ok", form);
      if (ok) ok.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  });

  /* ---------- Enquiry popup (modal on desktop, bottom sheet on mobile) ---------- */
  var enq = $("#enquiry");
  if (enq) {
    var enqPanel = $(".enq__panel", enq);
    var enqForm = $(".enq__form", enq);
    var enqTitle = $("#enqTitle", enq);
    var enqChip = $(".enq__chip", enq);
    var enqSel = $("select[name=service]", enq);
    var enqOpener = null, enqTimer;
    var focusables = function () {
      return $$("a[href], button, input, select, textarea", enqPanel).filter(function (el) { return el.offsetParent !== null && !el.disabled; });
    };
    var openEnq = function (trigger) {
      enqOpener = trigger || null;
      var d = trigger ? trigger.dataset : {};
      enqTitle.textContent = d.title || "Get a Free Quote";
      enqForm.classList.remove("is-sent");
      enqForm.style.minHeight = "";
      if (d.service) {
        $$("option", enqSel).forEach(function (o) { o.selected = o.textContent === d.service; });
      } else if (!enqSel.value) {
        enqSel.selectedIndex = 0;
      }
      enqChip.hidden = !d.product;
      $("span", enqChip).textContent = d.product || "";
      setNav(false);
      clearTimeout(enqTimer);
      enq.hidden = false;
      document.body.classList.add("enq-open");
      requestAnimationFrame(function () { requestAnimationFrame(function () { enq.classList.add("is-open"); }); });
      // focus the first field after the slide-in, without the page jumping
      enqTimer = setTimeout(function () {
        var first = $("input[name=name]", enq);
        if (first && !sheetMode.matches) first.focus({ preventScroll: true });
        else enqPanel.focus({ preventScroll: true });
      }, 320);
    };
    var closeEnq = function () {
      if (enq.hidden) return;
      enq.classList.remove("is-open");
      enqPanel.style.transform = "";
      document.body.classList.remove("enq-open");
      clearTimeout(enqTimer);
      enqTimer = setTimeout(function () { enq.hidden = true; }, 380);
      if (enqOpener) enqOpener.focus({ preventScroll: true });
    };
    enqPanel.setAttribute("tabindex", "-1");
    // keep the panel the same height when the thank-you message replaces the fields
    // (capture phase: runs before the shared demo-form handler adds .is-sent)
    enqForm.addEventListener("submit", function () { enqForm.style.minHeight = enqForm.offsetHeight + "px"; }, true);

    document.addEventListener("click", function (e) {
      var t = e.target.closest("[data-enquiry]");
      if (t) { e.preventDefault(); openEnq(t); return; }
      if (e.target.closest("[data-enq-close]")) { e.preventDefault(); closeEnq(); }
    });
    document.addEventListener("keydown", function (e) {
      if (enq.hidden) return;
      if (e.key === "Escape") { closeEnq(); return; }
      if (e.key !== "Tab") return;
      var f = focusables();
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && (document.activeElement === first || document.activeElement === enqPanel)) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });

    /* swipe down on the handle / heading to close the bottom sheet */
    var startY = null, dy = 0, sheetMode = window.matchMedia("(max-width: 760px)");
    var dragZone = function (el) { return el.closest(".enq__handle, .enq__head, .enq__done"); };
    enqPanel.addEventListener("touchstart", function (e) {
      if (!sheetMode.matches || !dragZone(e.target) || e.touches.length !== 1) return;
      startY = e.touches[0].clientY; dy = 0;
      enqPanel.classList.add("is-dragging");
    }, { passive: true });
    enqPanel.addEventListener("touchmove", function (e) {
      if (startY === null) return;
      dy = Math.max(0, e.touches[0].clientY - startY);
      enqPanel.style.transform = "translateY(" + dy + "px)";
    }, { passive: true });
    enqPanel.addEventListener("touchend", function () {
      if (startY === null) return;
      startY = null;
      enqPanel.classList.remove("is-dragging");
      if (dy > 90) closeEnq(); else enqPanel.style.transform = "";
    });
  }

  var params = new URLSearchParams(window.location.search);

  /* ---------- Product filter (products page, ?cat=cctv) ---------- */
  var filters = $$(".pfilter");
  if (filters.length) {
    var cards = $$("#pgrid .pcard");
    var setCat = function (cat, push) {
      if (!filters.some(function (f) { return f.dataset.cat === cat; })) cat = "all";
      filters.forEach(function (f) {
        var on = f.dataset.cat === cat;
        f.classList.toggle("is-active", on);
        f.setAttribute("aria-selected", String(on));
      });
      cards.forEach(function (c) { c.hidden = cat !== "all" && c.dataset.cat !== cat; });
      if (push && window.history.replaceState) {
        window.history.replaceState(null, "", cat === "all" ? window.location.pathname : "?cat=" + cat);
      }
    };
    filters.forEach(function (f) { f.addEventListener("click", function () { setCat(f.dataset.cat, true); }); });
    setCat(params.get("cat") || "all", false);
  }

  /* ---------- Quote form pre-fill (?service=...&product=...) ---------- */
  var quoteForm = $("#quoteForm");
  if (quoteForm) {
    var svc = params.get("service"), prod = params.get("product");
    var sel = $("select[name=service]", quoteForm);
    if (svc && sel) {
      $$("option", sel).forEach(function (o) { if (o.textContent === svc) o.selected = true; });
    }
    var pInput = $("input[name=product]", quoteForm);
    if (prod && pInput) pInput.value = prod;
  }

  /* ---------- Count-up stats ---------- */
  function countUp(el) {
    var target = Number(el.dataset.count), start = null, dur = 1600;
    function tick(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      el.textContent = Math.floor(target * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  /* ---------- Reveal on scroll ---------- */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target;
        el.classList.add("is-in");
        $$("[data-count]", el).forEach(countUp);
        io.unobserve(el);
        // once revealed, drop the reveal styles so hover transitions behave normally
        setTimeout(function () { el.classList.remove("reveal", "is-in"); el.style.transitionDelay = ""; }, 1200);
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
    $$(".reveal").forEach(function (el, i) {
      el.style.transitionDelay = (i % 4) * 80 + "ms";
      io.observe(el);
    });
  } else {
    $$(".reveal").forEach(function (el) { el.classList.add("is-in"); });
    $$("[data-count]").forEach(function (el) { el.textContent = el.dataset.count; });
  }
})();
