/* Premium motion layer: smooth scroll, custom cursor, word-by-word headings,
   page-transition curtain, gold particles in the hero, velocity-reactive marquee
   and image parallax. Everything switches off for reduced-motion users. */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var root = document.documentElement;
  if (reduce) return;

  // ---------- 1. Native scrolling (no smoothing, so there is no delay) ----------
  var velocity = 0, lastY = window.scrollY, lastT = performance.now(), scrolling = false;
  window.addEventListener("scroll", function () {
    var now = performance.now();
    velocity = (window.scrollY - lastY) / Math.max(16, now - lastT) * 16;
    lastY = window.scrollY; lastT = now;
    if (!scrolling) { scrolling = true; requestAnimationFrame(onScrollFrame); }
  }, { passive: true });

  // ---------- 2. Word-by-word heading reveal ----------
  document.querySelectorAll(".section-head h2, .page-hero h1, .mag-hero h1, .cta-band h2").forEach(function (h) {
    if (h.closest(".split-lines") || h.dataset.words) return;
    h.dataset.words = "1";
    var i = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (w) {
            if (!w) return;
            if (/^\s+$/.test(w)) { frag.appendChild(document.createTextNode(" ")); return; }
            var o = document.createElement("span"); o.className = "w";
            var s = document.createElement("span"); s.textContent = w; s.style.setProperty("--wi", i++);
            o.appendChild(s); frag.appendChild(o);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== "BR" && n.tagName !== "svg") walk(n);
      });
    })(h);
    h.classList.add("words");
  });
  if ("IntersectionObserver" in window) {
    var wio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("words-in"); wio.unobserve(e.target); } });
    }, { threshold: 0.3, rootMargin: "0px 0px -8% 0px" });
    document.querySelectorAll(".words").forEach(function (h) { wio.observe(h); });
  }

  // ---------- 3. Custom cursor ----------
  if (fine) {
    var dot = document.createElement("div"), ring = document.createElement("div");
    dot.className = "cur-dot"; ring.className = "cur-ring";
    ring.innerHTML = '<span class="cur-label"></span>';
    document.body.appendChild(ring); document.body.appendChild(dot);
    var label = ring.firstChild;
    var mx = -100, my = -100, rx = -100, ry = -100;
    root.classList.add("has-cursor");
    window.addEventListener("mousemove", function (e) { mx = e.clientX; my = e.clientY; root.classList.add("cur-on"); }, { passive: true });
    document.addEventListener("mouseleave", function () { root.classList.remove("cur-on"); });
    var looping = false;
    function loop() {
      rx += (mx - rx) * 0.3; ry += (my - ry) * 0.3;
      dot.style.transform = "translate3d(" + mx + "px," + my + "px,0)";
      ring.style.transform = "translate3d(" + rx + "px," + ry + "px,0)";
      if (Math.abs(mx - rx) > 0.3 || Math.abs(my - ry) > 0.3) requestAnimationFrame(loop); else looping = false;
    }
    window.addEventListener("mousemove", function () { if (!looping) { looping = true; requestAnimationFrame(loop); } }, { passive: true });
    document.addEventListener("mouseover", function (e) {
      var lab = e.target.closest("[data-cursor]");
      var hot = e.target.closest("a, button, input, select, textarea, [role=button], .card, .mag2-cover");
      ring.classList.toggle("is-label", !!lab);
      ring.classList.toggle("is-hot", !!hot && !lab);
      label.textContent = lab ? lab.getAttribute("data-cursor") : "";
      // light sections get a darker cursor
      ring.classList.toggle("on-light", !!e.target.closest(".bg-white, .bg-cream, .reader"));
      dot.classList.toggle("on-light", !!e.target.closest(".bg-white, .bg-cream"));
    });
    document.addEventListener("mousedown", function () { ring.classList.add("down"); });
    document.addEventListener("mouseup", function () { ring.classList.remove("down"); });
    // default labels for media
    document.querySelectorAll(".video-card, .yt-embed, [data-yt]").forEach(function (el) { if (!el.hasAttribute("data-cursor")) el.setAttribute("data-cursor", "Play"); });
  }

  // ---------- 4. Page transition curtain ----------
  var curtain = document.createElement("div");
  curtain.className = "page-curtain";
  curtain.innerHTML = '<span class="pc-panel"></span><img src="assets/img/logo-dn-256.png" alt="">';
  document.body.appendChild(curtain);
  window.addEventListener("pageshow", function () { curtain.classList.remove("in"); });
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[href]");
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
    var href = a.getAttribute("href");
    if (a.target === "_blank" || a.hasAttribute("download") || /^(#|mailto:|tel:|https?:|javascript:)/.test(href) || !/\.html(#.*)?$/.test(href)) return;
    if (href.split("#")[0] === location.pathname.split("/").pop()) return;
    e.preventDefault();
    curtain.classList.add("in");
    setTimeout(function () { location.href = href; }, 560);
  });

  // ---------- 5. Gold particles in the home hero (light version) ----------
  var hero = document.querySelector(".hero-video");
  if (hero && window.innerWidth > 1024 && (navigator.hardwareConcurrency || 4) >= 4) {
    var cv = document.createElement("canvas");
    cv.className = "hero-dust"; cv.setAttribute("aria-hidden", "true");
    hero.appendChild(cv);
    var ctx = cv.getContext("2d"), W, H, parts = [], running = true, px = 0.5, py = 0.5, last = 0;
    var sprite = document.createElement("canvas"); sprite.width = sprite.height = 32;
    var sg = sprite.getContext("2d"), grd = sg.createRadialGradient(16, 16, 0, 16, 16, 16);
    grd.addColorStop(0, "rgba(243,206,160,1)"); grd.addColorStop(1, "rgba(217,162,127,0)");
    sg.fillStyle = grd; sg.fillRect(0, 0, 32, 32);
    var size = function () { W = hero.clientWidth; H = hero.clientHeight; cv.width = W; cv.height = H; };
    size(); window.addEventListener("resize", size);
    for (var i = 0; i < 40; i++) parts.push({ x: Math.random(), y: Math.random(), r: Math.random() * 6 + 3, s: Math.random() * 0.0005 + 0.00015, a: Math.random() * 6.28, d: Math.random() * 0.6 + 0.4 });
    hero.addEventListener("mousemove", function (e) { var r = hero.getBoundingClientRect(); px = (e.clientX - r.left) / r.width; py = (e.clientY - r.top) / r.height; }, { passive: true });
    new IntersectionObserver(function (es) { running = es[0].isIntersecting; if (running) requestAnimationFrame(draw); }).observe(hero);
    function draw(t) {
      if (!running) return;
      requestAnimationFrame(draw);
      if (t - last < 33) return; // about 30 frames a second is plenty for slow dust
      last = t;
      ctx.clearRect(0, 0, W, H);
      for (var k = 0; k < parts.length; k++) {
        var p = parts[k];
        p.y -= p.s; p.a += 0.02;
        if (p.y < -0.02) { p.y = 1.02; p.x = Math.random(); }
        ctx.globalAlpha = 0.25 + Math.sin(p.a) * 0.2 + 0.2;
        var x = (p.x + Math.sin(p.a * 0.5) * 0.004 + (px - 0.5) * 0.03 * p.d) * W - p.r, y = (p.y + (py - 0.5) * 0.03 * p.d) * H - p.r;
        ctx.drawImage(sprite, x, y, p.r * 2, p.r * 2);
      }
    }
    requestAnimationFrame(draw);
  }

  // ---------- 6. Marquee lean + image parallax, only while the page is moving ----------
  var tracks = document.querySelectorAll(".marquee-track, .cover-ribbon-track");
  var pimgs = Array.prototype.slice.call(document.querySelectorAll(".split-media img")).filter(function (im) { return !im.closest(".hero-video"); });
  pimgs.forEach(function (im) { im.classList.add("px-img"); });
  var visible = new Set();
  if ("IntersectionObserver" in window) {
    var vio = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) visible.add(e.target); else visible.delete(e.target); }); }, { rootMargin: "100px 0px" });
    pimgs.forEach(function (im) { vio.observe(im); });
    tracks.forEach(function (t) { vio.observe(t); });
  }
  var skew = 0;
  function onScrollFrame() {
    var target = Math.max(-6, Math.min(6, velocity * 0.3));
    skew += (target - skew) * 0.2;
    velocity *= 0.85;
    var vh = window.innerHeight;
    visible.forEach(function (el) {
      if (el.classList.contains("px-img")) {
        var r = el.parentElement.getBoundingClientRect();
        el.style.setProperty("--py", ((((r.top + r.height / 2) - vh / 2) / vh) * -26).toFixed(1) + "px");
      } else {
        el.style.setProperty("--skew", skew.toFixed(2) + "deg");
      }
    });
    if (Math.abs(skew) > 0.05 || Math.abs(velocity) > 0.05) requestAnimationFrame(onScrollFrame);
    else {
      scrolling = false;
      tracks.forEach(function (t) { t.style.setProperty("--skew", "0deg"); });
    }
  }
})();
