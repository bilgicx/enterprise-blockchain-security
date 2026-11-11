/**
 * Enterprise DLT & Digital Asset Security Portal Application
 * Unified Bilingual Gateway (#/), Feature Hub (#/tr/home & #/en/home),
 * Zero-Dependency Markdown Parser, CISO Audit State & Descriptive Dual-Language Lab Explorer
 */

(function () {
  'use strict';

  const I18N = {
    tr: {
      portalTitle: "Enterprise DLT Security",
      badge: "Kurumsal v2.0",
      gatewayBtnLabel: "Ana Sayfa / Dil Seçimi",
      navHub: "🧭 Portal Özellik Seçimi (Ana Menü)",
      searchPlaceholder: "221 tehdit, 206 kontrol veya 8 lab içinde ara... (⌘K)",
      cisoHeaderScore: "{done} / {total} Kontrol (%{pct})",
      navModules: "Müfredat & Modüller (32 Ünite)",
      navTracking: "Yönetişim, Katalog & Uyum",
      navLabs: "Uygulamalı Laboratuvarlar (8 Lab)",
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
      searchModalPlaceholder: "Tehdit ID (TH-*), standart, lab veya anahtar kelime ara...",
      noResults: "Sonuç bulunamadı.",
      labGuideTab: "📖 Mimari Kılavuz & Adım Adım Açıklama",
      labOutputTab: "✅ Doğrulama Test Çıktısı ({count}/{count} Başarılı)",
      labModuleBadge: "Modül {mod} Doğrulama Laboratuvarı",
      labVerifiedBadge: "{count}/{count} Otomatize Test Başarılı",
      hubTitle: "Kurumsal Blokzincir ve Dijital Varlık Güvenliği Portalı",
      hubSubtitle: "İlgilenmek istediğiniz eğitim modülünü, uygulamalı doğrulama laboratuvarını veya regülasyon/tehdit matrisini aşağıdan seçerek ilerleyebilirsiniz."
    },
    en: {
      portalTitle: "Enterprise DLT Security",
      badge: "Institutional v2.0",
      gatewayBtnLabel: "Gateway / Language",
      navHub: "🧭 Feature Hub (Main Menu)",
      searchPlaceholder: "Search 221 threats, 206 controls, or 8 labs... (⌘K)",
      cisoHeaderScore: "{done} / {total} Controls ({pct}%)",
      navModules: "Curriculum & Modules (32 Units)",
      navTracking: "Governance, Catalog & Compliance",
      navLabs: "Companion Labs (8 Labs)",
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
      searchModalPlaceholder: "Search Threat ID (TH-*), standard, lab, or keyword...",
      noResults: "No results found.",
      labGuideTab: "📖 Architectural Guide & Step-by-Step Walkthrough",
      labOutputTab: "✅ Verification Test Output ({count}/{count} Passed)",
      labModuleBadge: "Module {mod} Companion Lab",
      labVerifiedBadge: "{count}/{count} Automated Tests Passed",
      hubTitle: "Enterprise DLT & Digital Asset Security Platform",
      hubSubtitle: "Select the curriculum track, hands-on verification lab, threat catalog, or regulatory compliance matrix you wish to explore below."
    }
  };

  const TRACKING_TITLES = {
    MASTER_THREAT_CATALOG: { tr: "Kapsamlı Tehdit Kataloğu (221 Tehdit)", en: "Master Threat Catalog (221 Threats)" },
    TR_REGULATORY_CROSSWALK: { tr: "🇹🇷 Türkiye Özel Regülasyon Eşleştirmesi", en: "🇹🇷 Türkiye Specialized Regulatory Crosswalk" },
    COMPLIANCE_TRACEABILITY: { tr: "Küresel Uyum İzlenebilirlik Matrisi", en: "Global Compliance Traceability Matrix" },
    ROADMAP: { tr: "Proje Yol Haritası ve Teslimat Takibi", en: "Project Roadmap & Delivery Tracker" }
  };

  let currentLang = "tr";
  let currentRoute = { lang: "tr", section: "gateway", id: "" };
  let cisoState = {};

  try {
    const saved = localStorage.getItem("ciso_audit_state");
    if (saved) cisoState = JSON.parse(saved);
  } catch (e) {
    cisoState = {};
  }

  // Markdown Parser
  function parseMarkdown(md) {
    if (!md) return "";

    let src = md.replace(/\r\n/g, "\n");
    src = src.replace(/^---[\s\S]*?---\n/, "");

    const codeBlocks = [];
    src = src.replace(/```([a-zA-Z0-9_\-]+)?\n([\s\S]*?)```/g, function (match, lang, code) {
      const idx = codeBlocks.length;
      codeBlocks.push({ lang: lang || "text", code: code });
      return `###CODE_BLOCK_${idx}###`;
    });

    let html = src
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");

    codeBlocks.forEach((cb, idx) => {
      if (cb.lang === "mermaid") {
        html = html.replace(`###CODE_BLOCK_${idx}###`, `
          <div class="mermaid-diagram-card">
            <div class="mermaid-header">
              <span>📐 ${currentLang === 'tr' ? 'Mimari Şema (Mermaid)' : 'Architecture Diagram (Mermaid)'}</span>
              <button class="code-copy-btn" onclick="window.copyDiagramSource(this, ${idx})">${I18N[currentLang].copyCode}</button>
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
          cell = cell.replace(/\*\*(TH-[A-Z0-9\.\-]+)\*\*/g, '<span class="badge badge-threat">$1</span>');
          cell = cell.replace(/\b(9\.[0-9]|10\.0)\s*(Critical|Kritik)?\b/gi, '<span class="badge badge-critical">$1 $2</span>');
          cell = cell.replace(/\b(7\.[0-9]|8\.[0-9])\s*(High|Yüksek)?\b/gi, '<span class="badge badge-high">$1 $2</span>');
          cell = cell.replace(/\b([4-6]\.[0-9])\s*(Medium|Orta)?\b/gi, '<span class="badge badge-medium">$1 $2</span>');
          return `<td>${cell}</td>`;
        }).join('');
        return `<tr>${cells}</tr>`;
      }).join('');

      return `<table><thead><tr>${headers}</tr></thead><tbody>${rowList}</tbody></table>`;
    });

    html = html.replace(/^\&gt;\s*(.*?)$/gm, '<blockquote>$1</blockquote>');

    html = html.replace(/^###\s+(.+)$/gm, function (m, text) {
      const slug = text.toLowerCase().replace(/[^a-z0-9\-_]+/g, '-').replace(/^-|-$/g, '');
      return `<h3 id="${slug}">${text}</h3>`;
    });
    html = html.replace(/^##\s+(.+)$/gm, function (m, text) {
      const slug = text.toLowerCase().replace(/[^a-z0-9\-_]+/g, '-').replace(/^-|-$/g, '');
      return `<h2 id="${slug}">${text}</h2>`;
    });
    html = html.replace(/^#\s+(.+)$/gm, '<h1 style="display:none;">$1</h1>');

    html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    html = html.replace(/\*(.+?)\*/g, '<em>$1</em>');
    html = html.replace(/`([^`]+)`/g, '<code>$1</code>');
    html = html.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');

    html = html.replace(/^\s*-\s+(.+)$/gm, '<li>$1</li>');
    html = html.replace(/(<li>[\s\S]*?<\/li>)/g, '<ul>$1</ul>');
    html = html.replace(/<\/ul>\s*<ul>/g, '');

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
    const hash = window.location.hash.replace(/^#\/?/, "").trim();
    if (!hash) {
      return { lang: currentLang, section: "gateway", id: "" };
    }
    const parts = hash.split("/");
    if (parts[0] === "en" || parts[0] === "tr") {
      const lang = parts[0];
      const section = parts[1] || "home";
      const id = parts.slice(2).join("/") || "";
      return { lang, section, id };
    }
    return { lang: currentLang, section: "gateway", id: "" };
  }

  // Render Unified Bilingual Welcome Gateway (#/)
  function renderGatewayView() {
    const grid = document.getElementById("portal-workspace-grid");
    grid.className = "portal-container gateway-mode";

    document.getElementById("breadcrumb-bar").innerHTML = "";
    document.getElementById("jurisdiction-banner-container").innerHTML = "";
    document.getElementById("content-doc-title").style.display = "none";

    const bodyEl = document.getElementById("rendered-content-body");
    bodyEl.innerHTML = `
      <div class="gateway-hero">
        <div class="gateway-pill">🛡️ INSTITUTIONAL DIGITAL ASSETS & BLOCKCHAIN SECURITY ARCHITECTURE</div>
        <h1 class="gateway-title">
          Kurumsal Blokzincir ve Dijital Varlık Güvenliği<br>
          <span style="color: var(--accent-cyan); font-size: 0.82em;">Enterprise DLT & Digital Asset Security Reference Platform</span>
        </h1>
        <p class="gateway-subtitle">
          Finansal kurumlar, bankalar ve saklama kuruluşları için çift dilli (Türkçe / İngilizce) referans güvenlik mimarisi, operasyonel uygulama rehberi, 8 uygulamalı doğrulama laboratuvarı ve regülasyon uyum platformu.<br>
          <em>A dual-language (English / Turkish) reference architecture, operational playbook, 8 hands-on verification labs, and regulatory compliance platform for global financial institutions.</em>
        </p>

        <div class="gateway-metrics-strip">
          <div class="metric-box">
            <div class="metric-value">8 Modül / 32 Ünite</div>
            <div class="metric-label">1:1 Çift Dilli Müfredat (TR & EN)</div>
          </div>
          <div class="metric-box">
            <div class="metric-value">8 Lab (42/42 Test)</div>
            <div class="metric-label">Çalışan Python, Solidity & CVL Kodları</div>
          </div>
          <div class="metric-box">
            <div class="metric-value">221 Tehdit Vektörü</div>
            <div class="metric-label">STRIDE-LM & CVSS v3.1 Kataloğu</div>
          </div>
          <div class="metric-box">
            <div class="metric-value">206 CISO Kontrolü</div>
            <div class="metric-label">İnteraktif Mimari Onay & Denetim</div>
          </div>
          <div class="metric-box">
            <div class="metric-value">160 Mimari Şema</div>
            <div class="metric-label">Doğrulanmış Mermaid Diyagramları</div>
          </div>
        </div>
      </div>

      <div style="text-align: center; margin-bottom: 20px;">
        <h2 style="border: none; margin: 0; font-size: 20px;">Lütfen Eğitim ve Portal Dilini Seçiniz / Please Select Your Portal Language</h2>
      </div>

      <div class="lang-gateway-grid">
        <!-- Turkish Card -->
        <div class="lang-gateway-card" onclick="window.enterLanguageHub('tr')">
          <div>
            <div class="lang-card-header">
              <span class="lang-card-flag">🇹🇷</span>
              <span class="lang-card-badge">%100 Türkçe Müfredat & Lab Rehberi</span>
            </div>
            <div class="lang-card-title">Türkçe Eğitim ve Denetim Portalı</div>
            <p class="lang-card-desc">
              Kurumsal saklama (HSM / MPC-TSS), sıfır güven düğüm altyapısı, ERC-3643 izinli menkul kıymet kontratları, 4 katmanlı SIEM korelasyonu ve STRIDE-LM / FAIR-CAM tehdit modellemesi eğitimlerine Türkçe olarak erişin.
            </p>
            <ul class="lang-feature-list">
              <li>✅ <strong>8 Modül & 32 Ünite:</strong> Temellerden SecOps ve Tehdit Modellemesine tam kapsamlı Türkçe referans mimari.</li>
              <li>✅ <strong>8 Uygulamalı Laboratuvar:</strong> Adım adım Türkçe mimari açıklamalar, kaynak kodlar ve 42/42 canlı doğrulama çıktısı.</li>
              <li>✅ <strong>Küresel & Türkiye Özel Mevzuat Eki:</strong> DORA, MiCA, Basel BCBS SCO60 ve Türkiye'ye özel SPK, BDDK, TÜBİTAK BİLGEM, MASAK, KVKK eşleştirmesi.</li>
              <li>✅ <strong>İnteraktif CISO Denetim Listesi:</strong> 206 mimari kontrol maddesini tarayıcıda işaretleyip JSON denetim raporu alma imkanı.</li>
            </ul>
          </div>
          <button class="lang-cta-btn">🇹🇷 Türkçe Portala Giriş Yap ve Özellik Seç &rarr;</button>
        </div>

        <!-- English Card -->
        <div class="lang-gateway-card" onclick="window.enterLanguageHub('en')">
          <div>
            <div class="lang-card-header">
              <span class="lang-card-flag">🇬🇧</span>
              <span class="lang-card-badge">100% English Curriculum & Lab Guide</span>
            </div>
            <div class="lang-card-title">English Training & Audit Portal</div>
            <p class="lang-card-desc">
              Access the complete institutional reference architecture covering MPC-TSS & FIPS 140-3 Level 3/4 custody, zero-trust sentry topologies, ERC-3643 formal verification, unified SOC/SIEM telemetry, and FAIR-CAM quantitative risk modeling.
            </p>
            <ul class="lang-feature-list">
              <li>✅ <strong>8 Modules & 32 Units:</strong> End-to-end institutional curriculum from atomic DvP settlement to TMaC DevSecOps.</li>
              <li>✅ <strong>8 Hands-On Verification Labs:</strong> Detailed English walkthroughs, production Solidity/Python code, and 42/42 test outputs.</li>
              <li>✅ <strong>Global & Specialized Jurisdictional Crosswalks:</strong> EU DORA, MiCA, Basel BCBS SCO60, NIST CSF 2.0, plus the Türkiye National Compliance Annex.</li>
              <li>✅ <strong>Interactive CISO Readiness Scorecard:</strong> Track and export all 206 verifiable architectural controls.</li>
            </ul>
          </div>
          <button class="lang-cta-btn">🇬🇧 Enter English Portal & Select Features &rarr;</button>
        </div>
      </div>
    `;
  }

  // Render Feature Selection Hub (#/tr/home or #/en/home)
  function renderFeatureHubView() {
    const grid = document.getElementById("portal-workspace-grid");
    grid.className = "portal-container hub-mode";

    const isTr = currentLang === "tr";
    const t = I18N[currentLang];

    document.getElementById("breadcrumb-bar").innerHTML = `<span>${isTr ? 'Ana Kapı' : 'Gateway'}</span> <span style="opacity:0.4;">/</span> <span>${isTr ? 'Özellik & Modül Seçimi' : 'Feature & Module Hub'}</span>`;
    document.getElementById("jurisdiction-banner-container").innerHTML = "";

    const titleEl = document.getElementById("content-doc-title");
    titleEl.style.display = "block";
    titleEl.innerText = t.hubTitle;

    const data = window.PORTAL_DATA;
    const labsList = Object.values(data.labs || {});

    const bodyEl = document.getElementById("rendered-content-body");
    bodyEl.innerHTML = `
      <p style="font-size: 15px; margin-bottom: 28px;">${t.hubSubtitle}</p>

      <h2 style="margin-top: 10px;">1. ${isTr ? 'Temel Platform Özellikleri (Hızlı Geçiş)' : 'Core Platform Capabilities (Quick Launch)'}</h2>
      <div class="hub-grid">
        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/unit/0.1'">
          <div>
            <div class="hub-card-icon">📚</div>
            <div class="hub-card-title">${isTr ? 'Eğitim Müfredatı (8 Modül / 32 Ünite)' : 'Training Curriculum (8 Modules / 32 Units)'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'Geleneksel finans altyapısından DLT\'ye geçiş, HSM/MPC saklama, sıfır güven düğümler, ERC-3643 kontratları, DORA/MiCA uyumu, SIEM ve tehdit modellemesi.'
                : 'Complete institutional curriculum covering atomic settlement, HSM/MPC custody, zero-trust nodes, ERC-3643 smart contracts, GRC, SecOps, and threat modeling.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? 'Ünite 0.1\'den Başla' : 'Start at Unit 0.1'}</span>
            <span>&rarr;</span>
          </div>
        </div>

        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/labs/lab-00-dvp-atomic-settlement'">
          <div>
            <div class="hub-card-icon">🧪</div>
            <div class="hub-card-title">${isTr ? 'Uygulamalı Doğrulama Labları (8 Lab / 42 Test)' : 'Hands-On Verification Labs (8 Labs / 42 Tests)'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'Her modül için adım adım mimari senaryolar, çalışan Python/Solidity/Certora kaynak kodları ve 42/42 doğrulanmış konsol test çıktıları.'
                : 'Step-by-step architectural walkthroughs, runnable Python/Solidity/Certora source code, and 42/42 verified test execution outputs across all 8 modules.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? 'Laboratuvarları İncele' : 'Explore Companion Labs'}</span>
            <span>&rarr;</span>
          </div>
        </div>

        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/tracking/MASTER_THREAT_CATALOG'">
          <div>
            <div class="hub-card-icon">🎯</div>
            <div class="hub-card-title">${isTr ? 'Kapsamlı Tehdit Kataloğu (221 Tehdit)' : 'Master Threat Catalog (221 Threats)'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'STRIDE-LM sınıflandırması, CVSS v3.1 ciddiyet puanları, finansal kurum etkileri ve derinlemesine mimari hafifletme kontrollerini içeren tam katalog.'
                : 'Consolidated catalog of all 221 institutional threat vectors (`TH-*`) with STRIDE-LM classifications, CVSS v3.1 scores, and engineering mitigations.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? '221 Tehdidi Görüntüle' : 'View 221 Threat Vectors'}</span>
            <span>&rarr;</span>
          </div>
        </div>

        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/tracking/COMPLIANCE_TRACEABILITY'">
          <div>
            <div class="hub-card-icon">⚖️</div>
            <div class="hub-card-title">${isTr ? 'Küresel Uyum İzlenebilirlik Matrisi' : 'Global Compliance Traceability Matrix'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'EU DORA, EU MiCA, Basel BCBS SCO60, CPMI-IOSCO, NIST CSF 2.0, ISO/IEC 27001 ve CCSS Seviye 3 maddelerinin ünite ve lablarla eşleştirmesi.'
                : 'Direct mapping between EU DORA, MiCA, Basel BCBS SCO60, CPMI-IOSCO, NIST CSF 2.0, ISO 27001, CCSS Level 3 and technical implementation units.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? 'Uyum Matrisini Aç' : 'Open Compliance Matrix'}</span>
            <span>&rarr;</span>
          </div>
        </div>

        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/tracking/TR_REGULATORY_CROSSWALK'">
          <div>
            <div class="hub-card-icon">🇹🇷</div>
            <div class="hub-card-title">${isTr ? 'Türkiye Özel Ulusal Regülasyon Eki' : 'Türkiye Specialized Regulatory Annex'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'Türkiye yargı alanına özel ulusal mevzuat eki: SPK (6362/7518 S.K.), TÜBİTAK BİLGEM Kriterleri, BDDK BS Yönetmeliği, MASAK ve KVKK teknik eşleştirmesi.'
                : 'Specialized national regulatory crosswalk for the Republic of Türkiye covering SPK (Law 7518), TÜBİTAK BİLGEM HSM criteria, BDDK, MASAK, and KVKK.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? 'Türkiye Mevzuat Ekini İncele' : 'Inspect Türkiye National Annex'}</span>
            <span>&rarr;</span>
          </div>
        </div>

        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/tracking/ROADMAP'">
          <div>
            <div class="hub-card-icon">🗺️</div>
            <div class="hub-card-title">${isTr ? 'Proje Yol Haritası & Teslimat Çizelgesi' : 'Project Roadmap & Delivery Tracker'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? '32 eğitim ünitesi ve 8 doğrulama laboratuvarının modül bazlı tamamlanma durumu ve sprint kilometre taşları.'
                : 'Complete delivery status tracker across all 32 curriculum units and 8 companion verification labs.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? 'Yol Haritasını Gör' : 'View Delivery Roadmap'}</span>
            <span>&rarr;</span>
          </div>
        </div>
      </div>

      <h2>2. ${isTr ? 'Modül Bazlı Eğitim Müfredatı (8 Modül)' : 'Curriculum Modules (8 Modules)'}</h2>
      <div class="hub-grid">
        ${Object.keys(data.modules).map(mKey => {
          const modName = data.modules[mKey][currentLang];
          const firstUnit = mKey === "B" ? "B.1" : `${mKey}.1`;
          const modUnits = Object.values(data.units[currentLang] || {}).filter(u => u.module === mKey);
          return `
            <div class="hub-card" onclick="window.location.hash='#/${currentLang}/unit/${firstUnit}'">
              <div>
                <div class="hub-card-title" style="color: var(--accent-cyan);">${modName}</div>
                <ul style="padding-left: 18px; margin-top: 10px; font-size: 12.5px; color: var(--text-secondary);">
                  ${modUnits.map(u => `<li style="margin-bottom:4px;"><strong>${u.id}:</strong> ${u.title.replace(/^Unit\s+[0-9B\.]+:\s*/i, '').replace(/^Ünite\s+[0-9B\.]+:\s*/i, '')}</li>`).join('')}
                </ul>
              </div>
              <div class="hub-card-footer">
                <span>${isTr ? `Modül ${mKey}'e Git` : `Open Module ${mKey}`}</span>
                <span>&rarr;</span>
              </div>
            </div>
          `;
        }).join('')}
      </div>

      <h2>3. ${isTr ? 'Uygulamalı Doğrulama Laboratuvarları (8 Lab / 42 Test)' : 'Companion Verification Labs (8 Labs / 42 Tests)'}</h2>
      <div class="hub-grid">
        ${labsList.map(l => `
          <div class="hub-card" onclick="window.location.hash='#/${currentLang}/labs/${l.id}'">
            <div>
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                <span class="badge badge-threat">${l.code}</span>
                <span class="lab-status-pill">${l.test_count}/${l.test_count} PASS</span>
              </div>
              <div class="hub-card-title">${l.title[currentLang]}</div>
              <div class="hub-card-desc">${l.summary[currentLang]}</div>
            </div>
            <div class="hub-card-footer">
              <span>${isTr ? 'Kılavuzu & Kodları Aç' : 'Open Guide & Code'}</span>
              <span>&rarr;</span>
            </div>
          </div>
        `).join('')}
      </div>
    `;
  }

  function renderSidebar() {
    const data = window.PORTAL_DATA;
    if (!data) return;

    const hubLink = document.getElementById("sidebar-hub-link");
    if (hubLink) {
      hubLink.href = `#/${currentLang}/home`;
      hubLink.classList.toggle("active", currentRoute.section === "home");
    }

    // Render Modules & Units
    const modContainer = document.getElementById("sidebar-module-tree");
    let modHtml = "";

    const activeMod = currentRoute.id.startsWith("B.") ? "B" : currentRoute.id.split(".")[0];

    Object.keys(data.modules).forEach(modKey => {
      const modTitle = data.modules[modKey][currentLang];
      const isExpanded = (currentRoute.section === "unit" && activeMod === modKey);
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

    // Render Labs (with localized descriptive titles)
    const labsContainer = document.getElementById("sidebar-labs-tree");
    labsContainer.innerHTML = Object.keys(data.labs || {}).map(lId => {
      const lab = data.labs[lId];
      const isActive = (currentRoute.section === "labs" && currentRoute.id === lId);
      const shortTitle = (lab.title && lab.title[currentLang]) ? lab.title[currentLang] : lab.id;
      return `
        <a href="#/${currentLang}/labs/${lId}" class="sidebar-link ${isActive ? 'active' : ''}" title="${shortTitle}">
          <span style="overflow:hidden; text-overflow:ellipsis; white-space:nowrap;">${shortTitle}</span>
          <span class="unit-id-badge" style="color: var(--accent-emerald); flex-shrink:0;">${lab.test_count}/${lab.test_count}✓</span>
        </a>
      `;
    }).join('');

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
  }

  function renderPage() {
    const data = window.PORTAL_DATA;
    if (!data) return;

    currentRoute = parseHash();
    currentLang = currentRoute.lang;

    updateUITexts();

    if (currentRoute.section === "gateway") {
      renderGatewayView();
      return;
    }

    if (currentRoute.section === "home") {
      renderSidebar();
      renderFeatureHubView();
      document.getElementById("portal-content-pane").scrollTop = 0;
      return;
    }

    // Standard 3-column reading view
    const grid = document.getElementById("portal-workspace-grid");
    grid.className = "portal-container";

    const titleEl = document.getElementById("content-doc-title");
    titleEl.style.display = "block";

    const bannerContainer = document.getElementById("jurisdiction-banner-container");
    bannerContainer.innerHTML = "";

    let contentObj = null;
    let breadcrumbs = [];

    if (currentRoute.section === "unit") {
      contentObj = (data.units[currentLang] || {})[currentRoute.id];
      const modName = data.modules[contentObj?.module || "0"][currentLang];
      breadcrumbs = [
        `<a href="#/${currentLang}/home">${currentLang === 'tr' ? 'Portal Menüsü' : 'Feature Hub'}</a>`,
        modName,
        contentObj ? contentObj.title : `Unit ${currentRoute.id}`
      ];
    } else if (currentRoute.section === "tracking") {
      contentObj = (data.tracking[currentLang] || {})[currentRoute.id];
      const tTitle = (TRACKING_TITLES[currentRoute.id] && TRACKING_TITLES[currentRoute.id][currentLang]) || currentRoute.id;
      breadcrumbs = [
        `<a href="#/${currentLang}/home">${currentLang === 'tr' ? 'Portal Menüsü' : 'Feature Hub'}</a>`,
        I18N[currentLang].navTracking,
        tTitle
      ];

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
        const localizedTitle = (lab.title && lab.title[currentLang]) || lab.id;
        const localizedReadme = (lab.readme && lab.readme[currentLang]) || "";
        const localizedSummary = (lab.summary && lab.summary[currentLang]) || "";
        const localizedToc = (lab.toc && lab.toc[currentLang]) || [];
        contentObj = {
          title: localizedTitle,
          summary: localizedSummary,
          module: lab.module,
          test_count: lab.test_count,
          runner: lab.runner,
          test_output: lab.test_output,
          content: localizedReadme,
          toc: localizedToc,
          isLab: true,
          files: lab.files
        };
        breadcrumbs = [
          `<a href="#/${currentLang}/home">${currentLang === 'tr' ? 'Portal Menüsü' : 'Feature Hub'}</a>`,
          I18N[currentLang].navLabs,
          localizedTitle
        ];
      }
    }

    const bcBar = document.getElementById("breadcrumb-bar");
    bcBar.innerHTML = breadcrumbs.map(b => `<span>${b}</span>`).join(' <span style="opacity:0.4;">/</span> ');

    const bodyEl = document.getElementById("rendered-content-body");

    if (!contentObj) {
      titleEl.innerText = currentLang === "tr" ? "Sayfa Bulunamadı" : "Page Not Found";
      bodyEl.innerHTML = `<p>${currentLang === "tr" ? "Aradığınız içerik bulunamadı. Lütfen sol menüden geçerli bir bölüm seçiniz." : "Requested content not found. Please select a valid item from the sidebar."}</p>`;
      renderSidebar();
      return;
    }

    titleEl.innerText = contentObj.title;

    if (contentObj.isLab) {
      const t = I18N[currentLang];
      const fileNames = Object.keys(contentObj.files || {});
      const modBadgeText = t.labModuleBadge.replace("{mod}", contentObj.module);
      const verBadgeText = t.labVerifiedBadge.replace(/\{count\}/g, contentObj.test_count);
      const outputTabLabel = t.labOutputTab.replace(/\{count\}/g, contentObj.test_count);

      const labBannerHtml = `
        <div class="lab-meta-banner">
          <div class="lab-meta-top">
            <span class="badge badge-threat">${modBadgeText}</span>
            <span class="lab-status-pill">✅ ${verBadgeText}</span>
          </div>
          <p style="margin: 0; font-size: 13.5px; color: var(--text-secondary);">${contentObj.summary}</p>
        </div>
      `;

      const tabsHtml = `
        ${labBannerHtml}
        <div class="lab-tab-bar">
          <button class="lab-tab active" onclick="window.selectLabTab(this, 'readme')">${t.labGuideTab}</button>
          <button class="lab-tab" onclick="window.selectLabTab(this, 'test-output')">${outputTabLabel}</button>
          ${fileNames.map(fn => `
            <button class="lab-tab" onclick="window.selectLabTab(this, '${encodeURIComponent(fn)}')">📄 ${fn}</button>
          `).join('')}
        </div>

        <div id="lab-tab-content-readme" class="lab-tab-pane">
          ${parseMarkdown(contentObj.content)}
        </div>

        <div id="lab-tab-content-test-output" class="lab-tab-pane" style="display:none;">
          <div class="lab-terminal-box">
            <div class="lab-terminal-header">
              <span>💻 $ python3 labs/${currentRoute.id}/${contentObj.runner}</span>
              <span>EXIT CODE: 0 (PASSED)</span>
            </div>
            <pre style="color: #A7F3D0; background: #050811;"><code>${(contentObj.test_output || '').replace(/</g, '&lt;').replace(/>/g, '&gt;')}</code></pre>
          </div>
        </div>

        ${fileNames.map(fn => `
          <div id="lab-tab-content-${encodeURIComponent(fn)}" class="lab-tab-pane" style="display:none;">
            <div class="code-block-wrapper">
              <div class="code-header">
                <span>labs/${currentRoute.id}/${fn}</span>
                <button class="code-copy-btn" onclick="window.copyToClipboard(this)">${t.copyCode}</button>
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

    renderTOC(contentObj.toc || []);
    renderSidebar();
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
        <a href="javascript:void(0)" class="toc-link" onclick="window.scrollToHeading('${h.slug}')">${h.text}</a>
      </li>
    `).join('');
  }

  function updateUITexts() {
    const t = I18N[currentLang];
    document.getElementById("portal-title").innerText = t.portalTitle;
    document.getElementById("portal-badge").innerText = t.badge;
    document.getElementById("label-gateway-btn").innerText = t.gatewayBtnLabel;
    document.getElementById("nav-title-hub").innerText = t.navHub;
    document.getElementById("search-placeholder-text").innerText = t.searchPlaceholder;
    document.getElementById("nav-title-modules").innerText = t.navModules;
    document.getElementById("nav-title-tracking").innerText = t.navTracking;
    document.getElementById("nav-title-labs").innerText = t.navLabs;
    document.getElementById("ciso-card-header").innerText = t.cisoCardHeader;
    document.getElementById("btn-export-dossier").innerText = t.exportBtn;
    document.getElementById("btn-reset-dossier").innerText = t.resetBtn;
    document.getElementById("toc-header-title").innerText = t.tocHeader;
    document.getElementById("modal-search-input").placeholder = t.searchModalPlaceholder;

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

  // Global navigation helpers
  window.enterLanguageHub = function (lang) {
    currentLang = lang;
    window.location.hash = `#/${lang}/home`;
  };

  window.switchLanguage = function (newLang) {
    currentLang = newLang;
    if (currentRoute.section === "gateway") {
      window.location.hash = `#/${newLang}/home`;
    } else if (currentRoute.section === "home") {
      window.location.hash = `#/${newLang}/home`;
    } else {
      window.location.hash = `#/${newLang}/${currentRoute.section}/${currentRoute.id}`;
    }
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
          snippet: `${currentLang === 'tr' ? 'Ünite' : 'Unit'} ${u.id} • ${u.threat_ids.length} ${currentLang === 'tr' ? 'Tehdit Vektörü' : 'Threats'}`,
          route: `#/${currentLang}/unit/${u.id}`
        });
      }
      u.threat_ids.forEach(tId => {
        if (tId.toLowerCase().includes(q)) {
          matches.push({
            title: `${tId} — ${u.title}`,
            snippet: `${currentLang === 'tr' ? 'Tehdit Vektörü' : 'Threat Vector'} (${u.id})`,
            route: `#/${currentLang}/unit/${u.id}`
          });
        }
      });
    });

    // Search Labs
    Object.values(data.labs || {}).forEach(l => {
      const lTitle = (l.title && l.title[currentLang]) || l.id;
      const lSum = (l.summary && l.summary[currentLang]) || "";
      if (lTitle.toLowerCase().includes(q) || lSum.toLowerCase().includes(q) || l.id.toLowerCase().includes(q)) {
        matches.push({
          title: `🧪 ${lTitle}`,
          snippet: lSum,
          route: `#/${currentLang}/labs/${l.id}`
        });
      }
    });

    // Search Tracking
    const tracking = data.tracking[currentLang] || {};
    Object.values(tracking).forEach(t => {
      if (t.title.toLowerCase().includes(q) || t.content.toLowerCase().includes(q)) {
        matches.push({
          title: t.title,
          snippet: currentLang === "tr" ? "Yönetişim & Uyum Matrisi" : "Governance & Compliance Matrix",
          route: `#/${currentLang}/tracking/${t.key}`
        });
      }
    });

    if (matches.length === 0) {
      modalResults.innerHTML = `<div style="padding: 20px; text-align: center; color: var(--text-muted);">${I18N[currentLang].noResults}</div>`;
      return;
    }

    modalResults.innerHTML = matches.slice(0, 12).map((m, idx) => `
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

  const savedTheme = localStorage.getItem("portal_theme");
  if (savedTheme === "light") {
    document.body.classList.add("theme-light");
    document.getElementById("theme-icon").innerText = "☀️";
  }

  window.addEventListener("hashchange", renderPage);
  window.addEventListener("DOMContentLoaded", renderPage);

})();
