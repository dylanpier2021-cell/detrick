/* Diedrich Epoxy Flooring — main.js (vanilla, loaded with defer)
   1. Header: mobile menu, services dropdown, scrolled shadow
   2. Scroll reveal (IntersectionObserver; skipped for reduced motion)
   3. Mobile action bar hides while the quote form is on screen
   4. Quote form (A2P template): validation, ad-click attribution, POST, redirect to /thank-you
   5. Analytics + GoHighLevel chat: loaded after first interaction (keeps PageSpeed clean)
   6. Thank-you page: fires the "Lead" conversion once per submission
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

  /* 4. Quote form ------------------------------------------------------ */
  // Remember where the visitor came from (ads, Google Business Profile, etc.) for the lead record.
  var ATTR_KEYS = ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid", "fbclid", "msclkid"];
  try {
    var qs = new URLSearchParams(location.search);
    ATTR_KEYS.forEach(function (k) { if (qs.get(k)) sessionStorage.setItem("de_" + k, qs.get(k)); });
    if (!sessionStorage.getItem("de_landing")) sessionStorage.setItem("de_landing", location.pathname);
    if (!sessionStorage.getItem("de_referrer") && doc.referrer) sessionStorage.setItem("de_referrer", doc.referrer);
  } catch (e) { /* storage blocked: attribution is optional */ }

  function digits(v) { return (v || "").replace(/\D/g, ""); }

  doc.querySelectorAll("form.quote").forEach(function (form) {
    var errBox = form.querySelector(".form-error");
    var btn = form.querySelector('button[type="submit"]');
    var phoneInput = form.querySelector('input[name="phone"]');

    if (phoneInput) {
      phoneInput.addEventListener("input", function () {
        var d = digits(phoneInput.value).replace(/^1/, "").slice(0, 10);
        if (d.length > 6) phoneInput.value = "(" + d.slice(0, 3) + ") " + d.slice(3, 6) + "-" + d.slice(6);
        else if (d.length > 3) phoneInput.value = "(" + d.slice(0, 3) + ") " + d.slice(3);
        else phoneInput.value = d;
      });
    }

    function showError(msg, field) {
      errBox.textContent = msg;
      errBox.classList.add("is-on");
      if (field) { field.setAttribute("aria-invalid", "true"); field.focus(); }
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      errBox.classList.remove("is-on");
      form.querySelectorAll("[aria-invalid]").forEach(function (f) { f.removeAttribute("aria-invalid"); });

      var data = new FormData(form);
      if (data.get("company")) return; // honeypot: bots fill hidden fields
      var first = (data.get("first_name") || "").trim();
      var last = (data.get("last_name") || "").trim();
      var email = (data.get("email") || "").trim();
      var phone = digits(data.get("phone")).replace(/^1/, "");
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return showError("Please enter your email so we can reach you.", form.elements.email);
      if (phone && phone.length !== 10) return showError("Please enter a 10-digit phone number, or leave it blank.", form.elements.phone);
      var smsOk = !!data.get("sms_consent");
      var mktOk = !!data.get("marketing_consent");

      var payload = {
        first_name: first,
        last_name: last,
        name: (first + " " + last).trim(),
        email: email,
        phone: phone,
        city: form.getAttribute("data-city") || "",
        sms_consent: smsOk ? "yes" : "no",
        marketing_consent: mktOk ? "yes" : "no",
        consent_text: smsOk ? "I Consent to Receive SMS Notifications, Alerts from Diedrich Epoxy Flooring. Message frequency varies. Message & data rates may apply. Text HELP for assistance. You can reply STOP to unsubscribe at any time." : "",
        page: location.pathname,
        submitted_at: new Date().toISOString()
      };
      try {
        ATTR_KEYS.concat(["landing", "referrer"]).forEach(function (k) {
          var v = sessionStorage.getItem("de_" + k); if (v) payload[k] = v;
        });
      } catch (err) { /* ignore */ }

      var endpoint = form.getAttribute("data-endpoint") || "";
      if (!endpoint || endpoint.indexOf("REPLACE_") === 0) {
        return showError("Online estimates aren't connected yet. Please call " + form.getAttribute("data-phone") + " and we'll set up a time.");
      }

      btn.disabled = true;
      var label = btn.textContent;
      btn.textContent = "Sending…";
      // json: JSON body, needs CORS on the endpoint. form: urlencoded, needs CORS.
      // no-cors: urlencoded "simple" POST for webhooks that send no CORS headers
      // (the response can't be read, so a sent request counts as success).
      var enc = form.getAttribute("data-encoding") || "json";
      var opts = enc === "json"
        ? { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(payload) }
        : { method: "POST", body: new URLSearchParams(payload) };
      if (enc === "no-cors") opts.mode = "no-cors";
      fetch(endpoint, opts).then(function (res) {
        if (enc !== "no-cors" && !res.ok) throw new Error("HTTP " + res.status);
        try { sessionStorage.setItem("de_lead", JSON.stringify({ project: "estimate", city: payload.city })); } catch (err) { /* ignore */ }
        location.href = "/thank-you";
      }).catch(function () {
        btn.disabled = false;
        btn.textContent = label;
        showError("That didn't go through. Please try again, or call " + form.getAttribute("data-phone") + ".");
      });
    });
  });

  /* 5. Analytics (only if IDs are set on <body>) ------------------------ */
  var GA4 = body.getAttribute("data-ga4") || "";
  var PIXEL = body.getAttribute("data-pixel") || "";
  var isThanks = body.getAttribute("data-page") === "thank-you";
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

  if (isThanks) {
    /* 6. Lead conversion: fire once, only after a real submission */
    var lead = null;
    try { lead = sessionStorage.getItem("de_lead"); } catch (e) { /* ignore */ }
    loadTags(function () {
      if (!lead) return;
      var info = {}; try { info = JSON.parse(lead); } catch (e) { /* ignore */ }
      window.dataLayer.push({ event: "lead", lead_project: info.project, lead_size: info.size, lead_city: info.city });
      if (window.gtag) window.gtag("event", "generate_lead", { project: info.project, size: info.size, city: info.city });
      if (window.fbq) window.fbq("track", "Lead", { content_category: info.project });
      try { sessionStorage.removeItem("de_lead"); } catch (e) { /* ignore */ }
    });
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
  if ((!isThanks && (GA4 || PIXEL)) || CHAT) {
    var kick = function () {
      KICK_EVENTS.forEach(function (ev) { window.removeEventListener(ev, kick); });
      if (!isThanks) loadTags();
      loadChat();
    };
    KICK_EVENTS.forEach(function (ev) { window.addEventListener(ev, kick, { passive: true, once: true }); });
  }

  /* Explicit "chat with us" buttons open the GoHighLevel chat */
  doc.addEventListener("click", function (e) {
    var el = e.target.closest && e.target.closest("[data-chat-open]");
    if (!el || !CHAT) return;
    e.preventDefault();
    loadChat();
    var tries = 0;
    (function attempt() {
      var lc = window.leadConnector && window.leadConnector.chatWidget;
      if (lc && typeof lc.openWidget === "function") return lc.openWidget();
      if (++tries < 40) setTimeout(attempt, 150);
    })();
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
