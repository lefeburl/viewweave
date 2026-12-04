/* Language selector + page rendering for ViewWeave legal pages. Default: English. */
(function () {
  const STORAGE_KEY = "vw_legal_lang";
  const DEFAULT_LANG = "en";
  const DEFAULT_STORE = "apple";

  function pageKind() {
    const path = location.pathname.replace(/\\/g, "/");
    if (/\/guide(\/index\.html)?$/i.test(path) || /\/guide\/$/i.test(path)) {
      return "guide";
    }
    const leaf = (path.split("/").pop() || "index.html").toLowerCase();
    if (leaf.startsWith("mode-mosaic")) return "mode-mosaic";
    if (leaf.startsWith("mode-session")) return "mode-session";
    if (leaf.startsWith("mode-cuts")) return "mode-cuts";
    if (leaf.startsWith("icons-capture")) return "icons-capture";
    if (leaf.startsWith("icons-edit")) return "icons-edit";
    if (leaf.startsWith("library")) return "library";
    if (leaf.startsWith("wifi-android")) return "wifi-android";
    if (leaf.startsWith("wifi-iphone")) return "wifi-iphone";
    if (leaf.startsWith("privacy")) return "privacy";
    if (leaf.startsWith("support")) return "support";
    if (leaf.startsWith("guide")) return "guide";
    return "index";
  }

  function inGuideDir() {
    const path = location.pathname.replace(/\\/g, "/");
    return /\/guide\//i.test(path) || pageKind() === "guide";
  }

  function availableIds() {
    return (window.VW_LEGAL_LOCALES || []).map((l) => l.id);
  }

  function resolveLang() {
    const params = new URLSearchParams(location.search);
    const fromQuery = params.get("lang");
    const ids = availableIds();
    if (fromQuery && ids.includes(fromQuery)) return fromQuery;
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored && ids.includes(stored)) return stored;
    } catch (_) {}
    return DEFAULT_LANG;
  }

  function resolveStore() {
    const params = new URLSearchParams(location.search);
    const fromQuery = (params.get("store") || "").toLowerCase();
    if (fromQuery === "play" || fromQuery === "google") return "play";
    if (fromQuery === "apple" || fromQuery === "asc") return "apple";
    const ref = (document.referrer || "").toLowerCase();
    if (ref.includes("play.google.com")) return "play";
    if (ref.includes("apps.apple.com") || ref.includes("appstoreconnect.apple.com")) {
      return "apple";
    }
    return DEFAULT_STORE;
  }

  function setLang(lang) {
    const ids = availableIds();
    const next = ids.includes(lang) ? lang : DEFAULT_LANG;
    try {
      localStorage.setItem(STORAGE_KEY, next);
    } catch (_) {}
    const url = new URL(location.href);
    if (next === DEFAULT_LANG) url.searchParams.delete("lang");
    else url.searchParams.set("lang", next);
    history.replaceState(null, "", url);
    apply(next);
  }

  function t(lang) {
    const all = window.VW_LEGAL_I18N || {};
    return all[lang] || all[DEFAULT_LANG] || {};
  }

  function guidePack(lang) {
    const all = window.VW_GUIDE_I18N || {};
    return all[lang] || all[DEFAULT_LANG] || {};
  }

  function fillLangSelect(lang) {
    const sel = document.getElementById("lang-select");
    if (!sel) return;
    const locales = window.VW_LEGAL_LOCALES || [];
    sel.innerHTML = "";
    for (const loc of locales) {
      const opt = document.createElement("option");
      opt.value = loc.id;
      opt.textContent = loc.label;
      if (loc.id === lang) opt.selected = true;
      sel.appendChild(opt);
    }
    sel.onchange = () => setLang(sel.value);
  }

  function setHtml(id, html) {
    const el = document.getElementById(id);
    if (el) el.innerHTML = html == null ? "" : html;
  }

  function setText(id, text) {
    const el = document.getElementById(id);
    if (el) el.textContent = text == null ? "" : text;
  }

  function withLang(href, lang) {
    if (!href) return href;
    const pathOnly = href.split("?")[0].split("#")[0];
    const hashIdx = href.indexOf("#");
    const hash = hashIdx >= 0 ? href.slice(hashIdx) : "";
    if (lang === DEFAULT_LANG) return pathOnly + hash;
    return pathOnly + "?lang=" + encodeURIComponent(lang) + hash;
  }

  function withLangAndStore(href, lang, store) {
    const pathOnly = href.split("?")[0].split("#")[0];
    const hashIdx = href.indexOf("#");
    const hash = hashIdx >= 0 ? href.slice(hashIdx) : "";
    const params = new URLSearchParams();
    if (lang !== DEFAULT_LANG) params.set("lang", lang);
    if (store === "play") params.set("store", "play");
    const q = params.toString();
    return q ? pathOnly + "?" + q + hash : pathOnly + hash;
  }

  function rewriteNavLinks(lang, store) {
    document.querySelectorAll("a[href]").forEach((a) => {
      const raw = a.getAttribute("href");
      if (!raw || raw.startsWith("mailto:") || raw.startsWith("http")) return;
      const pathOnly = raw.split("?")[0].split("#")[0];
      if (
        !/(^|\/)(index|privacy|support|wifi-android|wifi-iphone|icons-capture|icons-edit|mode-mosaic|mode-session|mode-cuts|library)\.html$/.test(pathOnly) &&
        !/(^|\/)guide\/index\.html$/.test(pathOnly)
      ) {
        return;
      }
      a.setAttribute("href", withLangAndStore(pathOnly, lang, store));
    });
  }

  const HEADER_LOCALES = {
    en: "en",
    de: "de",
    el: "el",
    es: "es",
    fr: "fr",
    it: "it",
    ja: "ja",
    ko: "ko",
    nl: "nl",
    pl: "pl",
    pt: "pt",
    pt_BR: "pt_BR",
    tr: "tr",
    zh: "zh",
    // Fallbacks when no dedicated store header asset exists
    th: "en",
    zh_TW: "zh",
  };

  function headerAssetLang(lang) {
    return HEADER_LOCALES[lang] || "en";
  }

  function applyStoreBanner(lang, store) {
    const img = document.getElementById("store-banner-img");
    if (!img) return;
    let next = "";
    if (store === "play") {
      // Reuse Play feature graphic as legal-page banner.
      next = inGuideDir()
          ? "../../guide/assets/store_screenshots/play_feature_1024x500.jpg"
          : "../guide/assets/store_screenshots/play_feature_1024x500.jpg";
    } else {
      const code = headerAssetLang(lang);
      const file = "asc_header_" + code + "_3840x1646.jpg";
      const base = inGuideDir() ? "../headers/" : "headers/";
      next = base + file;
    }
    if (img.getAttribute("src") !== next) img.setAttribute("src", next);
  }

  function applyChrome(pack, lang, guide) {
    const ui = pack.ui || {};
    const kind = pageKind();
    const modeKind = kind.indexOf("mode-") === 0 ? kind.slice(5) : "";
    const modePack = modeKind && window.VW_MODE_I18N
      ? ((window.VW_MODE_I18N[lang] || window.VW_MODE_I18N.en || {})[modeKind] || null)
      : null;
    const iconKind = kind === "icons-capture" ? "capture" : kind === "icons-edit" ? "edit" : "";
    const iconPack = iconKind && window.VW_ICON_I18N
      ? (window.VW_ICON_I18N[lang] || window.VW_ICON_I18N.en || {})[iconKind]
      : null;
    const wifiKind = kind === "wifi-android" || kind === "wifi-iphone" ? kind.slice(5) : "";
    const wifiPack = wifiKind && window.VW_WIFI_I18N
      ? (window.VW_WIFI_I18N[lang] || window.VW_WIFI_I18N.en || {})[wifiKind]
      : null;
    const libraryPack =
      kind === "library" && window.VW_LIBRARY_I18N
        ? (window.VW_LIBRARY_I18N[lang] || window.VW_LIBRARY_I18N.en || {})
        : null;
    if (modePack && modePack.h1) {
      document.title = "ViewWeave — " + modePack.h1;
    } else if (iconPack && iconPack.h1) {
      document.title = "ViewWeave — " + iconPack.h1;
    } else if (wifiPack && wifiPack.h1) {
      document.title = "ViewWeave — " + wifiPack.h1;
    } else if (libraryPack && libraryPack.h1) {
      document.title = "ViewWeave — " + libraryPack.h1;
    } else if (kind === "guide" && guide && guide.h1) {
      document.title = "ViewWeave — " + guide.h1;
    } else if (kind === "privacy" && pack.privacy && pack.privacy.h1) {
      document.title = "ViewWeave — " + pack.privacy.h1;
    } else if (kind === "support" && pack.support && pack.support.h1) {
      document.title = "ViewWeave — " + pack.support.h1;
    } else if (ui.index_h1) {
      document.title = "ViewWeave — " + ui.index_h1;
    }

    applyStoreBanner(lang, resolveStore());

    setText("lang-label", ui.lang_label || "Language");
    setText("nav-home", ui.nav_home || "Home");
    setText("nav-support", ui.nav_support || "Support");
    setText("nav-privacy", ui.nav_privacy || "Privacy Policy");
    setText("nav-guide", ui.nav_guide || "Guide");
    setText("footer-copy", ui.footer_copy || "© 2026 ViewWeave");
    setText("footer-support", ui.nav_support || "Support");
    setText("footer-privacy", ui.nav_privacy || "Privacy Policy");
    setText("footer-guide", ui.nav_guide || "Guide");
    setText("index-guide-strong", ui.index_guide_strong || "Guide:");

    rewriteNavLinks(lang, resolveStore());
  }

  function applyIndex(pack) {
    const ui = pack.ui || {};
    const idx = pack.index || {};
    setText("page-tag", idx.tag || "");
    setText("index-h1", ui.index_h1 || "");
    setText("index-lead", ui.index_lead || "");
    setText("index-support-strong", ui.index_support_strong || "Support:");
    setText("index-privacy-strong", ui.index_privacy_strong || "Privacy:");
    setText("index-guide-strong", ui.index_guide_strong || "Guide:");
  }

  function applyPrivacy(pack) {
    const p = pack.privacy || {};
    setText("page-tag", p.tag || "");
    setText("privacy-h1", p.h1 || "");
    setText("privacy-effective", p.effective || "");
    setHtml("privacy-intro", p.intro);
    setText("privacy-h2-1", p.h2_1 || "");
    setHtml("privacy-p-1", p.p_1);
    setText("privacy-h2-2", p.h2_2 || "");
    setHtml("privacy-li-2a", p.li_2a);
    setHtml("privacy-li-2b", p.li_2b);
    setHtml("privacy-li-2c", p.li_2c);
    setText("privacy-p-2", p.p_2 || "");
    setText("privacy-h2-3", p.h2_3 || "");
    setHtml("privacy-p-3", p.p_3);
    setText("privacy-h2-4", p.h2_4 || "");
    setHtml("privacy-p-4", p.p_4);
    setText("privacy-h2-5", p.h2_5 || "");
    setHtml("privacy-li-5a", p.li_5a);
    setHtml("privacy-li-5b", p.li_5b);
    setHtml("privacy-li-5c", p.li_5c);
    setHtml("privacy-li-5d", p.li_5d);
    setText("privacy-h2-6", p.h2_6 || "");
    setText("privacy-p-6", p.p_6 || "");
    setText("privacy-h2-7", p.h2_7 || "");
    setHtml("privacy-li-7a", p.li_7a);
    setHtml("privacy-li-7b", p.li_7b);
    setHtml("privacy-li-7c", p.li_7c);
    setHtml("privacy-li-7d", p.li_7d);
    setText("privacy-h2-8", p.h2_8 || "");
    setText("privacy-p-8", p.p_8 || "");
  }

  function applySupport(pack) {
    const s = pack.support || {};
    setText("page-tag", s.tag || "");
    setText("support-h1", s.h1 || "");
    setHtml("support-intro", s.intro);
    setText("support-contact", s.contact || "");
    setText("support-h2", s.h2 || "");
    setHtml("support-li-a", s.li_a);
    setHtml("support-li-b", s.li_b);
    setHtml("support-li-c", s.li_c);
    setHtml("support-li-d", s.li_d);
  }

  function videoSrc(file) {
    // Videos live in docs/legal/ (parent of guide/)
    return inGuideDir() ? "../" + file : file;
  }

  function thumbSrc(file) {
    const base = String(file || "").replace(/\.MP4$/i, ".jpg");
    return inGuideDir() ? "../thumbs/" + base : "thumbs/" + base;
  }

  function ensureVideoModal() {
    const modal = document.getElementById("video-modal");
    if (!modal || modal.dataset.bound === "1") return modal;
    modal.dataset.bound = "1";
    const player = document.getElementById("video-modal-player");

    function closeModal() {
      modal.hidden = true;
      document.body.style.overflow = "";
      if (player) {
        player.pause();
        player.removeAttribute("src");
        player.load();
      }
    }

    modal.querySelectorAll("[data-close-modal]").forEach((el) => {
      el.addEventListener("click", closeModal);
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !modal.hidden) closeModal();
    });
    modal._close = closeModal;
    return modal;
  }

  function openVideoModal(title, file) {
    const modal = ensureVideoModal();
    const player = document.getElementById("video-modal-player");
    const titleEl = document.getElementById("video-modal-title");
    if (!modal || !player) return;
    if (titleEl) titleEl.textContent = title || file;
    player.src = videoSrc(file);
    modal.hidden = false;
    document.body.style.overflow = "hidden";
    player.play().catch(() => {});
  }

  const GUIDE_SHOT_LOCALES = {
    en: 1,
    de: 1,
    el: 1,
    es: 1,
    fr: 1,
    it: 1,
    ja: 1,
    ko: 1,
    nl: 1,
    pl: 1,
    pt: 1,
    pt_BR: 1,
    th: 1,
    tr: 1,
    zh: 1,
    zh_TW: 1,
  };

  function guideShotLang(lang) {
    return GUIDE_SHOT_LOCALES[lang] ? lang : "en";
  }

  function localizeGuideHtml(html, lang) {
    const code = guideShotLang(lang);
    return String(html || "").replace(/assets\/__LANG__\//g, "assets/" + code + "/");
  }

  function applyGuide(g, lang) {
    setText("page-tag", g.tag || "");
    setText("guide-h1", g.h1 || "");
    setText("guide-lead", g.lead || "");
    setText("guide-videos-h2", g.videos_h2 || "");

    ensureVideoModal();

    const vidHost = document.getElementById("guide-videos");
    if (vidHost) {
      vidHost.innerHTML = "";
      (g.videos || []).forEach((v) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "video-thumb";
        btn.setAttribute("aria-label", v.title || v.file);

        const media = document.createElement("div");
        media.className = "video-thumb-media";
        const img = document.createElement("img");
        img.src = thumbSrc(v.file);
        img.alt = "";
        img.loading = "lazy";
        img.width = 120;
        img.height = 213;
        const play = document.createElement("div");
        play.className = "video-thumb-play";
        play.setAttribute("aria-hidden", "true");
        media.appendChild(img);
        media.appendChild(play);

        const h = document.createElement("h3");
        h.textContent = v.title || v.file;

        btn.appendChild(media);
        btn.appendChild(h);
        btn.addEventListener("click", () => openVideoModal(v.title || v.file, v.file));
        vidHost.appendChild(btn);
      });
    }

    const toc = document.getElementById("guide-toc");
    if (toc) {
      const title = g.toc_h2 || "Contents";
      const ol = document.createElement("ol");
      (g.sections || []).forEach((s) => {
        const li = document.createElement("li");
        const a = document.createElement("a");
        a.href = "#" + s.id;
        a.textContent = s.title;
        li.appendChild(a);
        ol.appendChild(li);
      });
      toc.innerHTML = "";
      const h = document.createElement("h2");
      h.textContent = title;
      toc.appendChild(h);
      toc.appendChild(ol);
    }

    const body = document.getElementById("guide-body");
    if (body) {
      body.innerHTML = "";
      (g.sections || []).forEach((s) => {
        const sec = document.createElement("section");
        sec.id = s.id;
        const h2 = document.createElement("h2");
        h2.textContent = s.title;
        sec.appendChild(h2);
        const wrap = document.createElement("div");
        wrap.innerHTML = localizeGuideHtml(s.html || "", lang);
        while (wrap.firstChild) sec.appendChild(wrap.firstChild);
        body.appendChild(sec);
      });
    }
  }

  function applyWifi(kind, lang) {
    const which = kind === "wifi-android" ? "android" : "iphone";
    const other = which === "android" ? "iphone" : "android";
    const all = window.VW_WIFI_I18N || {};
    const pack = (all[lang] || all.en || {})[which] || {};
    const otherPack = (all[lang] || all.en || {})[other] || {};
    const guide = guidePack(lang);
    setText("page-tag", guide.tag || "");
    setText("wifi-h1", pack.h1 || "");
    setText("wifi-lead", pack.lead || "");
    setText("wifi-other", otherPack.h1 || "");
    const body = document.getElementById("wifi-body");
    if (!body) return;
    body.innerHTML = "";
    function appendShot(file, alt, capText) {
      if (!file) return;
      const fig = document.createElement("figure");
      const img = document.createElement("img");
      img.className = "guide-shot";
      img.alt = alt || "";
      img.loading = "lazy";
      img.src = "assets/" + guideShotLang(lang) + "/" + file;
      const cap = document.createElement("figcaption");
      cap.textContent = capText || "";
      fig.appendChild(img);
      fig.appendChild(cap);
      body.appendChild(fig);
    }
    appendShot(pack.shot, pack.shot_alt, pack.shot_cap);
    const ol = document.createElement("ol");
    (pack.steps || []).forEach((step) => {
      const li = document.createElement("li");
      li.textContent = step;
      ol.appendChild(li);
    });
    body.appendChild(ol);
    appendShot(pack.shot2, pack.shot2_alt, pack.shot2_cap);
    if (pack.callout) {
      const p = document.createElement("p");
      p.className = "guide-callout";
      p.textContent = pack.callout;
      body.appendChild(p);
    }
  }

  function applyLibrary(lang) {
    const pack =
      (window.VW_LIBRARY_I18N || {})[lang] ||
      (window.VW_LIBRARY_I18N || {}).en ||
      {};
    const guide = guidePack(lang);
    setText("page-tag", guide.tag || "");
    setText("topic-h1", pack.h1 || "");
    setText("topic-lead", pack.lead || "");
    setText("nav-library-guide", pack.nav_guide || "");
    const body = document.getElementById("topic-body");
    if (!body) return;
    body.innerHTML = "";
    if (pack.shot) {
      const fig = document.createElement("figure");
      const img = document.createElement("img");
      img.className = "guide-shot";
      img.alt = pack.shot_alt || "";
      img.loading = "lazy";
      img.src = "assets/" + guideShotLang(lang) + "/" + pack.shot;
      const cap = document.createElement("figcaption");
      cap.textContent = pack.shot_cap || "";
      fig.appendChild(img);
      fig.appendChild(cap);
      body.appendChild(fig);
    }
    (pack.paras || []).forEach((text) => {
      const p = document.createElement("p");
      p.textContent = text;
      body.appendChild(p);
    });
    if (pack.rows && pack.rows.length) {
      const table = document.createElement("table");
      table.className = "guide-table";
      const thead = document.createElement("thead");
      const hr = document.createElement("tr");
      (pack.headers || []).forEach((h) => {
        const th = document.createElement("th");
        th.textContent = h;
        hr.appendChild(th);
      });
      thead.appendChild(hr);
      table.appendChild(thead);
      const tb = document.createElement("tbody");
      pack.rows.forEach((row) => {
        const tr = document.createElement("tr");
        row.forEach((cell, i) => {
          const td = document.createElement("td");
          if (i === 0) {
            const strong = document.createElement("strong");
            strong.textContent = cell;
            td.appendChild(strong);
          } else {
            td.textContent = cell;
          }
          tr.appendChild(td);
        });
        tb.appendChild(tr);
      });
      table.appendChild(tb);
      body.appendChild(table);
    }
    if (pack.callout) {
      const p = document.createElement("p");
      p.className = "guide-callout";
      p.textContent = pack.callout;
      body.appendChild(p);
    }
  }

  function applyMode(kind, lang) {
    const which = kind.slice(5);
    const all = (window.VW_MODE_I18N || {})[lang] || (window.VW_MODE_I18N || {}).en || {};
    const pack = all[which] || {};
    const guide = guidePack(lang);
    const icons = ((window.VW_ICON_I18N || {})[lang] || (window.VW_ICON_I18N || {}).en || {}).edit || {};
    setText("page-tag", guide.tag || "");
    setText("topic-h1", pack.h1 || "");
    setText("topic-lead", pack.lead || "");
    ["mosaic", "session", "cuts"].forEach((id) => {
      setText("nav-mode-" + id, (all[id] || {}).h1 || id);
    });
    setText("nav-mode-icons", icons.h1 || "");
    const body = document.getElementById("topic-body");
    if (!body) return;
    body.innerHTML = "";
    if (pack.shot) {
      const fig = document.createElement("figure");
      const img = document.createElement("img");
      img.className = "guide-shot";
      img.alt = pack.shot_alt || "";
      img.loading = "lazy";
      img.src = "assets/" + guideShotLang(lang) + "/" + pack.shot;
      const cap = document.createElement("figcaption");
      cap.textContent = pack.shot_cap || "";
      fig.appendChild(img);
      fig.appendChild(cap);
      body.appendChild(fig);
    }
    (pack.paras || []).forEach((text) => {
      const p = document.createElement("p");
      p.textContent = text;
      body.appendChild(p);
    });
    if (pack.rows && pack.rows.length) {
      const table = document.createElement("table");
      table.className = "guide-table";
      const thead = document.createElement("thead");
      const hr = document.createElement("tr");
      (pack.headers || []).forEach((h) => {
        const th = document.createElement("th");
        th.textContent = h;
        hr.appendChild(th);
      });
      thead.appendChild(hr);
      table.appendChild(thead);
      const tb = document.createElement("tbody");
      pack.rows.forEach((row) => {
        const tr = document.createElement("tr");
        row.forEach((cell, i) => {
          const td = document.createElement("td");
          if (i === 0) {
            const strong = document.createElement("strong");
            strong.textContent = cell;
            td.appendChild(strong);
          } else {
            td.textContent = cell;
          }
          tr.appendChild(td);
        });
        tb.appendChild(tr);
      });
      table.appendChild(tb);
      body.appendChild(table);
    }
    if (pack.callout) {
      const p = document.createElement("p");
      p.className = "guide-callout";
      p.textContent = pack.callout;
      body.appendChild(p);
    }
  }

  function applyIcons(kind, lang) {
    const which = kind === "icons-capture" ? "capture" : "edit";
    const other = which === "capture" ? "edit" : "capture";
    const all = window.VW_ICON_I18N || {};
    const pack = (all[lang] || all.en || {})[which] || {};
    const otherPack = (all[lang] || all.en || {})[other] || {};
    const guide = guidePack(lang);
    setText("page-tag", guide.tag || "");
    setText("topic-h1", pack.h1 || "");
    setText("topic-lead", pack.lead || "");
    setText("topic-other", otherPack.h1 || "");
    const body = document.getElementById("topic-body");
    if (!body) return;
    body.innerHTML = "";
    if (pack.shot) {
      const fig = document.createElement("figure");
      const img = document.createElement("img");
      img.className = "guide-shot";
      img.alt = pack.shot_alt || "";
      img.loading = "lazy";
      img.src = "assets/" + guideShotLang(lang) + "/" + pack.shot;
      const cap = document.createElement("figcaption");
      cap.textContent = pack.shot_cap || "";
      fig.appendChild(img);
      fig.appendChild(cap);
      body.appendChild(fig);
    }
    const table = document.createElement("table");
    table.className = "guide-table";
    const thead = document.createElement("thead");
    const hr = document.createElement("tr");
    (pack.headers || []).forEach((h) => {
      const th = document.createElement("th");
      th.textContent = h;
      hr.appendChild(th);
    });
    thead.appendChild(hr);
    table.appendChild(thead);
    const tb = document.createElement("tbody");
    (pack.rows || []).forEach((row) => {
      const tr = document.createElement("tr");
      row.forEach((cell, i) => {
        const td = document.createElement("td");
        if (i === 0) {
          const strong = document.createElement("strong");
          strong.textContent = cell;
          td.appendChild(strong);
        } else {
          td.textContent = cell;
        }
        tr.appendChild(td);
      });
      tb.appendChild(tr);
    });
    table.appendChild(tb);
    body.appendChild(table);
    if (pack.callout) {
      const p = document.createElement("p");
      p.className = "guide-callout";
      p.textContent = pack.callout;
      body.appendChild(p);
    }
  }

  function apply(lang) {
    const pack = t(lang);
    const guide = guidePack(lang);
    fillLangSelect(lang);
    applyChrome(pack, lang, guide);
    const kind = pageKind();
    if (kind === "privacy") applyPrivacy(pack);
    else if (kind === "support") applySupport(pack);
    else if (kind === "guide") applyGuide(guide, lang);
    else if (kind === "wifi-android" || kind === "wifi-iphone") applyWifi(kind, lang);
    else if (kind === "library") applyLibrary(lang);
    else if (kind === "icons-capture" || kind === "icons-edit") applyIcons(kind, lang);
    else if (kind.indexOf("mode-") === 0) applyMode(kind, lang);
    else applyIndex(pack);
    rewriteNavLinks(lang, resolveStore());
    document.documentElement.lang =
      lang === "pt_BR" ? "pt-BR" : lang === "zh_TW" ? "zh-Hant" : lang;
  }

  document.addEventListener("DOMContentLoaded", () => {
    apply(resolveLang());
  });
})();
