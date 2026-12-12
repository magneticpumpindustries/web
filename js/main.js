/* ==========================================================================
   MAGNETICS PUMP — CORE JS
   All reusable behaviour lives here. No page should define its own copies.
   ========================================================================== */
(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", init);

  function init() {
    setActiveNav();
    initStickyHeader();
    initMobileNav();
    initBackToTop();
    initRevealOnScroll();
    initCounters();
    initSliders();
    initLightboxGalleries();
    initProductFilter();
    initSeriesFilter();
    initGalleryFilter();
    initTabs();
    initAccordion();
    initFormValidation();
    initPdThumbs();
    initVideoGallery();
  }

  /* ---------------- Active nav state ---------------- */
  function setActiveNav() {
    var path = location.pathname.split("/").pop() || "index.html";
    document.querySelectorAll("[data-nav-link]").forEach(function (a) {
      var href = a.getAttribute("href");
      if (href === path || (path === "" && href === "index.html")) {
        a.classList.add("active");
      }
    });
  }

  /* ---------------- Sticky header ---------------- */
  function initStickyHeader() {
    var header = document.querySelector(".site-header");
    if (!header) return;
    var isHome = document.body.classList.contains("page-home");
    function onScroll() {
      if (window.scrollY > 40) {
        header.classList.add("solid");
      } else if (isHome) {
        header.classList.remove("solid");
      }
    }
    if (!isHome) header.classList.add("solid");
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------------- Mobile nav ---------------- */
  function initMobileNav() {
    var toggle = document.querySelector(".hamburger");
    var nav = document.querySelector(".mobile-nav");
    var overlay = document.querySelector(".nav-overlay");
    if (!toggle || !nav) return;

    function close() {
      toggle.classList.remove("open");
      nav.classList.remove("open");
      if (overlay) overlay.classList.remove("open");
      document.body.style.overflow = "";
    }
    function open() {
      toggle.classList.add("open");
      nav.classList.add("open");
      if (overlay) overlay.classList.add("open");
      document.body.style.overflow = "hidden";
    }
    toggle.addEventListener("click", function () {
      nav.classList.contains("open") ? close() : open();
    });
    if (overlay) overlay.addEventListener("click", close);

    nav.querySelectorAll("[data-sub-toggle]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var sub = btn.parentElement.querySelector(".sub");
        var isOpen = sub.classList.contains("open");
        nav.querySelectorAll(".sub.open").forEach(function (s) { s.classList.remove("open"); });
        if (!isOpen) sub.classList.add("open");
      });
    });
  }

  /* ---------------- Back to top ---------------- */
  function initBackToTop() {
    var btn = document.querySelector(".back-to-top");
    if (!btn) return;
    window.addEventListener("scroll", function () {
      btn.classList.toggle("show", window.scrollY > 600);
    }, { passive: true });
    btn.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  /* ---------------- Reveal on scroll ---------------- */
  function initRevealOnScroll() {
    var items = document.querySelectorAll("[data-reveal]");
    if (!items.length) return;
    if (!("IntersectionObserver" in window)) {
      items.forEach(function (el) { el.classList.add("in"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
    items.forEach(function (el) {
      // Elements taller than the viewport can never reach the 0.15 threshold,
      // so reveal them as soon as any part enters the viewport.
      if (el.getBoundingClientRect().height > window.innerHeight * 0.8) {
        el.classList.add("in");
        return;
      }
      io.observe(el);
    });
  }

  /* ---------------- Animated counters ---------------- */
  function initCounters() {
    var counters = document.querySelectorAll("[data-count]");
    if (!counters.length) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        animateCount(entry.target);
        io.unobserve(entry.target);
      });
    }, { threshold: 0.4 });
    counters.forEach(function (el) { io.observe(el); });
  }
  function animateCount(el) {
    var target = parseFloat(el.getAttribute("data-count"));
    var suffix = el.getAttribute("data-suffix") || "";
    var duration = 1600;
    var start = null;
    function step(ts) {
      if (!start) start = ts;
      var progress = Math.min((ts - start) / duration, 1);
      var eased = 1 - Math.pow(1 - progress, 3);
      var value = Math.floor(eased * target);
      el.textContent = value + suffix;
      if (progress < 1) requestAnimationFrame(step);
      else el.textContent = target + suffix;
    }
    requestAnimationFrame(step);
  }

  /* ---------------- Generic sliders ---------------- */
  function initSliders() {
    document.querySelectorAll("[data-slider]").forEach(function (root) {
      new Slider(root);
    });
  }

  function Slider(root) {
    var track = root.querySelector(".slider-track");
    var slides = Array.prototype.slice.call(track.children);
    var prevBtn = root.querySelector("[data-prev]");
    var nextBtn = root.querySelector("[data-next]");
    var dotsWrap = root.querySelector("[data-dots]");
    var perView = parseInt(root.getAttribute("data-per-view") || "1", 10);
    var autoplay = root.getAttribute("data-autoplay") === "true";
    var interval = parseInt(root.getAttribute("data-interval") || "4500", 10);
    var index = 0;
    var timer = null;
    var self = this;

    function getPerView() {
      var w = window.innerWidth;
      if (w <= 768) return 1;
      if (w <= 992) return Math.min(2, perView);
      return perView;
    }

    function maxIndex() {
      return Math.max(0, slides.length - getPerView());
    }

    function layout() {
      var pv = getPerView();
      slides.forEach(function (s) {
        s.style.flex = "0 0 " + (100 / pv) + "%";
        s.style.maxWidth = (100 / pv) + "%";
      });
      goTo(Math.min(index, maxIndex()));
    }

    function goTo(i) {
      index = Math.max(0, Math.min(i, maxIndex()));
      track.style.transform = "translateX(-" + (index * (100 / getPerView())) + "%)";
      updateDots();
    }

    function updateDots() {
      if (!dotsWrap) return;
      dotsWrap.innerHTML = "";
      var count = maxIndex() + 1;
      for (var i = 0; i < count; i++) {
        var d = document.createElement("button");
        d.type = "button";
        d.setAttribute("aria-label", "Go to slide " + (i + 1));
        if (i === index) d.classList.add("active");
        (function (idx) {
          d.addEventListener("click", function () { goTo(idx); resetAutoplay(); });
        })(i);
        dotsWrap.appendChild(d);
      }
    }

    function resetAutoplay() {
      if (!autoplay) return;
      clearInterval(timer);
      timer = setInterval(function () {
        goTo(index >= maxIndex() ? 0 : index + 1);
      }, interval);
    }

    if (nextBtn) nextBtn.addEventListener("click", function () { goTo(index >= maxIndex() ? 0 : index + 1); resetAutoplay(); });
    if (prevBtn) prevBtn.addEventListener("click", function () { goTo(index <= 0 ? maxIndex() : index - 1); resetAutoplay(); });

    // touch/swipe
    var startX = null;
    track.addEventListener("touchstart", function (e) { startX = e.touches[0].clientX; }, { passive: true });
    track.addEventListener("touchend", function (e) {
      if (startX === null) return;
      var diff = e.changedTouches[0].clientX - startX;
      if (diff > 50) goTo(index - 1);
      else if (diff < -50) goTo(index + 1);
      startX = null;
      resetAutoplay();
    });

    root.addEventListener("mouseenter", function () { clearInterval(timer); });
    root.addEventListener("mouseleave", resetAutoplay);

    window.addEventListener("resize", layout);
    layout();
    resetAutoplay();
  }

  /* ---------------- Lightbox gallery ---------------- */
  function initLightboxGalleries() {
    var items = document.querySelectorAll("[data-lightbox-item]");
    if (!items.length) return;
    var lightbox = document.querySelector(".lightbox");
    if (!lightbox) return;
    var imgEl = lightbox.querySelector("img");
    var closeBtn = lightbox.querySelector(".lightbox-close");
    var prevBtn = lightbox.querySelector(".lightbox-prev");
    var nextBtn = lightbox.querySelector(".lightbox-next");
    var list = Array.prototype.slice.call(items);
    var current = 0;

    function show(i) {
      current = (i + list.length) % list.length;
      var full = list[current].getAttribute("data-full") || list[current].querySelector("img").src;
      imgEl.src = full;
      imgEl.alt = list[current].querySelector("img").alt || "";
    }
    function open(i) {
      show(i);
      lightbox.classList.add("open");
      document.body.style.overflow = "hidden";
    }
    function close() {
      lightbox.classList.remove("open");
      document.body.style.overflow = "";
    }
    list.forEach(function (el, i) {
      el.addEventListener("click", function () { open(i); });
    });
    if (closeBtn) closeBtn.addEventListener("click", close);
    if (nextBtn) nextBtn.addEventListener("click", function () { show(current + 1); });
    if (prevBtn) prevBtn.addEventListener("click", function () { show(current - 1); });
    lightbox.addEventListener("click", function (e) { if (e.target === lightbox) close(); });
    document.addEventListener("keydown", function (e) {
      if (!lightbox.classList.contains("open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowRight") show(current + 1);
      if (e.key === "ArrowLeft") show(current - 1);
    });
  }

  /* ---------------- Product filter + search ---------------- */
  function initProductFilter() {
    var grid = document.querySelector("[data-product-grid]");
    if (!grid) return;
    var cards = Array.prototype.slice.call(grid.querySelectorAll("[data-category]"));
    var filterBtns = document.querySelectorAll("[data-filter]");
    var searchInput = document.querySelector("[data-product-search]");
    var activeFilter = "all";

    function apply() {
      var term = (searchInput && searchInput.value || "").trim().toLowerCase();
      var visibleCount = 0;
      cards.forEach(function (card) {
        var cat = card.getAttribute("data-category");
        var name = (card.getAttribute("data-name") || "").toLowerCase();
        var matchesFilter = activeFilter === "all" || cat === activeFilter;
        var matchesSearch = !term || name.indexOf(term) !== -1;
        var show = matchesFilter && matchesSearch;
        card.style.display = show ? "" : "none";
        if (show) visibleCount++;
      });
      var emptyState = document.querySelector("[data-product-empty]");
      if (emptyState) emptyState.style.display = visibleCount ? "none" : "block";
    }

    filterBtns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        filterBtns.forEach(function (b) { b.classList.remove("active"); });
        btn.classList.add("active");
        activeFilter = btn.getAttribute("data-filter");
        apply();
      });
    });
    if (searchInput) searchInput.addEventListener("input", apply);
    apply();
  }

  /* ---------------- Series filter (V-series pumps / motors) ---------------- */
  function initSeriesFilter() {
    var grid = document.querySelector("[data-series-grid]");
    if (!grid) return;
    var cards = Array.prototype.slice.call(grid.querySelectorAll("[data-series]"));
    var btns = document.querySelectorAll("[data-series-filter]");
    var searchInput = document.querySelector("[data-product-search]");
    var activeFilter = "all";

    function apply() {
      var term = (searchInput && searchInput.value || "").trim().toLowerCase();
      var visible = 0;
      cards.forEach(function (card) {
        var tokens = (card.getAttribute("data-series") || "").split(/\s+/);
        var name = (card.getAttribute("data-name") || "").toLowerCase();
        var matchesFilter = activeFilter === "all" || tokens.indexOf(activeFilter) !== -1;
        var matchesSearch = !term || name.indexOf(term) !== -1;
        var show = matchesFilter && matchesSearch;
        card.style.display = show ? "" : "none";
        if (show) visible++;
      });
      var empty = document.querySelector("[data-series-empty]");
      if (empty) empty.style.display = visible ? "none" : "block";
    }

    btns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        btns.forEach(function (b) {
          b.classList.remove("active");
          b.setAttribute("aria-selected", "false");
        });
        btn.classList.add("active");
        btn.setAttribute("aria-selected", "true");
        activeFilter = btn.getAttribute("data-series-filter");
        apply();
      });
    });
    if (searchInput) searchInput.addEventListener("input", apply);
    apply();
  }

  /* ---------------- Gallery category filter ---------------- */
  function initGalleryFilter() {
    var grid = document.querySelector("[data-gallery-grid]");
    if (!grid) return;
    var items = Array.prototype.slice.call(grid.querySelectorAll("[data-gcat]"));
    var btns = document.querySelectorAll("[data-gfilter]");
    btns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        btns.forEach(function (b) { b.classList.remove("active"); });
        btn.classList.add("active");
        var f = btn.getAttribute("data-gfilter");
        items.forEach(function (it) {
          var show = f === "all" || it.getAttribute("data-gcat") === f;
          it.style.display = show ? "" : "none";
        });
      });
    });
  }

  /* ---------------- Tabs (product detail) ---------------- */
  function initTabs() {
    document.querySelectorAll("[data-tabs]").forEach(function (wrap) {
      var btns = wrap.querySelectorAll("[data-tab-btn]");
      var panes = wrap.querySelectorAll("[data-tab-pane]");
      btns.forEach(function (btn) {
        btn.addEventListener("click", function () {
          var target = btn.getAttribute("data-tab-btn");
          btns.forEach(function (b) { b.classList.remove("active"); });
          panes.forEach(function (p) { p.classList.remove("active"); });
          btn.classList.add("active");
          wrap.querySelector('[data-tab-pane="' + target + '"]').classList.add("active");
        });
      });
    });
  }

  /* ---------------- Product detail thumbnail swap ---------------- */
  function initPdThumbs() {
    var main = document.querySelector("[data-pd-main]");
    if (!main) return;
    document.querySelectorAll("[data-pd-thumb]").forEach(function (thumb) {
      thumb.addEventListener("click", function () {
        document.querySelectorAll("[data-pd-thumb]").forEach(function (t) { t.classList.remove("active"); });
        thumb.classList.add("active");
        main.src = thumb.getAttribute("data-full") || thumb.src;
      });
    });
  }

  /* ---------------- FAQ accordion ---------------- */
  function initAccordion() {
    document.querySelectorAll("[data-accordion-item]").forEach(function (item) {
      var trigger = item.querySelector("[data-accordion-trigger]");
      var panel = item.querySelector("[data-accordion-panel]");
      if (!trigger || !panel) return;
      trigger.addEventListener("click", function () {
        var isOpen = item.classList.contains("open");
        item.closest("[data-accordion]").querySelectorAll("[data-accordion-item]").forEach(function (i) {
          i.classList.remove("open");
          i.querySelector("[data-accordion-panel]").style.maxHeight = null;
        });
        if (!isOpen) {
          item.classList.add("open");
          panel.style.maxHeight = panel.scrollHeight + "px";
        }
      });
    });
  }

  /* ---------------- Video gallery (featured player + poster grid) ---------------- */
  function initVideoGallery() {
    var feature = document.querySelector("[data-video-feature]");
    if (!feature) return;
    var video = feature.querySelector("video");
    var playBtn = feature.querySelector("[data-video-play]");
    var titleEl = feature.querySelector("[data-video-title]");
    var descEl = feature.querySelector("[data-video-desc]");
    var tagEl = feature.querySelector("[data-video-tag]");
    var tiles = Array.prototype.slice.call(document.querySelectorAll("[data-video-src]"));
    if (!video) return;

    function load(src, title, desc, tag, posterSrc) {
      feature.classList.remove("is-playing");
      video.pause();
      video.setAttribute("src", src);
      if (posterSrc) video.setAttribute("poster", posterSrc);
      video.load();
      if (titleEl && title) titleEl.textContent = title;
      if (descEl) descEl.textContent = desc || "";
      if (tagEl) tagEl.textContent = tag || "Video";
      tiles.forEach(function (t) {
        t.classList.toggle("active", t.getAttribute("data-video-src") === src);
      });
    }

    function play() {
      feature.classList.add("is-playing");
      var p = video.play();
      if (p && typeof p.catch === "function") p.catch(function () {});
    }

    if (playBtn) playBtn.addEventListener("click", play);
    video.addEventListener("click", function () {
      if (video.paused) play();
      else video.pause();
    });
    video.addEventListener("play", function () { feature.classList.add("is-playing"); });
    video.addEventListener("pause", function () {
      if (video.currentTime === 0) feature.classList.remove("is-playing");
    });

    tiles.forEach(function (tile) {
      tile.addEventListener("click", function () {
        load(
          tile.getAttribute("data-video-src"),
          tile.getAttribute("data-video-title"),
          tile.getAttribute("data-video-desc"),
          tile.getAttribute("data-video-tag"),
          tile.getAttribute("data-video-poster")
        );
        feature.scrollIntoView({ behavior: "smooth", block: "center" });
        play();
      });
    });
  }

  /* ---------------- Contact form validation ---------------- */
  function initFormValidation() {
    var form = document.querySelector("[data-enquiry-form]");
    if (!form) return;
    var msg = form.querySelector("[data-form-msg]");

    function setError(field, message) {
      var wrap = field.closest(".form-field");
      wrap.classList.add("error");
      var err = wrap.querySelector(".field-error");
      if (err) err.textContent = message;
    }
    function clearError(field) {
      field.closest(".form-field").classList.remove("error");
    }
    function isValidEmail(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v); }
    function isValidPhone(v) { return /^[0-9+\-\s()]{7,16}$/.test(v); }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var valid = true;
      form.querySelectorAll("[required]").forEach(function (field) {
        clearError(field);
        if (!field.value.trim()) {
          setError(field, "This field is required.");
          valid = false;
        } else if (field.type === "email" && !isValidEmail(field.value)) {
          setError(field, "Enter a valid email address.");
          valid = false;
        } else if (field.type === "tel" && !isValidPhone(field.value)) {
          setError(field, "Enter a valid phone number.");
          valid = false;
        }
      });

      if (!msg) return;
      msg.classList.remove("success", "error", "show");
      if (!valid) {
        msg.textContent = "Please correct the highlighted fields and try again.";
        msg.classList.add("error", "show");
        return;
      }
      msg.textContent = "Thank you. Your enquiry has been received — our team will contact you shortly.";
      msg.classList.add("success", "show");
      form.reset();
    });
  }
})();
