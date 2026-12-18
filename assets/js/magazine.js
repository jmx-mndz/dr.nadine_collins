/* WOW Life magazine reader: opens a PDF as a page-turning flipbook.
   Desktop shows two-page spreads with a 3D page turn; phones show one page at a time. */
(function () {
  "use strict";
  var reader = document.getElementById("reader");
  if (!reader) return;

  var book = reader.querySelector(".fbook");
  var slotL = reader.querySelector(".page-slot.left");
  var slotR = reader.querySelector(".page-slot.right");
  var titleEl = reader.querySelector(".reader-title span");
  var countEl = reader.querySelector(".r-count");
  var scrub = reader.querySelector(".r-scrub");
  var dl = reader.querySelector('[data-r="download"]');
  var loading = reader.querySelector(".reader-loading");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  var pdf = null, total = 0, view = 0, busy = false, single = false, zoomed = false, lastFocus = null, currentUrl = null;
  var cache = {}; // page number -> Promise<objectURL>
  var ratio = 612 / 792;

  function workerReady() {
    if (!window.pdfjsLib) return false;
    if (!window.pdfjsLib.GlobalWorkerOptions.workerSrc) {
      window.pdfjsLib.GlobalWorkerOptions.workerSrc = "assets/js/vendor/pdf.worker.min.js";
    }
    return true;
  }

  // ---------- layout ----------
  function isSingle() { return window.innerWidth < 900; }
  function views() { return single ? total : Math.floor(total / 2) + 1; }
  function pagesFor(v) {
    if (single) return [v + 1];
    if (v === 0) return [null, 1];
    var l = v * 2, r = v * 2 + 1;
    return [l <= total ? l : null, r <= total ? r : null];
  }
  function sizeBook() {
    var stage = reader.querySelector(".reader-stage");
    var maxH = stage.clientHeight - 30, maxW = stage.clientWidth - (single ? 24 : 160);
    var pageW = Math.min(maxW / (single ? 1 : 2), maxH * ratio);
    if (zoomed) pageW *= 1.6;
    book.style.setProperty("--pw", Math.floor(pageW) + "px");
    book.style.setProperty("--ph", Math.floor(pageW / ratio) + "px");
    book.classList.toggle("single", single);
  }

  // ---------- rendering ----------
  function render(n) {
    if (!n || n < 1 || n > total) return Promise.resolve(null);
    if (cache[n]) return cache[n];
    cache[n] = pdf.getPage(n).then(function (page) {
      var w = parseFloat(getComputedStyle(book).getPropertyValue("--pw")) || 500;
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      var base = page.getViewport({ scale: 1 });
      ratio = base.width / base.height;
      var scale = Math.max((w * dpr * (zoomed ? 1 : 1.15)) / base.width, 1.2);
      var vp = page.getViewport({ scale: scale });
      var c = document.createElement("canvas");
      c.width = Math.floor(vp.width); c.height = Math.floor(vp.height);
      return page.render({ canvasContext: c.getContext("2d"), viewport: vp }).promise.then(function () {
        return new Promise(function (res) { c.toBlob(function (b) { res(URL.createObjectURL(b)); }, "image/jpeg", 0.88); });
      });
    });
    return cache[n];
  }
  function pageEl(url, n) {
    var d = document.createElement("div");
    d.className = "pg" + (n ? (n % 2 === 0 ? " even" : " odd") : " blank");
    if (url) { var im = new Image(); im.src = url; im.alt = "Page " + n; im.draggable = false; d.appendChild(im); }
    return d;
  }
  function fill(slot, url, n) { slot.innerHTML = ""; slot.appendChild(pageEl(url, n)); slot.classList.toggle("empty", !n); }
  function preload(v) { pagesFor(v + 1).concat(pagesFor(v - 1), pagesFor(v + 2)).forEach(function (n) { if (n > 0 && n <= total) render(n); }); }

  function show(v) {
    var p = pagesFor(v);
    return Promise.all(p.map(render)).then(function (urls) {
      if (single) { fill(slotR, urls[0], p[0]); slotL.innerHTML = ""; }
      else { fill(slotL, urls[0], p[0]); fill(slotR, urls[1], p[1]); }
      book.classList.toggle("is-cover", !single && v === 0);
      book.classList.toggle("is-back", !single && !p[1]);
      view = v; updateUi(); preload(v);
    });
  }
  function updateUi() {
    var p = pagesFor(view).filter(Boolean);
    countEl.textContent = (p.length > 1 ? p[0] + "–" + p[1] : p[0]) + " / " + total;
    scrub.max = total; scrub.value = p[0];
    reader.querySelector(".r-prev").disabled = view <= 0;
    reader.querySelector(".r-next").disabled = view >= views() - 1;
  }

  // ---------- page turning ----------
  function turn(dir) {
    if (busy || !pdf) return;
    var target = view + dir;
    if (target < 0 || target >= views()) return;
    if (reduce) { show(target); return; }
    busy = true;
    var cur = pagesFor(view), nxt = pagesFor(target);
    Promise.all(nxt.map(render).concat(cur.map(render))).then(function (u) {
      var nu = u.slice(0, nxt.length), cu = u.slice(nxt.length);
      if (single) {
        var leaf = document.createElement("div");
        leaf.className = "leaf-single " + (dir > 0 ? "out-left" : "out-right");
        leaf.appendChild(pageEl(cu[0], cur[0]));
        fill(slotR, nu[0], nxt[0]);
        book.appendChild(leaf);
        requestAnimationFrame(function () { leaf.classList.add("go"); });
        setTimeout(function () { leaf.remove(); view = target; updateUi(); preload(target); busy = false; }, 620);
        return;
      }
      var leafEl = document.createElement("div");
      leafEl.className = "leaf " + (dir > 0 ? "fwd" : "back");
      var front = document.createElement("div"); front.className = "face front";
      var back = document.createElement("div"); back.className = "face back";
      var shade = '<span class="shade"></span>';
      if (dir > 0) {
        front.appendChild(pageEl(cu[1], cur[1])); back.appendChild(pageEl(nu[0], nxt[0]));
        fill(slotR, nu[1], nxt[1]);
      } else {
        front.appendChild(pageEl(cu[0], cur[0])); back.appendChild(pageEl(nu[1], nxt[1]));
        fill(slotL, nu[0], nxt[0]);
      }
      front.insertAdjacentHTML("beforeend", shade); back.insertAdjacentHTML("beforeend", shade);
      leafEl.appendChild(front); leafEl.appendChild(back);
      book.appendChild(leafEl);
      book.classList.toggle("is-cover", target === 0);
      book.classList.toggle("is-back", !nxt[1]);
      requestAnimationFrame(function () { requestAnimationFrame(function () { leafEl.classList.add("go"); }); });
      setTimeout(function () {
        if (dir > 0) fill(slotL, nu[0], nxt[0]); else fill(slotR, nu[1], nxt[1]);
        leafEl.remove(); view = target; updateUi(); preload(target); busy = false;
      }, 900);
    });
  }

  // ---------- open / close ----------
  function open(url, title, issue) {
    if (!workerReady()) { window.open(url, "_blank"); return; }
    lastFocus = document.activeElement;
    reader.hidden = false;
    document.documentElement.classList.add("reader-open");
    requestAnimationFrame(function () { reader.classList.add("show"); });
    titleEl.innerHTML = title || "WOW Life";
    dl.href = url;
    if (issue) history.replaceState(null, "", "#issue-" + String(issue).padStart(2, "0"));
    single = isSingle(); zoomed = false; reader.classList.remove("zoomed");
    sizeBook();
    if (currentUrl === url && pdf) { show(view); return; }
    reset();
    currentUrl = url;
    loading.classList.add("on");
    window.pdfjsLib.getDocument({ url: url, disableAutoFetch: false }).promise.then(function (doc) {
      pdf = doc; total = doc.numPages;
      return show(0);
    }).then(function () {
      loading.classList.remove("on");
      book.classList.add("enter");
      setTimeout(function () { book.classList.remove("enter"); }, 1200);
      reader.querySelector(".r-next").focus({ preventScroll: true });
    }).catch(function () {
      loading.classList.remove("on");
      loading.innerHTML = '<span>This issue could not be opened here. <a href="' + url + '" target="_blank" rel="noopener">Open the PDF</a></span>';
      loading.classList.add("on");
    });
  }
  function reset() {
    Object.keys(cache).forEach(function (k) { cache[k].then(function (u) { if (u) URL.revokeObjectURL(u); }); });
    cache = {}; pdf = null; total = 0; view = 0;
    slotL.innerHTML = ""; slotR.innerHTML = "";
  }
  function close() {
    reader.classList.remove("show");
    document.documentElement.classList.remove("reader-open");
    if (document.fullscreenElement) document.exitFullscreen();
    history.replaceState(null, "", location.pathname + location.search);
    setTimeout(function () { reader.hidden = true; }, 450);
    if (lastFocus) lastFocus.focus({ preventScroll: true });
  }

  // ---------- events ----------
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-reader]");
    if (!t) return;
    e.preventDefault();
    open(t.getAttribute("data-reader"), t.getAttribute("data-title"), t.getAttribute("data-issue"));
  });
  document.addEventListener("keydown", function (e) {
    var t = e.target.closest && e.target.closest(".mag2-cover[data-reader]");
    if (t && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); t.click(); return; }
    if (reader.hidden) return;
    if (e.key === "ArrowRight") turn(1);
    else if (e.key === "ArrowLeft") turn(-1);
    else if (e.key === "Escape") close();
  });
  reader.addEventListener("click", function (e) {
    var b = e.target.closest("[data-r]");
    if (b) {
      var r = b.getAttribute("data-r");
      if (r === "next") turn(1);
      else if (r === "prev") turn(-1);
      else if (r === "close") close();
      else if (r === "full") { if (!document.fullscreenElement) { if (reader.requestFullscreen) reader.requestFullscreen(); } else document.exitFullscreen(); }
      else if (r === "zoom") { zoomed = !zoomed; reader.classList.toggle("zoomed", zoomed); sizeBook(); cache = {}; show(view); }
      return;
    }
    // click page halves to turn
    var pg = e.target.closest(".page-slot");
    if (pg && !zoomed) turn(pg.classList.contains("left") && !single ? -1 : 1);
  });
  scrub.addEventListener("change", function () {
    var n = parseInt(scrub.value, 10);
    var v = single ? n - 1 : Math.floor(n / 2);
    show(Math.max(0, Math.min(views() - 1, v)));
  });
  // swipe
  var sx = null;
  book.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
  book.addEventListener("touchend", function (e) {
    if (sx === null || zoomed) return;
    var dx = e.changedTouches[0].clientX - sx; sx = null;
    if (Math.abs(dx) > 40) turn(dx < 0 ? 1 : -1);
  });
  var rt;
  window.addEventListener("resize", function () {
    if (reader.hidden) return;
    clearTimeout(rt);
    rt = setTimeout(function () {
      var was = single; single = isSingle(); sizeBook();
      if (was !== single) {
        var first = pagesFor(view).filter(Boolean)[0] || 1;
        view = single ? first - 1 : Math.floor(first / 2);
      }
      show(view);
    }, 200);
  });

  // archive filter chips
  document.querySelectorAll(".chip").forEach(function (c) {
    c.addEventListener("click", function () {
      document.querySelectorAll(".chip").forEach(function (x) { x.classList.toggle("active", x === c); });
      var f = c.getAttribute("data-filter");
      document.querySelectorAll(".mag2").forEach(function (m, i) {
        var on = f === "all" || m.getAttribute("data-yr") === f;
        m.classList.toggle("hide", !on);
        if (on) { m.classList.remove("pop"); void m.offsetWidth; m.style.animationDelay = (i % 8) * 0.05 + "s"; m.classList.add("pop"); }
      });
    });
  });

  // deep link: magazine.html#issue-14 opens that issue
  function fromHash() {
    var m = location.hash.match(/^#issue-(\d+)$/);
    if (!m) return;
    var el = document.querySelector('.mag2-cover[data-issue="' + parseInt(m[1], 10) + '"]');
    if (el) {
      var go = function () { open(el.getAttribute("data-reader"), el.getAttribute("data-title"), el.getAttribute("data-issue")); };
      if (window.pdfjsLib) setTimeout(go, 900); else window.addEventListener("load", function () { setTimeout(go, 900); });
    }
  }
  fromHash();
})();
