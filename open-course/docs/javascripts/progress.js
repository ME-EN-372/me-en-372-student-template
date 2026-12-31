// Course pages: where the student left off, read from the progress the
// presentations save in this browser (assets/deck/deck.js). Nothing is sent
// anywhere. Shows a "pick up where you left off" line at the top of the page
// and, beside each link to a presentation, the slide reached and the
// interactive pieces done. Without saved progress it does nothing.
(function () {
  "use strict";
  var KEY = "me-en-372-open-course";
  function read() {
    try { var d = JSON.parse(localStorage.getItem(KEY) || "null"); return d && d.decks ? d : null; }
    catch (e) { return null; }
  }
  function decorate() {
    var d = read();
    if (!d) return;
    var decks = Object.keys(d.decks).map(function (k) { return d.decks[k]; }).filter(function (x) { return x.path; });
    if (!decks.length) return;
    var content = document.querySelector(".md-content__inner");
    if (!content || content.querySelector(".resume-note")) return;
    decks.sort(function (a, b) { return (b.at || 0) - (a.at || 0); });
    var last = decks[0];
    // A Material admonition, so it takes the theme's style.
    var note = document.createElement("div");
    note.className = "admonition tip resume-note";
    var title = document.createElement("p");
    title.className = "admonition-title";
    title.textContent = "Pick up where you left off";
    var body = document.createElement("p");
    var a = document.createElement("a");
    a.href = last.path;
    a.textContent = (last.title || "your last presentation") + ", slide " + (last.slide + 1) + (last.slides ? " of " + last.slides : "");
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
