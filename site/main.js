/* Diedrich Epoxy Flooring — main.js (vanilla, loaded with defer)
   1. Header: mobile menu, services dropdown, scrolled shadow
   2. Scroll reveal (IntersectionObserver; skipped for reduced motion)
   3. Mobile action bar hides while the estimate card is on screen
   4. (No forms: the GoHighLevel chat widget is the only lead capture / SMS opt-in)
   5. Analytics + GoHighLevel chat: loaded after first interaction (keeps PageSpeed clean)
   6. Estimate buttons open the chat
   7. Gallery lightbox */
(function () {
  "use strict";
  var doc = document, body = doc.body;
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* 1. Header -------------------------------------------------------- */
  var menuBtn = doc.querySelector(".menu-btn");
  var nav = doc.getElementById("site-nav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = menuBtn.getAttribute("aria-expanded") === "true";
      menuBtn.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("is-open", !open);
    });
  }
  doc.querySelectorAll(".nav__toggle").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var item = btn.closest(".nav__item");
      var open = item.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", String(open));
    });
  });
  doc.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    doc.querySelectorAll(".nav__item.is-open").forEach(function (i) {
      i.classList.remove("is-open");
      var b = i.querySelector(".nav__toggle"); if (b) b.setAttribute("aria-expanded", "false");
    });
    if (menuBtn && nav && nav.classList.contains("is-open")) {
      nav.classList.remove("is-open");
      menuBtn.setAttribute("aria-expanded", "false");
      menuBtn.focus();
    }
  });
  var header = doc.querySelector(".header");
  if (header) {
    var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 8); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* 2. Scroll reveal ------------------------------------------------- */
  var revealEls = doc.querySelectorAll("[data-reveal]");
  if (!("IntersectionObserver" in window) || reduceMotion) {
    revealEls.forEach(function (el) { el.classList.add("is-in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("is-in"); io.unobserve(entry.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  }

  /* 3. Action bar ----------------------------------------------------- */
  var bar = doc.querySelector(".actionbar");
  var quoteBox = doc.getElementById("quote");
  if (bar && quoteBox && "IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      bar.classList.toggle("is-hidden", entries[0].isIntersecting);
    }, { threshold: 0.25 }).observe(quoteBox);
  }

  /* 4. No forms on this site. The GoHighLevel chat widget is the only way to send contact
        details or opt in to texts (A2P 10DLC). Estimate buttons open the chat (see below). */

  /* 5. Analytics (only if IDs are set on <body>) ------------------------ */
  var GA4 = body.getAttribute("data-ga4") || "";
  var PIXEL = body.getAttribute("data-pixel") || "";
  var tagsLoaded = false;

  function loadTags(cb) {
    if (tagsLoaded) { if (cb) cb(); return; }
    tagsLoaded = true;
    window.dataLayer = window.dataLayer || [];
    if (GA4) {
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
      window.gtag("config", GA4);
      var g = doc.createElement("script"); g.async = true;
      g.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(GA4);
      doc.head.appendChild(g);
    }
    if (PIXEL) {
      /* Standard Meta Pixel bootstrap */
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, doc, "script", "https://connect.facebook.net/en_US/fbevents.js");
      window.fbq("init", PIXEL);
      window.fbq("track", "PageView");
    }
    if (cb) cb();
  }

  /* GoHighLevel chat widget: same idea, loads on first interaction */
  var CHAT = body.getAttribute("data-chat") || "";
  var chatLoaded = false;
  function loadChat() {
    if (!CHAT || chatLoaded) return;
    chatLoaded = true;
    body.classList.add("has-chat");
    var c = doc.createElement("script");
    c.async = true;
    c.src = "https://widgets.leadconnectorhq.com/loader.js";
    c.setAttribute("data-resources-url", "https://widgets.leadconnectorhq.com/chat-widget/loader.js");
    c.setAttribute("data-widget-id", CHAT);
    body.appendChild(c);
    liftChat();
  }

  // On phones the chat bubble would sit on top of the Call / Free Estimate bar. The widget
  // draws inside its own shadow DOM, so page CSS can't reach it: add a style there once it
  // appears. If GoHighLevel renames these classes, the bubble just falls back to its default spot.
  function liftChat() {
    var tries = 0;
    var timer = setInterval(function () {
      var host = doc.querySelector("chat-widget");
      var root = host && host.shadowRoot;
      if (root && root.querySelector(".lc_text-widget--bubble")) {
        clearInterval(timer);
        var st = doc.createElement("style");
        st.textContent = "@media (max-width: 959px) { .lc_text-widget, .lc_text-widget--bubble " +
          "{ bottom: calc(86px + env(safe-area-inset-bottom)) !important; } }";
        root.appendChild(st);
      } else if (++tries > 60) {
        clearInterval(timer);
      }
    }, 500);
  }

  var KICK_EVENTS = ["scroll", "pointerdown", "keydown", "touchstart", "mousemove"];
  if (GA4 || PIXEL || CHAT) {
    var kick = function () {
      KICK_EVENTS.forEach(function (ev) { window.removeEventListener(ev, kick); });
      loadTags();
      loadChat();
    };
    KICK_EVENTS.forEach(function (ev) { window.addEventListener(ev, kick, { passive: true, once: true }); });
  }

  /* 6. Estimate buttons open the chat ---------------------------------- */
  // Any [data-chat-open] element, and every button-styled link to #quote or /request-quote.
  // If the widget can't load (blocked, offline), the link still goes to the estimate card,
  // which has the phone number.
  function openChat() {
    loadTags();
    loadChat();
    var tries = 0;
    (function attempt() {
      var lc = window.leadConnector && window.leadConnector.chatWidget;
      if (lc && typeof lc.openWidget === "function") {
        lc.openWidget();
        if (window.fbq) window.fbq("track", "Contact", { content_name: "chat_open" });
        if (window.gtag) window.gtag("event", "chat_open", { page: location.pathname });
        return;
      }
      if (++tries < 40) setTimeout(attempt, 150);
    })();
  }
  doc.addEventListener("click", function (e) {
    var el = e.target.closest && e.target.closest('[data-chat-open], a.btn[href="#quote"], a.btn[href="/request-quote"]');
    if (!el || !CHAT) return;
    e.preventDefault();
    openChat();
  });

  /* 7. Gallery lightbox ---------------------------------------------- */
  var box = doc.getElementById("lightbox");
  if (box && typeof box.showModal === "function") {
    var boxImg = box.querySelector("img"), boxCap = box.querySelector("p");
    doc.querySelectorAll("[data-full]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var img = btn.querySelector("img");
        boxImg.src = btn.getAttribute("data-full");
        boxImg.alt = img ? img.alt : "";
        boxCap.textContent = img ? img.alt : "";
        box.showModal();
      });
    });
    box.querySelector(".lightbox__close").addEventListener("click", function () { box.close(); });
    box.addEventListener("click", function (e) { if (e.target === box) box.close(); });
  }
})();
