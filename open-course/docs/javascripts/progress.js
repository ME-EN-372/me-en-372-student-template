// Course pages: where the student left off. Reads the progress the
// presentations save in this browser (assets/deck/deck.js) and keeps a short
// list of the course pages last opened here (key PAGES below). Nothing is
// sent anywhere. Shows a "pick up where you left off" line at the top of the
// page, pointing to the most recent presentation or page other than this one,
// and, beside each link to a presentation, the slide reached and the
// interactive pieces done. With nothing saved it shows nothing.
(function () {
  "use strict";
  var KEY = "me-en-372-open-course";
  var PAGES = "me-en-372-open-course-pages";
  function readJSON(key) {
    try { return JSON.parse(localStorage.getItem(key) || "null"); } catch (e) { return null; }
  }
  function readDecks() {
    var d = readJSON(KEY);
    if (!d || !d.decks) return [];
    return Object.keys(d.decks).map(function (k) { return d.decks[k]; }).filter(function (x) { return x.path; });
  }
  // The pages a student works through: weeks, labs, the project and the
  // exams. The home page and the instructors' pages are not kept.
  function worthKeeping(path) {
    return /\/(weeks|labs|project|assessments|activities)\//.test(path);
  }
  function rememberPage(content) {
    var path = location.pathname;
    if (!worthKeeping(path)) return;
    var h1 = content.querySelector("h1");
    // The heading without its permalink sign.
    var title = h1 ? h1.textContent.replace(/\u00b6/g, "").replace(/\s+/g, " ").trim() : document.title;
    var p = readJSON(PAGES);
    var recent = p && Array.isArray(p.recent) ? p.recent : [];
    recent = recent.filter(function (x) { return x && x.path !== path; });
    recent.unshift({ path: path, title: title, at: Date.now() });
    try { localStorage.setItem(PAGES, JSON.stringify({ recent: recent.slice(0, 5) })); } catch (e) {}
  }
  function lastPageOtherThanThis() {
    var p = readJSON(PAGES);
    var recent = p && Array.isArray(p.recent) ? p.recent : [];
    for (var i = 0; i < recent.length; i++) {
      if (recent[i] && recent[i].path && recent[i].path !== location.pathname) return recent[i];
    }
    return null;
  }
  function decorate() {
    var content = document.querySelector(".md-content__inner");
    if (!content) return;
    var decks = readDecks();
    var page = lastPageOtherThanThis();
    rememberPage(content);
    if ((!decks.length && !page) || content.querySelector(".resume-note")) return;
    decks.sort(function (a, b) { return (b.at || 0) - (a.at || 0); });
    var deck = decks[0];
    var a = document.createElement("a");
    if (deck && (!page || (deck.at || 0) >= (page.at || 0))) {
      a.href = deck.path;
      a.textContent = (deck.title || "your last presentation") + ", slide " + (deck.slide + 1) + (deck.slides ? " of " + deck.slides : "");
    } else {
      a.href = page.path;
      a.textContent = page.title || "the last page you opened";
    }
    // A Material admonition, so it takes the theme's style.
    var note = document.createElement("div");
    note.className = "admonition tip resume-note";
    var title = document.createElement("p");
    title.className = "admonition-title";
    title.textContent = "Pick up where you left off";
    var body = document.createElement("p");
    body.appendChild(a);
    body.appendChild(document.createTextNode(". Saved in this browser only. The progress panel in any presentation exports, imports or resets it."));
    note.appendChild(title);
    note.appendChild(body);
    var h1 = content.querySelector("h1");
    if (h1 && h1.nextSibling) h1.parentNode.insertBefore(note, h1.nextSibling); else content.insertBefore(note, content.firstChild);
    // Badges beside links to presentations this student has opened.
    content.querySelectorAll("a[href$='.html']").forEach(function (link) {
      if (link.closest(".resume-note")) return;
      var path;
      try { path = new URL(link.getAttribute("href"), location.href).pathname; } catch (e) { return; }
      decks.forEach(function (x) {
        if (x.path !== path || link.nextSibling && link.nextSibling.className === "resume-badge") return;
        var b = document.createElement("span");
        b.className = "resume-badge";
        b.style.color = "#687187";
        b.style.fontSize = "0.85em";
        b.textContent = " (slide " + (x.slide + 1) + (x.slides ? " of " + x.slides : "") +
          (x.pieces ? ", " + x.done + " of " + x.pieces + " interactive pieces done" : "") + ")";
        link.parentNode.insertBefore(b, link.nextSibling);
      });
    });
  }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(decorate);
  else document.addEventListener("DOMContentLoaded", decorate);
})();
