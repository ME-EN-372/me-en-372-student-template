/* Presentation engine shared by the open course decks.

   Slide view: one 1280 x 720 slide at a time, scaled to the window, stepped
   with the arrow keys or the arrows at the bottom right.
   Page view: every slide stacked as one long page, for phones and short
   windows, or by choice. It is also what a reader gets if this file never
   runs: deck.css lays the slides out as a page until this script marks the
   document ready.

   Progress (the last slide, predictions and answers in the interactive
   pieces, and the problem number that sets each student's numbers) is saved
   in this browser's localStorage only. Nothing is sent anywhere. The progress
   panel ("p", or the button on the title slide) exports it to a file,
   imports it on another device, and resets it.

   A deck includes, in <head>:
     <link rel="stylesheet" href="../../../assets/deck/deck.css">
     <script>document.documentElement.classList.add("deck-js");
       addEventListener("DOMContentLoaded",function(){if(!window.deckReady)
       document.documentElement.classList.remove("deck-js");});</script>
   and, at the end of <body>, this file and then the week's pieces file.
   Interactive pieces register with Deck.piece(id, init); see PATTERN.md. */
(function () {
"use strict";

var root = document.documentElement;
var stage = document.getElementById("stage");
var slides = [].slice.call(document.querySelectorAll(".slide"));
var deckId = root.getAttribute("data-deck") ||
  location.pathname.replace(/^.*\//, "").replace(/\.html?$/, "") || "deck";

/* ------------------------------------------------------------ storage */
var KEY = "me-en-372-open-course";
var FORMAT = "me-en-372-progress";
var VERSION = 1;
var saved = true;            // false when the browser refuses localStorage

function today() { return new Date().toISOString().slice(0, 10); }
function newSeed() {
  try {
    var a = new Uint32Array(1);
    window.crypto.getRandomValues(a);
    return a[0] % 10000;
  } catch (e) { return Math.floor(Math.random() * 10000); }
}
function blank() {
  return { format: FORMAT, version: VERSION, seed: newSeed(), created: today(),
           decks: {}, pieces: {}, prefs: {} };
}
function valid(d) {
  return d && d.format === FORMAT && d.version === VERSION &&
    typeof d.seed === "number" && d.seed >= 0 && d.seed < 10000 && d.seed % 1 === 0 &&
    typeof d.decks === "object" && typeof d.pieces === "object";
}
function readStore() {
  try {
    var raw = window.localStorage.getItem(KEY);
    if (raw) {
      var d = JSON.parse(raw);
      if (valid(d)) { d.prefs = d.prefs || {}; return d; }
    }
  } catch (e) { saved = false; }
  return blank();
}
var store = readStore();
function writeStore() {
  try { window.localStorage.setItem(KEY, JSON.stringify(store)); saved = true; }
  catch (e) { saved = false; }
}
writeStore();

/* ------------------------------------------------------------ views */
var narrow = window.matchMedia ? window.matchMedia("(max-width: 759px), (max-height: 499px)") : null;
function pageView() {
  var pref = store.prefs.view;
  if (pref === "pages") return true;
  if (pref === "slides") return false;
  return !!(narrow && narrow.matches);
}
var pages = false;

/* ------------------------------------------------------------ slide engine */
var si = 0, fi = 0;
// Each click reveals one step. Elements that share a data-step value (a build
// frame and the card that explains it) reveal together; without data-step,
// fragments reveal one at a time in page order.
function steps(n) {
  var fs = [].slice.call(slides[n].querySelectorAll(".frag"));
  if (!fs.some(function (f) { return f.hasAttribute("data-step"); })) return fs.map(function (f) { return [f]; });
  var keys = [], groups = {};
  fs.forEach(function (f) {
    var k = parseInt(f.getAttribute("data-step"), 10);
    if (!groups[k]) { groups[k] = []; keys.push(k); }
    groups[k].push(f);
  });
  keys.sort(function (a, b) { return a - b; });
  return keys.map(function (k) { return groups[k]; });
}
var revealed = slides.map(function () { return 0; });   // page view: steps shown per slide

function fit() {
  if (pages) { stage.style.transform = ""; return; }
  var s = Math.min(innerWidth / 1280, innerHeight / 720);
  stage.style.transform = "translate(-50%,-50%) scale(" + s + ")";
}
function manageVideos() {
  // A video plays from its data-start time once it is on screen: on entering
  // the slide, or, inside a fragment, on the click that reveals it.
  document.querySelectorAll("video").forEach(function (v) {
    var frag = v.closest(".frag");
    var slide = v.closest(".slide");
    var visible = !pages && slide.classList.contains("on") && (!frag || frag.classList.contains("shown"));
    if (!visible) { if (!pages) { v.pause(); v.removeAttribute("data-started"); } return; }
    if (v.hasAttribute("data-end") && !v.hasAttribute("data-end-bound")) {
      v.setAttribute("data-end-bound", "1");
      v.addEventListener("timeupdate", function () { if (v.currentTime >= parseFloat(v.getAttribute("data-end"))) v.pause(); });
    }
    if (v.hasAttribute("data-autoplay") && !v.hasAttribute("data-started")) {
      v.setAttribute("data-started", "1");
      v.currentTime = parseFloat(v.getAttribute("data-start") || "0");
      var request = v.play();
      if (request !== undefined) request.catch(function () { /* Controls remain available when autoplay is blocked. */ });
    }
  });
}
function remember() {
  var ps = piecesHere();
  store.decks[deckId] = {
    slide: si, step: fi, slides: slides.length, updated: today(), at: Date.now(),
    title: document.title, path: location.pathname,
    pieces: ps.length,
    done: ps.filter(function (p) { var s = store.pieces[p.getAttribute("data-piece")]; return s && s.done; }).length
  };
  writeStore();
}
function render() {
  if (pages) {
    slides.forEach(function (s, i) {
      s.classList.add("on");
      steps(i).forEach(function (g, k) { g.forEach(function (f) { f.classList.toggle("shown", k < revealed[i]); }); });
      updateStepButton(i);
    });
    document.getElementById("prog").style.width = "0";
    manageVideos();
    return;
  }
  slides.forEach(function (s, i) { s.classList.toggle("on", i === si); });
  steps(si).forEach(function (g, i) { g.forEach(function (f) { f.classList.toggle("shown", i < fi); }); });
  var done = si + (steps(si).length ? fi / steps(si).length : 1);
  document.getElementById("prog").style.width = (100 * done / slides.length) + "%";
  manageVideos();
  remember();
}
function writeHash() { try { history.replaceState(null, "", "#" + (si + 1) + (fi ? "." + fi : "")); } catch (e) {} }
function next() { if (fi < steps(si).length) { fi++; } else if (si < slides.length - 1) { si++; fi = 0; } render(); writeHash(); }
function prev() { if (fi > 0) { fi--; } else if (si > 0) { si--; fi = steps(si).length; } render(); writeHash(); }
function go(n) {
  si = Math.max(0, Math.min(slides.length - 1, n)); fi = 0;
  if (pages) { slides[si].scrollIntoView(); remember(); writeHash(); return; }
  render(); writeHash();
}
function readHash() {
  var m = /^#(\d+)(?:\.(\d+))?$/.exec(location.hash || "");
  if (!m) return false;
  si = Math.max(0, Math.min(slides.length - 1, parseInt(m[1], 10) - 1));
  fi = m[2] ? Math.min(parseInt(m[2], 10), steps(si).length) : 0;
  return true;
}

/* ------------------------------------------------------------ page view */
function stepLabel(i) {
  var left = steps(i).length - revealed[i];
  var title = slides[i].querySelector("h1,h2");
  var question = title && /^\s*Q:/.test(title.textContent);
  if (question && revealed[i] === 0) return "Show the answer";
  return left > 1 ? "Show the next step (" + left + " left)" : "Show the last step";
}
function updateStepButton(i) {
  var b = slides[i].querySelector(".step-btn");
  if (!b) return;
  var left = steps(i).length - revealed[i];
  b.hidden = left <= 0;
  b.textContent = stepLabel(i);
}
slides.forEach(function (slide, i) {
  if (!steps(i).length) return;
  var b = document.createElement("button");
  b.type = "button"; b.className = "step-btn";
  b.addEventListener("click", function () {
    revealed[i] = Math.min(steps(i).length, revealed[i] + 1);
    render();
  });
  slide.appendChild(b);
});
var watcher = null;
function watchPosition() {
  if (!("IntersectionObserver" in window) || watcher) return;
  watcher = new IntersectionObserver(function (entries) {
    if (!pages) return;
    entries.forEach(function (e) {
      if (e.isIntersecting) { si = slides.indexOf(e.target); fi = 0; remember(); }
    });
  }, { rootMargin: "-40% 0px -55% 0px" });
  slides.forEach(function (s) { watcher.observe(s); });
}
function setView() {
  var want = pageView();
  if (want === pages && root.classList.contains("deck-ready")) return;
  pages = want;
  root.classList.toggle("deck-pages", pages);
  root.classList.toggle("deck-slides", !pages);
  if (!pages) slides.forEach(function (s) { s.classList.remove("on"); });
  fit(); render();
  if (pages) { watchPosition(); if (si > 0) slides[si].scrollIntoView(); }
}

/* ------------------------------------------------------------ keyboard */
function typing(t) {
  return t && (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable ||
    (t.getAttribute && /^(slider|radio|spinbutton)$/.test(t.getAttribute("role") || "")));
}
addEventListener("keydown", function (e) {
  // While the progress panel is open, keys stay in it: Escape closes it, and
  // Tab and Shift+Tab cycle through its controls.
  if (panel && !panel.hidden) {
    if (e.key === "Escape") { e.preventDefault(); closePanel(); }
    else if (e.key === "Tab") { e.preventDefault(); cycleFocus(e.shiftKey ? -1 : 1); }
    return;
  }
  if (typing(e.target)) return;
  if (e.altKey || e.ctrlKey || e.metaKey) return;
  var k = e.key;
  if (k === "p" || k === "P") { openPanel(); return; }
  if (pages) return;
  if (e.target && /^(VIDEO|BUTTON|A|SUMMARY)$/.test(e.target.tagName) && (k === " " || k === "Enter")) return;
  if (k === "ArrowRight" || k === "PageDown" || k === " " || k === "Enter") { e.preventDefault(); next(); }
  else if (k === "ArrowLeft" || k === "PageUp" || k === "Backspace") { e.preventDefault(); prev(); }
  else if (k === "ArrowDown") { e.preventDefault(); go(si + 1); }
  else if (k === "ArrowUp") { e.preventDefault(); go(si - 1); }
  else if (k === "Home") { go(0); } else if (k === "End") { go(slides.length - 1); }
  else if (k === "m" || k === "M") { go(0); }
  else if (k === "a" || k === "A") { fi = steps(si).length; render(); writeHash(); }
  else if (k === "b" || k === "B") { document.getElementById("blank").classList.toggle("on"); }
  else if (k === "f" || k === "F") {
    if (document.fullscreenElement) { document.exitFullscreen(); }
    else if (root.requestFullscreen) { root.requestFullscreen(); }
  }
});
document.getElementById("blank").addEventListener("click", function () { this.classList.remove("on"); });

/* ------------------------------------------------------------ menu, arrows, links */
var jm = document.getElementById("jumpmenu");
if (jm) slides.forEach(function (slide, i) {
  if (i === 0) return;
  var b = document.createElement("button");
  b.type = "button";
  b.textContent = (i + 1) + ". " + slide.getAttribute("data-menu");   // the number the slide shows
  if (slide.querySelector(".piece")) b.classList.add("has-piece");
  b.addEventListener("click", function () { go(i); });
  jm.appendChild(b);
});
slides.forEach(function (slide, i) {
  if (slide.classList.contains("title-slide")) return;
  var nav = document.createElement("div"); nav.className = "nav";
  var back = document.createElement("button"); back.type = "button"; back.textContent = "\u2039"; back.setAttribute("aria-label", "Previous"); back.addEventListener("click", prev);
  var forward = document.createElement("button"); forward.type = "button"; forward.textContent = "\u203a"; forward.setAttribute("aria-label", "Next"); forward.addEventListener("click", next);
  // The slide number sits between the arrows, small and gray, without the
  // click step (the address bar carries 4.1; the reader only needs 4).
  var num = document.createElement("span"); num.className = "num"; num.textContent = String(i + 1);
  nav.appendChild(back); nav.appendChild(num); nav.appendChild(forward); slide.appendChild(nav);
});
// Links open in a new tab, so following one never loses the place in the deck.
document.querySelectorAll("a[href]").forEach(function (a) { a.target = "_blank"; a.rel = "noopener"; });

/* ------------------------------------------------------------ progress panel */
var panel = null, lastFocus = null;
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  if (attrs) Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text) e.textContent = text;
  return e;
}
function piecesHere() { return [].slice.call(document.querySelectorAll(".piece[data-piece]")); }
function summary() {
  var ps = piecesHere();
  var done = ps.filter(function (p) { var s = store.pieces[p.getAttribute("data-piece")]; return s && s.done; }).length;
  var d = store.decks[deckId];
  var where = d ? "You were last on slide " + (d.slide + 1) + " of " + slides.length + "." : "You have not opened this presentation before.";
  return where + " Interactive pieces done here: " + done + " of " + ps.length + ".";
}
function download(name, text) {
  var blob = new Blob([text], { type: "application/json" });
  var a = el("a", { href: URL.createObjectURL(blob), download: name });
  document.body.appendChild(a); a.click();
  setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
}
function buildPanel() {
  panel = el("div", { id: "progress-panel", role: "dialog", "aria-modal": "true", "aria-labelledby": "pp-title" });
  panel.hidden = true;
  var box = el("div", { "class": "pp-box" });
  box.appendChild(el("h2", { id: "pp-title" }, "Your progress"));
  var note = el("p", { "class": "pp-note" });
  box.appendChild(note);
  var sum = el("p", { "class": "pp-sum" });
  box.appendChild(sum);
  var seedRow = el("p", { "class": "pp-seed" });
  box.appendChild(seedRow);
  var row1 = el("div", { "class": "pp-row" });
  var exp = el("button", { type: "button" }, "Export progress to a file");
  var imp = el("button", { type: "button" }, "Import progress from a file");
  var file = el("input", { type: "file", accept: "application/json,.json", "aria-label": "Progress file to import" });
  file.hidden = true;
  row1.appendChild(exp); row1.appendChild(imp); row1.appendChild(file);
  box.appendChild(row1);
  var row2 = el("div", { "class": "pp-row" });
  var view = el("button", { type: "button" });
  var change = el("button", { type: "button" }, "Change problem number");
  var reset = el("button", { type: "button", "class": "pp-danger" }, "Reset all progress");
  row2.appendChild(view); row2.appendChild(change); row2.appendChild(reset);
  box.appendChild(row2);
  var msg = el("p", { "class": "pp-msg", role: "status", "aria-live": "polite" });
  box.appendChild(msg);
  var close = el("button", { type: "button", "class": "pp-close" }, "Close");
  box.appendChild(close);
  panel.appendChild(box);
  document.body.appendChild(panel);

  function refresh() {
    note.textContent = saved
      ? "Saved in this browser only. Nothing is sent anywhere, and there is no account. Export a file to move it to another device."
      : "This browser is not letting the page save anything (private mode or blocked storage), so progress lasts only until the page closes. Export a file to keep it.";
    sum.textContent = summary();
    seedRow.textContent = "Your problem number is " + store.seed + ". It sets the numbers in the practice problems, so the same number gives the same problems on any device.";
    view.textContent = pages ? "Switch to slide view" : "Switch to page view";
  }
  panel.refresh = refresh;
  exp.addEventListener("click", function () {
    download("me-en-372-progress-" + today() + ".json", JSON.stringify(store, null, 1));
    msg.textContent = "Progress exported.";
  });
  imp.addEventListener("click", function () { file.click(); });
  file.addEventListener("change", function () {
    var f = file.files && file.files[0];
    if (!f) return;
    var reader = new FileReader();
    reader.onload = function () {
      var d = null;
      try { d = JSON.parse(String(reader.result)); } catch (e) { d = null; }
      if (!valid(d)) { msg.textContent = "That file is not a progress file from this course, so nothing changed."; return; }
      d.prefs = d.prefs || {};
      store = d; writeStore();
      msg.textContent = "Progress imported. The page reloads to show it.";
      setTimeout(function () { location.reload(); }, 600);
    };
    reader.readAsText(f);
    file.value = "";
  });
  view.addEventListener("click", function () {
    store.prefs.view = pages ? "slides" : "pages"; writeStore(); setView(); refresh();
  });
  change.addEventListener("click", function () {
    var v = window.prompt("Problem number, a whole number from 0 to 9999:", String(store.seed));
    if (v === null) return;
    var n = Number(String(v).trim());
    if (!(n >= 0 && n < 10000 && n % 1 === 0)) { msg.textContent = "The problem number must be a whole number from 0 to 9999."; return; }
    store.seed = n;
    Object.keys(store.pieces).forEach(function (k) { if (store.pieces[k].seeded) delete store.pieces[k]; });
    writeStore();
    msg.textContent = "Problem number changed. The page reloads with the new numbers.";
    setTimeout(function () { location.reload(); }, 600);
  });
  reset.addEventListener("click", function () {
    if (!window.confirm("Reset all progress for this course in this browser? You also get a new problem number in place of " +
      store.seed + ", so the practice problems change. Export your progress first if you may want it back.")) return;
    try { window.localStorage.removeItem(KEY); window.localStorage.removeItem(KEY + "-pages"); } catch (e) {}
    store = blank(); writeStore();
    msg.textContent = "Progress reset. Your new problem number is " + store.seed + ". The page reloads.";
    setTimeout(function () { location.href = location.pathname; }, 600);
  });
  close.addEventListener("click", closePanel);
  panel.addEventListener("click", function (e) { if (e.target === panel) closePanel(); });
}
// opener: the button that opened the panel, which gets the focus back when it
// closes (some browsers do not focus a button on click). Without one, the
// element that had the focus gets it back.
function openPanel(opener) {
  if (!panel) buildPanel();
  lastFocus = opener || document.activeElement;
  panel.refresh();
  panel.hidden = false;
  panel.querySelector("button").focus();
}
function closePanel() {
  if (!panel) return;
  panel.hidden = true;
  if (lastFocus && lastFocus.focus) lastFocus.focus();
  lastFocus = null;
}
// Moves the focus to the panel's next (step 1) or previous (step -1) control,
// wrapping from the last to the first and back.
function cycleFocus(step) {
  var items = [].slice.call(panel.querySelectorAll("button, input, select, textarea, a[href], [tabindex]"))
    .filter(function (n) { return !n.disabled && !n.hidden && n.tabIndex >= 0 && n.getClientRects().length; });
  if (!items.length) return;
  var i = items.indexOf(document.activeElement);
  items[i < 0 ? (step > 0 ? 0 : items.length - 1) : (i + step + items.length) % items.length].focus();
}
// A progress button on the title slide, and one after the last slide in page
// view. Neither floats over the slides, so no text is ever hidden under it.
(function () {
  function tools(cls) {
    var t = el("div", { "class": cls });
    var b = el("button", { type: "button" }, "Your progress");
    b.addEventListener("click", function () { openPanel(b); });
    t.appendChild(b);
    return t;
  }
  var title = slides[0], last = slides[slides.length - 1];
  if (title) title.appendChild(tools("deck-tools"));
  if (last && last.parentNode) last.parentNode.insertBefore(tools("deck-tools deck-end"), last.nextSibling);
})();

/* ------------------------------------------------------------ interactive pieces */
function hashId(s) { var h = 0; for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) % 10000; return h; }
function parseNumber(text) {
  // Accepts "1.65", "1,650", "1,65", "-45", "45 N m", "2.44e-9". Returns NaN when no number is found.
  var t = String(text || "").replace(/\u2212/g, "-").replace(/\s+/g, "");
  var m = /(-?[0-9][0-9.,]*|-?\.[0-9]+)([eE][-+]?[0-9]+)?/.exec(t);
  if (!m) return NaN;
  var s = m[1];
  if (s.indexOf(".") < 0 && /,\d{3}(?!\d)/.test(s) && !/,\d{1,2}$/.test(s)) s = s.replace(/,/g, "");
  else if (s.indexOf(".") < 0) s = s.replace(",", ".");
  else s = s.replace(/,/g, "");
  return parseFloat(s + (m[2] || ""));
}
function near(a, b, rel) { return Math.abs(a - b) <= rel * Math.max(Math.abs(a), Math.abs(b), 1e-12); }
/* Classify an answer against the right value and a list of known mistakes,
   each {value, hint}. Returns {ok, hint}. */
function classify(answer, right, mistakes, opts) {
  opts = opts || {};
  var tol = opts.tol || 0.01, close = opts.close || 0.05;
  if (!isFinite(answer)) return { ok: false, hint: "Enter a number." };
  if (near(answer, right, tol)) return { ok: true, hint: "" };
  for (var i = 0; i < mistakes.length; i++) {
    if (near(answer, mistakes[i].value, tol)) return { ok: false, hint: mistakes[i].hint, kind: mistakes[i].kind };
  }
  if (near(answer, -right, tol)) return { ok: false, hint: opts.sign || "The size is right and the sign is not. Check the sign convention.", kind: "sign" };
  if (near(answer, right * 1000, tol) || near(answer, right / 1000, tol))
    return { ok: false, hint: opts.units || "Off by a factor of 1000: check the units asked for.", kind: "units" };
  if (near(answer, right, close)) return { ok: false, hint: "Close. Carry more digits through the intermediate steps.", kind: "close" };
  return { ok: false, hint: opts.generic || "Not yet. Redo the free body and check each step.", kind: "other" };
}
var registry = {};
function makeApi(el, id) {
  var state = store.pieces[id] || (store.pieces[id] = {});
  var live = el.querySelector("[aria-live]");
  return {
    id: id,
    el: el,
    state: state,
    save: function () { state.updated = today(); writeStore(); },
    done: function () { state.done = true; state.updated = today(); el.classList.add("piece-done"); remember(); },
    // Each seeded piece draws problem numbers 0 to 9999 from the student's
    // saved number; "round" moves on to another problem.
    problem: function () { state.seeded = true; return (store.seed + 1009 * hashId(id) + 7919 * (state.round || 0)) % 10000; },
    nextProblem: function () { state.round = (state.round || 0) + 1; state.seeded = true; },
    // A named container inside the piece (data-slot="figure", "controls"), so
    // one piece can fill both columns of a slide.
    slot: function (name) { return el.querySelector('[data-slot="' + name + '"]') || el.querySelector(".piece-live") || el; },
    say: function (text) { if (live) live.textContent = text; },
    pages: function () { return pages; }
  };
}
function initPiece(el) {
  var id = el.getAttribute("data-piece");
  if (!registry[id] || el.classList.contains("live")) return;
  try {
    registry[id](makeApi(el, id));
    el.classList.add("live");
    if (store.pieces[id] && store.pieces[id].done) el.classList.add("piece-done");
  } catch (err) {
    // The static version of the piece stays visible.
    if (window.console) console.error("Interactive piece " + id + " failed:", err);
  }
}
// Keys typed into a piece's controls belong to the control, not to the deck.
piecesHere().forEach(function (p) {
  p.addEventListener("keydown", function (e) {
    if (typing(e.target) || (e.target.closest && e.target.closest("[data-keys]"))) e.stopPropagation();
  });
});

window.Deck = {
  piece: function (id, init) {
    registry[id] = init;
    document.querySelectorAll('.piece[data-piece="' + id + '"]').forEach(initPiece);
  },
  parseNumber: parseNumber,
  classify: classify,
  near: near,
  seed: function () { return store.seed; },
  saved: function () { return saved; },
  go: go
};

/* ------------------------------------------------------------ start */
if (narrow && narrow.addEventListener) narrow.addEventListener("change", setView);
else if (narrow && narrow.addListener) narrow.addListener(setView);
addEventListener("resize", fit);
var fromHash = readHash();
var resumed = false;
if (!fromHash && store.decks[deckId] && store.decks[deckId].slide > 0) {
  si = Math.min(slides.length - 1, store.decks[deckId].slide);
  fi = 0; resumed = true;
}
setView();
if (!pages) writeHash();
addEventListener("hashchange", function () { if (readHash()) { if (pages) slides[si].scrollIntoView(); else render(); } });
if (resumed) {
  var toast = el("div", { "class": "deck-toast", role: "status" });
  toast.appendChild(document.createTextNode("Picked up at slide " + (si + 1) + ", where you left off. "));
  var startBtn = el("button", { type: "button" }, "Go to the start");
  startBtn.addEventListener("click", function () { go(0); toast.remove(); });
  toast.appendChild(startBtn);
  document.body.appendChild(toast);
  setTimeout(function () { if (toast.parentNode) toast.classList.add("fade"); }, 6000);
  setTimeout(function () { if (toast.parentNode) toast.remove(); }, 7000);
}
root.classList.add("deck-ready");
window.deckReady = true;
})();
