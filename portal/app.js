/**
 * Enterprise DLT & Digital Asset Security Portal Application
 * Client-Side Router, Zero-Dependency Markdown Parser, CISO Audit State & Search Engine
 */

(function () {
  'use strict';

  const I18N = {
    tr: {
      portalTitle: "Enterprise DLT Security",
      badge: "Kurumsal v2.0",
      searchPlaceholder: "221 tehdit ve 206 kontrol içinde ara... (⌘K)",
      cisoHeaderScore: "{done} / {total} Kontrol (%{pct})",
      navModules: "Müfredat & Modüller",
      navTracking: "Yönetişim & Uyum",
      navLabs: "Uygulamalı Laboratuvarlar (8)",
      navReviews: "Tarihsel İnceleme Arşivi",
      cisoCardHeader: "CISO Denetim Durumu",
      completed: "Tamamlandı",
      total: "Toplam",
      exportBtn: "📥 Denetim Raporunu İndir (JSON)",
      resetBtn: "🔄 Onayları Sıfırla",
      tocHeader: "Bu Sayfada",
      jurisdictionNoticeTitle: "ÖZEL ULUSAL MEVZUAT UYARISI (TÜRKİYE YARGI ALANI)",
      jurisdictionNoticeDesc: "Bu bölüm küresel bir standart olmayıp, münhasıran Türkiye Cumhuriyeti yargı alanı altındaki finansal kuruluşlar ve KVHS'ler (SPK, BDDK, TÜBİTAK BİLGEM, MASAK, KVKK, TCMB) için geçerli özel bir ulusal uyum ekidir.",
      copyCode: "Kopyala",
      copied: "Kopyalandı!",
      searchModalPlaceholder: "Tehdit ID (TH-*), standart veya anahtar kelime ara...",
      noResults: "Sonuç bulunamadı."
    },
    en: {
      portalTitle: "Enterprise DLT Security",
      badge: "Institutional v2.0",
      searchPlaceholder: "Search 221 threats & 206 controls... (⌘K)",
      cisoHeaderScore: "{done} / {total} Controls ({pct}%)",
      navModules: "Curriculum & Modules",
      navTracking: "Governance & Tracking",
      navLabs: "Companion Labs (8)",
      navReviews: "Historical Review Archive",
      cisoCardHeader: "CISO Readiness Status",
      completed: "Completed",
      total: "Total",
      exportBtn: "📥 Export Audit Dossier (JSON)",
      resetBtn: "🔄 Reset Sign-Offs",
      tocHeader: "On This Page",
      jurisdictionNoticeTitle: "SPECIALIZED JURISDICTIONAL NOTICE (REPUBLIC OF TÜRKIYE)",
      jurisdictionNoticeDesc: "This section constitutes a specialized National Regulatory Annex exclusively applicable to institutions operating under the jurisdiction of the Republic of Türkiye (SPK, BDDK, TÜBİTAK BİLGEM, MASAK, KVKK, TCMB). It is not a global standard.",
      copyCode: "Copy",
      copied: "Copied!",
      searchModalPlaceholder: "Search Threat ID (TH-*), standard, or keyword...",
      noResults: "No results found."
    }
  };

  const TRACKING_TITLES = {
    MASTER_THREAT_CATALOG: { tr: "Kapsamlı Tehdit Kataloğu (221 Tehdit)", en: "Master Threat Catalog (221 Threats)" },
    TR_REGULATORY_CROSSWALK: { tr: "Türkiye Özel Regülasyon Eşleştirmesi", en: "Türkiye Specialized Regulatory Crosswalk" },
    COMPLIANCE_TRACEABILITY: { tr: "Küresel Uyum İzlenebilirlik Matrisi", en: "Compliance Traceability Matrix" },
    ROADMAP: { tr: "Proje Yol Haritası ve Teslimat Takibi", en: "Roadmap & Delivery Tracker" }
  };

  let currentLang = "tr";
  let currentRoute = { lang: "tr", section: "unit", id: "0.1" };
  let cisoState = {};

  // Load CISO state from localStorage
  try {
    const saved = localStorage.getItem("ciso_audit_state");
    if (saved) cisoState = JSON.parse(saved);
  } catch (e) {
    cisoState = {};
  }

  // Markdown Parser
  function parseMarkdown(md) {
    if (!md) return "";

    // Normalize newlines
    let src = md.replace(/\r\n/g, "\n");

    // Remove frontmatter if present
    src = src.replace(/^---[\s\S]*?---\n/, "");

    // Code blocks
    const codeBlocks = [];
    src = src.replace(/```([a-zA-Z0-9_\-]+)?\n([\s\S]*?)```/g, function (match, lang, code) {
      const idx = codeBlocks.length;
      codeBlocks.push({ lang: lang || "text", code: code });
      return `###CODE_BLOCK_${idx}###`;
    });

    // Escape HTML special characters for the rest
    let html = src
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");

    // Restore code blocks with formatting
    codeBlocks.forEach((cb, idx) => {
      if (cb.lang === "mermaid") {
        html = html.replace(`###CODE_BLOCK_${idx}###`, `
          <div class="mermaid-diagram-card">
            <div class="mermaid-header">
              <span>📐 Mimari Şema / Architecture Diagram (Mermaid)</span>
              <button class="code-copy-btn" onclick="window.copyDiagramSource(this, ${idx})">Kodu Kopyala</button>
            </div>
            <pre class="mermaid-source" style="display:none;" id="mermaid-src-${idx}">${cb.code}</pre>
            <div class="mermaid-visual-render" id="mermaid-render-${idx}">
              <div style="padding: 16px; background: rgba(6, 182, 212, 0.05); border: 1px dashed var(--accent-cyan); border-radius: 6px; font-family: var(--font-mono); font-size: 12px; text-align: left; overflow-x: auto;">
                ${cb.code.replace(/\n/g, '<br>')}
              </div>
            </div>
          </div>
        `);
      } else {
        html = html.replace(`###CODE_BLOCK_${idx}###`, `
          <div class="code-block-wrapper">
            <div class="code-header">
              <span>${cb.lang.toUpperCase()}</span>
              <button class="code-copy-btn" onclick="window.copyToClipboard(this)">${I18N[currentLang].copyCode}</button>
            </div>
            <pre><code>${cb.code}</code></pre>
          </div>
        `);
      }
    });

    // Checklists: - [ ] **Title:** Question
    html = html.replace(/^- \[([ x])\]\s*\*\*(.*?):\*\*\s*(.*?)$/gm, function (match, checkState, title, question) {
      const isChecked = checkState.toLowerCase() === "x";
      const controlKey = `${currentRoute.id}::${title.trim()}`;
      const userChecked = cisoState[controlKey] !== undefined ? cisoState[controlKey] : isChecked;

      return `
        <div class="checklist-item ${userChecked ? 'checked' : ''}" id="ctrl-item-${encodeURIComponent(controlKey)}">
          <input type="checkbox" class="checklist-checkbox" data-control-key="${controlKey}" ${userChecked ? 'checked' : ''} onchange="window.toggleCisoControl(this)">
          <div class="checklist-content">
            <div class="checklist-title">${title.trim()}</div>
            <div class="checklist-question">${question.trim()}</div>
          </div>
        </div>
      `;
    });

    // Tables
    html = html.replace(/^(\|.+?\|)\n(\|[-: |]+?\|)\n((?:\|.+?\|\n?)+)/gm, function (match, headerLine, sepLine, rows) {
      const headers = headerLine.split('|').filter(c => c.trim().length > 0).map(c => `<th>${c.trim()}</th>`).join('');
      const rowList = rows.trim().split('\n').map(row => {
        const cells = row.split('|').filter(c => c.trim().length > 0).map(c => {
          let cell = c.trim();
          // Threat badges
          cell = cell.replace(/\*\*(TH-[A-Z0-9\.\-]+)\*\*/g, '<span class="badge badge-threat">$1</span>');
          // CVSS badges
          cell = cell.replace(/\b(9\.[0-9]|10\.0)\s*(Critical|Kritik)?\b/gi, '<span class="badge badge-critical">$1 $2</span>');
          cell = cell.replace(/\b(7\.[0-9]|8\.[0-9])\s*(High|Yüksek)?\b/gi, '<span class="badge badge-high">$1 $2</span>');
          cell = cell.replace(/\b([4-6]\.[0-9])\s*(Medium|Orta)?\b/gi, '<span class="badge badge-medium">$1 $2</span>');
          return `<td>${cell}</td>`;
        }).join('');
        return `<tr>${cells}</tr>`;
      }).join('');

      return `<table><thead><tr>${headers}</tr></thead><tbody>${rowList}</tbody></table>`;
    });

    // Blockquotes
    html = html.replace(/^\&gt;\s*(.*?)$/gm, '<blockquote>$1</blockquote>');

    // Headers
    html = html.replace(/^###\s+(.+)$/gm, function (m, text) {
      const slug = text.toLowerCase().replace(/[^a-z0-9\-_]+/g, '-').replace(/^-|-$/g, '');
      return `<h3 id="${slug}">${text}</h3>`;
    });
    html = html.replace(/^##\s+(.+)$/gm, function (m, text) {
      const slug = text.toLowerCase().replace(/[^a-z0-9\-_]+/g, '-').replace(/^-|-$/g, '');
      return `<h2 id="${slug}">${text}</h2>`;
    });
    html = html.replace(/^#\s+(.+)$/gm, '<h1 style="display:none;">$1</h1>');

    // Bold, italic, links, inline code
    html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    html = html.replace(/\*(.+?)\*/g, '<em>$1</em>');
    html = html.replace(/`([^`]+)`/g, '<code>$1</code>');
    html = html.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');

    // Lists
    html = html.replace(/^\s*-\s+(.+)$/gm, '<li>$1</li>');
    html = html.replace(/(<li>[\s\S]*?<\/li>)/g, '<ul>$1</ul>');
    html = html.replace(/<\/ul>\s*<ul>/g, '');

    // Paragraphs
    html = html.split('\n\n').map(p => {
      p = p.trim();
      if (!p) return '';
      if (p.startsWith('<h') || p.startsWith('<table') || p.startsWith('<div') || p.startsWith('<ul') || p.startsWith('<blockquote') || p.startsWith('<pre')) {
        return p;
      }
      return `<p>${p.replace(/\n/g, '<br>')}</p>`;
    }).join('\n\n');

    return html;
  }

  // Router
  function parseHash() {
    const hash = window.location.hash.replace(/^#\/?/, "");
    if (!hash) {
      return { lang: currentLang, section: "unit", id: "0.1" };
    }
    const parts = hash.split("/");
    const lang = (parts[0] === "en" || parts[0] === "tr") ? parts[0] : currentLang;
    const section = parts[1] || "unit";
    const id = parts.slice(2).join("/") || (section === "unit" ? "0.1" : "");
    return { lang, section, id };
  }

  function renderSidebar() {
    const data = window.PORTAL_DATA;
    if (!data) return;

    // Render Modules & Units
    const modContainer = document.getElementById("sidebar-module-tree");
    let modHtml = "";

    const activeMod = currentRoute.id.startsWith("B.") ? "B" : currentRoute.id.split(".")[0];

    Object.keys(data.modules).forEach(modKey => {
      const modTitle = data.modules[modKey][currentLang];
      const isExpanded = (currentRoute.section === "unit" && activeMod === modKey);

      // Collect units in this module
      const modUnits = Object.values(data.units[currentLang] || {}).filter(u => u.module === modKey);

      modHtml += `
        <div class="sidebar-group">
          <div class="sidebar-module-header ${isExpanded ? 'expanded' : ''}" onclick="window.toggleModuleMenu(this)">
            <span>${modTitle}</span>
            <span style="font-size: 11px;">${isExpanded ? '▼' : '▶'}</span>
          </div>
          <div class="sidebar-unit-list ${isExpanded ? 'show' : ''}">
            ${modUnits.map(u => `
              <a href="#/${currentLang}/unit/${u.id}" class="sidebar-link ${currentRoute.section === 'unit' && currentRoute.id === u.id ? 'active' : ''}">
                <span>${u.title.replace(/^Unit\s+[0-9B\.]+:\s*/i, '').replace(/^Ünite\s+[0-9B\.]+:\s*/i, '')}</span>
                <span class="unit-id-badge">${u.id}</span>
              </a>
            `).join('')}
          </div>
        </div>
      `;
    });
    modContainer.innerHTML = modHtml;

    // Render Tracking
    const trackContainer = document.getElementById("sidebar-tracking-tree");
    const trackingKeys = ["MASTER_THREAT_CATALOG", "TR_REGULATORY_CROSSWALK", "COMPLIANCE_TRACEABILITY", "ROADMAP"];
    trackContainer.innerHTML = trackingKeys.map(k => {
      const title = (TRACKING_TITLES[k] && TRACKING_TITLES[k][currentLang]) || k;
      const isActive = (currentRoute.section === "tracking" && currentRoute.id === k);
      return `
        <a href="#/${currentLang}/tracking/${k}" class="sidebar-link ${isActive ? 'active' : ''}">
          <span>${title}</span>
        </a>
      `;
    }).join('');

    // Render Labs
    const labsContainer = document.getElementById("sidebar-labs-tree");
    labsContainer.innerHTML = Object.keys(data.labs || {}).map(lId => {
      const lab = data.labs[lId];
      const isActive = (currentRoute.section === "labs" && currentRoute.id === lId);
      return `
        <a href="#/${currentLang}/labs/${lId}" class="sidebar-link ${isActive ? 'active' : ''}">
          <span>${lab.title}</span>
          <span class="unit-id-badge" style="color: var(--accent-emerald);">●</span>
        </a>
      `;
    }).join('');

    // Render Reviews
    const revContainer = document.getElementById("sidebar-reviews-tree");
    revContainer.innerHTML = Object.keys(data.reviews[currentLang] || {}).map(rId => {
      const rev = data.reviews[currentLang][rId];
      const isActive = (currentRoute.section === "reviews" && currentRoute.id === rId);
      return `
        <a href="#/${currentLang}/reviews/${rId}" class="sidebar-link ${isActive ? 'active' : ''}">
          <span>${rev.title.replace(/^Review\s+[0-9B\.]+:\s*/i, '').replace(/^İnceleme\s+[0-9B\.]+:\s*/i, '')}</span>
          <span class="unit-id-badge">${rId}</span>
        </a>
      `;
    }).join('');
  }

  function renderPage() {
    const data = window.PORTAL_DATA;
    if (!data) return;

    currentRoute = parseHash();
    currentLang = currentRoute.lang;

    // Update UI language texts
    updateUITexts();

    // Reset banners
    const bannerContainer = document.getElementById("jurisdiction-banner-container");
    bannerContainer.innerHTML = "";

    let contentObj = null;
    let breadcrumbs = [];

    if (currentRoute.section === "unit") {
      contentObj = (data.units[currentLang] || {})[currentRoute.id];
      const modName = data.modules[contentObj?.module || "0"][currentLang];
      breadcrumbs = [modName, contentObj ? contentObj.title : `Unit ${currentRoute.id}`];
    } else if (currentRoute.section === "tracking") {
      contentObj = (data.tracking[currentLang] || {})[currentRoute.id];
      const tTitle = (TRACKING_TITLES[currentRoute.id] && TRACKING_TITLES[currentRoute.id][currentLang]) || currentRoute.id;
      breadcrumbs = [I18N[currentLang].navTracking, tTitle];

      // Add national jurisdiction warning banner if on regulatory crosswalk
      if (currentRoute.id === "TR_REGULATORY_CROSSWALK") {
        bannerContainer.innerHTML = `
          <div class="jurisdiction-banner">
            <span class="banner-icon">🇹🇷</span>
            <div>
              <strong>${I18N[currentLang].jurisdictionNoticeTitle}:</strong><br>
              ${I18N[currentLang].jurisdictionNoticeDesc}
            </div>
          </div>
        `;
      }
    } else if (currentRoute.section === "labs") {
      const lab = (data.labs || {})[currentRoute.id];
      if (lab) {
        contentObj = {
          title: lab.title,
          content: lab.readme,
          toc: [],
          isLab: true,
          files: lab.files
        };
        breadcrumbs = [I18N[currentLang].navLabs, lab.title];
      }
    } else if (currentRoute.section === "reviews") {
      contentObj = (data.reviews[currentLang] || {})[currentRoute.id];
      breadcrumbs = [I18N[currentLang].navReviews, contentObj ? contentObj.title : `Review ${currentRoute.id}`];
    }

    // Breadcrumbs
    const bcBar = document.getElementById("breadcrumb-bar");
    bcBar.innerHTML = breadcrumbs.map(b => `<span>${b}</span>`).join(' <span style="opacity:0.4;">/</span> ');

    // Content Title & Body
    const titleEl = document.getElementById("content-doc-title");
    const bodyEl = document.getElementById("rendered-content-body");

    if (!contentObj) {
      titleEl.innerText = "Sayfa Bulunamadı / Page Not Found";
      bodyEl.innerHTML = `<p>Aradığınız içerik bulunamadı. Lütfen sol menüden geçerli bir ünite seçiniz.</p>`;
      return;
    }

    titleEl.innerText = contentObj.title;

    if (contentObj.isLab) {
      // Render lab with code tabs
      const fileNames = Object.keys(contentObj.files);
      const tabsHtml = `
        <div class="lab-tab-bar">
          <button class="lab-tab active" onclick="window.selectLabTab(this, 'readme')">README.md</button>
          ${fileNames.filter(fn => fn !== 'README.md').map(fn => `
            <button class="lab-tab" onclick="window.selectLabTab(this, '${encodeURIComponent(fn)}')">${fn}</button>
          `).join('')}
        </div>
        <div id="lab-tab-content-readme" class="lab-tab-pane">
          ${parseMarkdown(contentObj.content)}
        </div>
        ${fileNames.filter(fn => fn !== 'README.md').map(fn => `
          <div id="lab-tab-content-${encodeURIComponent(fn)}" class="lab-tab-pane" style="display:none;">
            <div class="code-block-wrapper">
              <div class="code-header">
                <span>${fn}</span>
                <button class="code-copy-btn" onclick="window.copyToClipboard(this)">${I18N[currentLang].copyCode}</button>
              </div>
              <pre><code>${contentObj.files[fn].replace(/</g, '&lt;').replace(/>/g, '&gt;')}</code></pre>
            </div>
          </div>
        `).join('')}
      `;
      bodyEl.innerHTML = tabsHtml;
    } else {
      bodyEl.innerHTML = parseMarkdown(contentObj.content);
    }

    // Render TOC
    renderTOC(contentObj.toc || []);

    // Update Sidebar Selection
    renderSidebar();

    // Scroll to top of reading pane
    document.getElementById("portal-content-pane").scrollTop = 0;
  }

  function renderTOC(toc) {
    const tocList = document.getElementById("toc-list-container");
    if (!toc || toc.length === 0) {
      tocList.innerHTML = `<li class="toc-item"><span class="toc-link" style="opacity:0.5;">-</span></li>`;
      return;
    }
    tocList.innerHTML = toc.map(h => `
      <li class="toc-item level-${h.level}">
        <a href="#${h.slug}" class="toc-link" onclick="window.scrollToHeading('${h.slug}')">${h.text}</a>
      </li>
    `).join('');
  }

  function updateUITexts() {
    const t = I18N[currentLang];
    document.getElementById("portal-title").innerText = t.portalTitle;
    document.getElementById("portal-badge").innerText = t.badge;
    document.getElementById("search-placeholder-text").innerText = t.searchPlaceholder;
    document.getElementById("nav-title-modules").innerText = t.navModules;
    document.getElementById("nav-title-tracking").innerText = t.navTracking;
    document.getElementById("nav-title-labs").innerText = t.navLabs;
    document.getElementById("nav-title-reviews").innerText = t.navReviews;
    document.getElementById("ciso-card-header").innerText = t.cisoCardHeader;
    document.getElementById("btn-export-dossier").innerText = t.exportBtn;
    document.getElementById("btn-reset-dossier").innerText = t.resetBtn;
    document.getElementById("toc-header-title").innerText = t.tocHeader;
    document.getElementById("modal-search-input").placeholder = t.searchModalPlaceholder;

    // Active lang buttons
    document.getElementById("btn-lang-tr").classList.toggle("active", currentLang === "tr");
    document.getElementById("btn-lang-en").classList.toggle("active", currentLang === "en");

    updateCisoScorecard();
  }

  function updateCisoScorecard() {
    const totalControls = 206;
    const completedCount = Object.values(cisoState).filter(Boolean).length;
    const pct = Math.round((completedCount / totalControls) * 100);

    const scoreText = I18N[currentLang].cisoHeaderScore
      .replace('{done}', completedCount)
      .replace('{total}', totalControls)
      .replace('{pct}', pct);

    document.getElementById("ciso-header-score").innerText = scoreText;
    document.getElementById("ciso-pct-label").innerText = `%${pct}`;
    document.getElementById("ciso-progress-fill").style.width = `${pct}%`;
    document.getElementById("ciso-stats-completed").innerText = `${completedCount} ${I18N[currentLang].completed}`;
    document.getElementById("ciso-stats-total").innerText = `${totalControls} ${I18N[currentLang].total}`;
  }

  // Global window functions
  window.switchLanguage = function (newLang) {
    if (newLang === currentLang) return;
    currentLang = newLang;
    window.location.hash = `#/${newLang}/${currentRoute.section}/${currentRoute.id}`;
  };

  window.toggleTheme = function () {
    const isLight = document.body.classList.toggle("theme-light");
    document.getElementById("theme-icon").innerText = isLight ? "☀️" : "🌙";
    localStorage.setItem("portal_theme", isLight ? "light" : "dark");
  };

  window.toggleModuleMenu = function (el) {
    el.classList.toggle("expanded");
    const list = el.nextElementSibling;
    list.classList.toggle("show");
    el.querySelector("span:last-child").innerText = el.classList.contains("expanded") ? "▼" : "▶";
  };

  window.toggleCisoControl = function (checkbox) {
    const key = checkbox.getAttribute("data-control-key");
    const checked = checkbox.checked;
    cisoState[key] = checked;
    try {
      localStorage.setItem("ciso_audit_state", JSON.stringify(cisoState));
    } catch (e) {}

    const itemEl = checkbox.closest(".checklist-item");
    if (itemEl) itemEl.classList.toggle("checked", checked);
    updateCisoScorecard();
  };

  window.exportCisoAuditReport = function () {
    const report = {
      timestamp: new Date().toISOString(),
      language: currentLang,
      total_controls: 206,
      completed_controls: Object.values(cisoState).filter(Boolean).length,
      completion_percentage: Math.round((Object.values(cisoState).filter(Boolean).length / 206) * 100),
      controls: cisoState
    };
    const blob = new Blob([JSON.stringify(report, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `ciso_audit_report_${currentLang}_${Date.now()}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  window.resetCisoChecklist = function () {
    if (confirm(currentLang === "tr" ? "Tüm CISO denetim onaylarını sıfırlamak istediğinize emin misiniz?" : "Are you sure you want to reset all CISO audit sign-offs?")) {
      cisoState = {};
      localStorage.removeItem("ciso_audit_state");
      renderPage();
    }
  };

  window.selectLabTab = function (btn, tabId) {
    const tabBar = btn.closest(".lab-tab-bar");
    tabBar.querySelectorAll(".lab-tab").forEach(t => t.classList.remove("active"));
    btn.classList.add("active");

    const parent = tabBar.parentElement;
    parent.querySelectorAll(".lab-tab-pane").forEach(p => p.style.display = "none");
    const target = parent.querySelector(`#lab-tab-content-${tabId}`);
    if (target) target.style.display = "block";
  };

  window.copyToClipboard = function (btn) {
    const code = btn.closest(".code-block-wrapper").querySelector("pre code").innerText;
    navigator.clipboard.writeText(code).then(() => {
      const orig = btn.innerText;
      btn.innerText = I18N[currentLang].copied;
      setTimeout(() => btn.innerText = orig, 1800);
    });
  };

  window.copyDiagramSource = function (btn, idx) {
    const src = document.getElementById(`mermaid-src-${idx}`).innerText;
    navigator.clipboard.writeText(src).then(() => {
      const orig = btn.innerText;
      btn.innerText = I18N[currentLang].copied;
      setTimeout(() => btn.innerText = orig, 1800);
    });
  };

  window.scrollToHeading = function (slug) {
    const el = document.getElementById(slug);
    if (el) el.scrollIntoView({ behavior: "smooth" });
  };

  // Search Engine & Modal
  const modalBackdrop = document.getElementById("search-modal-backdrop");
  const modalInput = document.getElementById("modal-search-input");
  const modalResults = document.getElementById("modal-search-results");

  function openSearch() {
    modalBackdrop.classList.add("open");
    modalInput.value = "";
    modalResults.innerHTML = "";
    modalInput.focus();
  }

  function closeSearch() {
    modalBackdrop.classList.remove("open");
  }

  document.getElementById("search-trigger-btn").addEventListener("click", openSearch);
  modalBackdrop.addEventListener("click", function (e) {
    if (e.target === modalBackdrop) closeSearch();
  });

  document.addEventListener("keydown", function (e) {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      openSearch();
    }
    if (e.key === "Escape") {
      closeSearch();
    }
  });

  modalInput.addEventListener("input", function () {
    const q = modalInput.value.trim().toLowerCase();
    if (!q || q.length < 2) {
      modalResults.innerHTML = "";
      return;
    }

    const data = window.PORTAL_DATA;
    if (!data) return;

    const matches = [];

    // Search Units
    const units = data.units[currentLang] || {};
    Object.values(units).forEach(u => {
      if (u.title.toLowerCase().includes(q) || u.id.toLowerCase().includes(q)) {
        matches.push({
          title: u.title,
          snippet: `Ünite ${u.id} - ${u.threat_ids.length} Tehdit Vektörü`,
          route: `#/${currentLang}/unit/${u.id}`
        });
      }
      u.threat_ids.forEach(tId => {
        if (tId.toLowerCase().includes(q)) {
          matches.push({
            title: `${tId} (${u.title})`,
            snippet: `Tehdit Vektörü: ${u.id}`,
            route: `#/${currentLang}/unit/${u.id}`
          });
        }
      });
    });

    // Search Tracking
    const tracking = data.tracking[currentLang] || {};
    Object.values(tracking).forEach(t => {
      if (t.title.toLowerCase().includes(q) || t.content.toLowerCase().includes(q)) {
        matches.push({
          title: t.title,
          snippet: `Yönetişim & Uyum Dosyası`,
          route: `#/${currentLang}/tracking/${t.key}`
        });
      }
    });

    if (matches.length === 0) {
      modalResults.innerHTML = `<div style="padding: 20px; text-align: center; color: var(--text-muted);">${I18N[currentLang].noResults}</div>`;
      return;
    }

    modalResults.innerHTML = matches.slice(0, 10).map((m, idx) => `
      <div class="search-result-item ${idx === 0 ? 'selected' : ''}" onclick="window.jumpToResult('${m.route}')">
        <div class="result-title">${m.title}</div>
        <div class="result-snippet">${m.snippet}</div>
      </div>
    `).join('');
  });

  window.jumpToResult = function (route) {
    closeSearch();
    window.location.hash = route;
  };

  // Saved theme initialization
  const savedTheme = localStorage.getItem("portal_theme");
  if (savedTheme === "light") {
    document.body.classList.add("theme-light");
    document.getElementById("theme-icon").innerText = "☀️";
  }

  // Hashchange listener
  window.addEventListener("hashchange", renderPage);

  // Initialize
  window.addEventListener("DOMContentLoaded", function () {
    renderPage();
  });

})();
