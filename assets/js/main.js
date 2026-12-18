/* Dr. Nadine Collins — site interactions */
(function () {
  "use strict";
  var body = document.body;

  // Mobile navigation
  var toggle = document.querySelector(".nav-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".mobile-drawer a").forEach(function (a) {
      a.addEventListener("click", function () {
        body.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && body.classList.contains("nav-open")) {
        body.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });
  }

  // Header shadow, floating CTA, back-to-top
  var header = document.querySelector(".site-header");
  var floatCta = document.querySelector(".float-cta");
  var backTop = document.querySelector(".back-top");
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle("scrolled", y > 30);
    if (floatCta) floatCta.classList.toggle("show", y > 500);
    if (backTop) backTop.classList.toggle("show", y > 900);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (backTop) backTop.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });

  // Reveal on scroll
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  // Testimonial slider
  document.querySelectorAll(".testimonial-slider").forEach(function (slider) {
    var slides = slider.querySelectorAll(".t-slide");
    var dotsWrap = slider.querySelector(".t-dots");
    if (!slides.length) return;
    var i = 0, timer;
    slides.forEach(function (_, n) {
      var b = document.createElement("button");
      b.setAttribute("aria-label", "Show testimonial " + (n + 1));
      b.addEventListener("click", function () { go(n); restart(); });
      dotsWrap.appendChild(b);
    });
    var dots = dotsWrap.querySelectorAll("button");
    function go(n) {
      slides[i].classList.remove("active"); dots[i].classList.remove("active");
      i = (n + slides.length) % slides.length;
      slides[i].classList.add("active"); dots[i].classList.add("active");
    }
    function restart() { clearInterval(timer); timer = setInterval(function () { go(i + 1); }, 8000); }
    slider.querySelector(".t-prev").addEventListener("click", function () { go(i - 1); restart(); });
    slider.querySelector(".t-next").addEventListener("click", function () { go(i + 1); restart(); });
    slider.addEventListener("mouseenter", function () { clearInterval(timer); });
    slider.addEventListener("mouseleave", restart);
    go(0); restart();
  });

  // Click-to-play YouTube (loads the video only when asked)
  document.querySelectorAll(".video-poster").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var id = btn.getAttribute("data-video");
      var iframe = document.createElement("iframe");
      iframe.src = "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0";
      iframe.title = btn.getAttribute("aria-label") || "Video";
      iframe.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
      iframe.allowFullscreen = true;
      btn.replaceWith(iframe);
    });
  });

  // Accordion
  document.querySelectorAll(".acc-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var item = btn.closest(".acc-item");
      var panel = item.querySelector(".acc-panel");
      var open = item.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      panel.style.maxHeight = open ? panel.scrollHeight + "px" : 0;
    });
  });

  // Forms: placeholder handler until the GoHighLevel form embeds are added.
  document.querySelectorAll("form[data-demo-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var ok = form.querySelector(".form-success") || form.parentElement.querySelector(".form-success");
      if (ok) ok.classList.add("show");
      form.reset();
    });
  });

  var root = document.documentElement;
  var fine = window.matchMedia && window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Loader: shows the logo seal, then lifts away like a curtain.
  (function () {
    var seen = root.classList.contains("seen");
    var minTime = reduceMotion ? 0 : (seen ? 750 : 1800);
    var start = Date.now();
    function done() {
      var wait = Math.max(0, minTime - (Date.now() - start));
      setTimeout(function () {
        root.classList.add("loaded");
        setTimeout(function () { root.classList.add("ready"); }, 250);
        try { sessionStorage.setItem("dn-loaded", "1"); } catch (e) {}
      }, wait);
    }
    if (document.readyState === "complete") done(); else window.addEventListener("load", done);
    setTimeout(done, 3200); // never wait on slow images
  })();

  // Scroll progress bar + parallax
  var prog = document.querySelector(".scroll-progress");
  var pageHero = document.querySelector(".page-hero");
  var heroVid = document.querySelector(".hero-bg");
  var ticking = false;
  function onFrame() {
    var y = window.scrollY || window.pageYOffset;
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if (prog) prog.style.setProperty("--p", h > 0 ? (y / h).toFixed(4) : 0);
    if (!reduceMotion) {
      if (heroVid && y < window.innerHeight * 1.2) heroVid.style.setProperty("--hero-par", (y * 0.25).toFixed(1) + "px");
      if (pageHero && y < 900) pageHero.style.setProperty("--parallax", (y * 0.3).toFixed(1) + "px");
    }
    ticking = false;
  }
  window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(onFrame); } }, { passive: true });
  onFrame();

  // Card spotlight + gentle 3D tilt (mouse only)
  if (fine && !reduceMotion) {
    document.querySelectorAll(".card, .pillar, .book-option, .module, .quote-card").forEach(function (el) {
      var tilt = el.matches(".card, .pillar, .book-option");
      el.addEventListener("mousemove", function (e) {
        var r = el.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width, yy = (e.clientY - r.top) / r.height;
        el.style.setProperty("--mx", (x * 100) + "%");
        el.style.setProperty("--my", (yy * 100) + "%");
        if (tilt) el.style.transform = "perspective(1000px) translateY(-8px) rotateX(" + ((0.5 - yy) * 5).toFixed(2) + "deg) rotateY(" + ((x - 0.5) * 6).toFixed(2) + "deg)";
      });
      el.addEventListener("mouseleave", function () { el.style.transform = ""; });
    });

    // Magnetic buttons
    document.querySelectorAll(".btn").forEach(function (b) {
      b.classList.add("magnetic");
      b.addEventListener("mousemove", function (e) {
        var r = b.getBoundingClientRect();
        b.style.transform = "translate(" + ((e.clientX - r.left - r.width / 2) * 0.18).toFixed(1) + "px," + ((e.clientY - r.top - r.height / 2) * 0.28).toFixed(1) + "px)";
      });
      b.addEventListener("mouseleave", function () { b.style.transform = ""; });
    });
  }

  // Count-up numbers in stats when they scroll into view
  if ("IntersectionObserver" in window && !reduceMotion) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        cio.unobserve(en.target);
        var el = en.target.querySelector(".num") || en.target, txt = el.textContent, m = txt.match(/^(\d+)(.*)$/);
        if (!m || el.children.length) return;
        var end = parseInt(m[1], 10), suffix = m[2], t0 = null;
        function step(ts) {
          if (!t0) t0 = ts;
          var k = Math.min(1, (ts - t0) / 1600), e = 1 - Math.pow(1 - k, 3);
          el.textContent = Math.round(end * e) + suffix;
          if (k < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
      });
    }, { threshold: 0.6 });
    document.querySelectorAll(".stat strong, .hero-proof strong").forEach(function (el) { cio.observe(el); });
  }

  // Hero background video: loads the right file for the screen size,
  // skips it for reduced-motion users, and falls back to the poster image.
  var hv = document.querySelector(".hero-bg");
  if (hv) {
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!reduce) {
      var mobile = window.matchMedia("(max-width: 720px)").matches;
      var src = mobile ? hv.getAttribute("data-src-mobile") : hv.getAttribute("data-src-desktop");
      if (mobile && hv.getAttribute("data-poster-mobile")) hv.poster = hv.getAttribute("data-poster-mobile");
      var s = document.createElement("source");
      s.src = src; s.type = "video/mp4";
      s.addEventListener("error", function () {
        if (mobile && s.src.indexOf("mobile") > -1) { s.src = hv.getAttribute("data-src-desktop"); hv.load(); }
      });
      hv.appendChild(s);
      hv.load();
      var p = hv.play();
      if (p && p.catch) p.catch(function () {});
      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (en) {
          en.forEach(function (e) { if (e.isIntersecting) { var q = hv.play(); if (q && q.catch) q.catch(function () {}); } else { hv.pause(); } });
        }).observe(hv);
      }
    }
  }

  // Footer year
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
