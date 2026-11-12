/**
 * Enterprise DLT & Digital Asset Security Portal Application
 * Unified Bilingual Gateway (#/), Feature Hub (#/tr/home & #/en/home),
 * Executive CISO Audit & Regulatory Dashboard (#/tr/dashboard & #/en/dashboard),
 * C-Level Strategic Suite (#/tr/executive/* & #/en/executive/*),
 * Certification Exam Engine (#/tr/exam & #/en/exam),
 * Zero-Dependency Markdown Parser, Live SVG Mermaid Engine & Lab Explorer
 */

(function () {
  'use strict';

  const MODULE_STANDARDS = {
    "0": { en: "Basel BCBS SCO60 & CPMI-IOSCO PFMI", tr: "Basel BCBS SCO60 ve CPMI-IOSCO PFMI" },
    "1": { en: "EU DORA Art. 9 & NIST CSF 2.0 (PR.AC, PR.DS)", tr: "AB DORA Md. 9 ve NIST CSF 2.0" },
    "2": { en: "CCSS Level 3, FIPS 140-3 L3/L4 & TÜBİTAK BİLGEM", tr: "CCSS Seviye 3, FIPS 140-3 L3/L4 ve TÜBİTAK BİLGEM" },
    "3": { en: "EU DORA Art. 9/11, EIP-3076 & BDDK IS Reg. Art. 9/10/33", tr: "AB DORA Md. 9/11, EIP-3076 ve BDDK BS Yön. Md. 9/10/33" },
    "4": { en: "ERC-3643, EU MiCA Title III/IV, Hague PRIMA & KVKK Art. 7", tr: "ERC-3643, AB MiCA Başlık III/IV, Lahey PRIMA ve KVKK Md. 7" },
    "5": { en: "EU DORA Art. 26 (TLPT/TIBER-EU), GDPR Art. 17 & SPK Law 7518", tr: "AB DORA Md. 26 (TLPT/TIBER-EU), GDPR Md. 17 ve SPK 7518 S.K." },
    "6": { en: "EU DORA Art. 10/17, ERC-7265 & MASAK Law 5549 / Comm. 21", tr: "AB DORA Md. 10/17, ERC-7265 ve MASAK 5549 S.K. / 21 Nolu Tebliğ" },
    "B": { en: "EU DORA Art. 8, Basel BCBS SCO60 VaR 99% & CPMI-IOSCO", tr: "AB DORA Md. 8, Basel BCBS SCO60 VaR %99 ve CPMI-IOSCO" }
  };

  const I18N = {
    tr: {
      portalTitle: "Enterprise DLT Security",
      badge: "Kurumsal v2.0",
      gatewayBtnLabel: "Ana Sayfa / Dil Seçimi",
      navHub: "🏠 Ana Sayfa",
      navDashboard: "📊 CISO Uyum & Denetim Panosu",
      searchPlaceholder: "221 tehdit, 206 kontrol veya 8 lab içinde ara... (⌘K)",
      cisoHeaderScore: "{done} / {total} Kontrol (%{pct})",
      navModules: "📚 Modüller (32 Ünite)",
      navTracking: "⚖️ Yönetişim, Katalog & Uyum",
      navLabs: "🧪 Laboratuvarlar (8 Lab)",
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
      hubSubtitle: "İlgilenmek istediğiniz eğitim modülünü, uygulamalı doğrulama laboratuvarını veya regülasyon/tehdit matrisini aşağıdan seçerek ilerleyebilirsiniz.",
      dashTitle: "CISO & Yönetim Kurulu Uyum Denetim Panosu",
      dashSubtitle: "206 mimari kontrolün küresel standartlar ve Türkiye Ulusal Eki bazında gerçek zamanlı uyum takibi, boşluk analizi ve resmi denetçi raporu.",
      filterAll: "Tüm Standartlar (206 Kontrol)",
      filterDora: "EU DORA (BİT Riski & Dayanıklılık)",
      filterMica: "EU MiCA (Saklama & İzahname)",
      filterBasel: "Basel BCBS SCO60 (İhtiyati Sermaye)",
      filterCcss: "CCSS Seviye 3 (Anahtar Güvenliği)",
      filterIsoNist: "ISO 27001 & NIST CSF 2.0",
      filterTurkey: "🇹🇷 Türkiye Ulusal Eki (SPK / BDDK / TÜBİTAK / MASAK / KVKK)",
      kpiOverall: "Genel Uyum Skoru",
      kpiApproved: "Onaylanan Kontroller",
      kpiOpenGaps: "Açık Kalan Boşluklar (Gaps)",
      kpiFrameworks: "Kapsanan Standartlar",
      gapSectionTitle: "Açık Kalan Kontrol Boşlukları & Doğrudan Onay",
      gapSearchPlaceholder: "Açık kontroller içinde filtrele...",
      printReportBtn: "🖨️ Resmi Denetçi Dosyasını Yazdır (PDF)",
      signAllBtn: "✅ Tümünü Onayla (Simülasyon)",
      moduleProgressTitle: "Modül Bazlı Hazırlık Durumu",
      navExam: "🎓 Sınav & Değerlendirme Merkezi",
      navGlossary: "📖 Kısaltmalar & Sözlük",
      navExecutive: "👔 Yönetici Paketi & Karar Ağaçları",
      unitQuizTitle: "🎯 Ünite Değerlendirme Soruları (Knowledge Check)",
      unitQuizSubtitle: "Bu ünitedeki temel mimari kararları ve regülasyon kontrollerini anında test edin.",
      examTitle: "Sınav & Değerlendirme Merkezi",
      examSubtitle: "Modül sonu bitirme sınavlarını tamamlayarak yetkinliğinizi doğrulayın, ardından Nihai Sertifikasyon Sınavına girin.",
      submitExamBtn: "🎯 Sınavı Tamamla ve Sonucu Değerlendir",
      printCertBtn: "📜 Başarı Sertifikasını Yazdır / İndir (PDF)",
      examPassAlert: "🎉 Tebrikler! Kurumsal Blokzincir Güvenlik Mimarı Sertifikasını almaya hak kazandınız.",
      examFailAlert: "⚠️ Sınav tamamlandı ancak başarı barajına (%75) ulaşılamadı. Lütfen ilgili üniteleri tekrar inceleyiniz."
    },
    en: {
      portalTitle: "Enterprise DLT Security",
      badge: "Institutional v2.0",
      gatewayBtnLabel: "Gateway / Language",
      navHub: "🏠 Main Page",
      navDashboard: "📊 CISO Aud. & Reg. Dashboard",
      navExam: "🎓 Assessment & Exam Center",
      navGlossary: "📖 Acronyms & Glossary",
      navExecutive: "👔 Executive Suite & Decision Trees",
      unitQuizTitle: "🎯 Unit Knowledge Check",
      unitQuizSubtitle: "Instantly test your grasp of this unit's core architectural and regulatory controls.",
      searchPlaceholder: "Search 221 threats, 206 controls, or 8 labs... (⌘K)",
      cisoHeaderScore: "{done} / {total} Controls ({pct}%)",
      navModules: "📚 Modules (32 Units)",
      navTracking: "⚖️ Governance, Catalog & Compliance",
      navLabs: "🧪 Labs (8 Labs)",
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
      hubSubtitle: "Select the curriculum track, hands-on verification lab, threat catalog, or regulatory compliance matrix you wish to explore below.",
      dashTitle: "Executive CISO & Board Audit Readiness Dashboard",
      dashSubtitle: "Real-time compliance tracking across 206 architectural controls mapped to international frameworks and the Türkiye National Compliance Annex.",
      filterAll: "All Standards (206 Controls)",
      filterDora: "EU DORA (ICT Resilience)",
      filterMica: "EU MiCA (Custody & Disclosure)",
      filterBasel: "Basel BCBS SCO60 (Prudential Capital)",
      filterCcss: "CCSS Level 3 (Key Security)",
      filterIsoNist: "ISO 27001 & NIST CSF 2.0",
      filterTurkey: "🇹🇷 Türkiye National Annex (SPK / BDDK / TÜBİTAK / MASAK)",
      kpiOverall: "Overall Readiness Score",
      kpiApproved: "Approved Controls",
      kpiOpenGaps: "Open Control Gaps",
      kpiFrameworks: "Regulatory Frameworks",
      gapSectionTitle: "Open Control Gaps & Direct Sign-Off",
      gapSearchPlaceholder: "Filter open controls...",
      printReportBtn: "🖨️ Print Executive Audit Dossier (PDF)",
      signAllBtn: "✅ Sign All (Simulation)",
      moduleProgressTitle: "Module-by-Module Readiness Breakdown",
      examTitle: "Assessment & Certification Exam Center",
      examSubtitle: "Complete the Module End Exams for each curriculum module, then take the Final Security Architect Certification Exam.",
      submitExamBtn: "🎯 Submit & Grade Architectural Exam",
      printCertBtn: "📜 Print Official Certificate of Competence (PDF)",
      examPassAlert: "🎉 Congratulations! You have successfully passed and earned the Certificate of Architectural Competence.",
      examFailAlert: "⚠️ Exam completed, but score fell below the 75% passing threshold. Please review the highlighted units."
    }
  };

  const TRACKING_TITLES = {
    MASTER_THREAT_CATALOG: { tr: "Kapsamlı Tehdit Kataloğu (221 Tehdit)", en: "Master Threat Catalog (221 Threats)" },
    TR_REGULATORY_CROSSWALK: { tr: "🇹🇷 Türkiye Özel Regülasyon Eşleştirmesi", en: "🇹🇷 Türkiye Specialized Regulatory Crosswalk" },
    COMPLIANCE_TRACEABILITY: { tr: "Küresel Uyum İzlenebilirlik Matrisi", en: "Global Compliance Traceability Matrix" },
    ROADMAP: { tr: "Proje Yol Haritası ve Teslimat Takibi", en: "Project Roadmap & Delivery Tracker" }
  };

  const EXECUTIVE_TITLES = {
    EXECUTIVE_BRIEFING: { tr: "👔 Yönetim Kurulu Bilgilendirme Raporu", en: "👔 Executive Board Briefing" },
    ARCHITECTURE_DECISION_FRAMEWORKS: { tr: "🌳 Mimari Karar Ağaçları & Matrisler", en: "🌳 Architecture Decision Frameworks" },
    INCIDENT_RESPONSE_GOLDEN_HOUR: { tr: "⚡ Olay Müdahale 'Altın Saat' Kılavuzu", en: "⚡ Incident Response 'Golden Hour' Runbook" }
  };

  // 8 Scenario-Based Architectural Exam Questions
  const EXAM_QUESTIONS = [
    {
      id: "Q1",
      module: "0",
      tr_scenario: "Senaryo 1 (Modül 0): Heterojen blokzincir ağları üzerinden iki banka arasında atomik DvP takası gerçekleştirilecektir. Bacak desenkronizasyonu (TH-01.1) ve likidite kilitleme (griefing) riskini önlemek için hangi mimari kurgulanmalıdır?",
      en_scenario: "Scenario 1 (Module 0): An atomic DvP settlement is executed between two banks across heterogeneous DLT networks. Which architecture strictly prevents leg desynchronization (TH-01.1) and pre-settlement liquidity griefing (TH-01.3)?",
      options: [
        { key: "A", tr: "Olasılıksal Nakamoto konsensüsüyle 6 blok beklemek.", en: "Relying on probabilistic Nakamoto consensus with 6 block confirmations." },
        { key: "B", tr: "CPMI-IOSCO İlke 8 uyarınca iki aşamalı taahhüt (2PC) kriptografik emanet ve deterministik zaman aşımı iadesi (auto-refund) uygulamak.", en: "Deploying a Two-Phase Commit (2PC) cryptographic escrow with deterministic timeout auto-refunds under CPMI-IOSCO Principle 8.", correct: true },
        { key: "C", tr: "Doğrulanmamış merkezi bir köprü sunucusu kullanmak.", en: "Using an unauthenticated centralized relayer server." },
        { key: "D", tr: "Önce nakit bacağını transfer edip karşı tarafın tahvili göndermesini beklemek.", en: "Settling the cash leg first and waiting for the counterparty off-chain." }
      ],
      tr_rationale: "Doğru Cevap: B. DvP Model 1 iki aşamalı taahhüt (2PC) hem tahvil hem nakit bacağını aynı anda kilitler; karşı taraf süresinde fonlama yapmazsa CPMI-IOSCO İlke 8 otomatik iadeyi tetikleyerek griefing saldırısını engeller.",
      en_rationale: "Correct: B. Two-Phase Commit locks both legs simultaneously in escrow, and CPMI-IOSCO Principle 8 timeout auto-refund automatically claws back assets if counterparty defaults."
    },
    {
      id: "Q2",
      module: "1",
      tr_scenario: "Senaryo 2 (Modül 1): BFT konsensüsünde (N = 3f + 1) ele geçirilmiş bir doğrulayıcı aynı blok yüksekliğinde iki farklı blok özetini imzalar (TH-03.1 Çift İmza). Küme güvenliği nasıl korunur?",
      en_scenario: "Scenario 2 (Module 1): In a BFT consensus cluster (N = 3f + 1), a compromised validator signs two conflicting block proposals at the same height (TH-03.1 Double Signing). How does the cluster preserve Byzantine fault tolerance?",
      options: [
        { key: "A", tr: "Ağ otomatik olarak iki ayrı çatala bölünür.", en: "The network forks automatically into two competing sovereign chains." },
        { key: "B", tr: "Düğümler ilk gelen teklifi kabul eder, kanıt üretmez.", en: "Nodes accept the first message and ignore the second without evidence." },
        { key: "C", tr: "Dürüst düğümler iki çelişkili imzayı birleştirerek EquivocationProof kanıtı üretir, blokları reddeder ve saldırganı ihraç eder (slashing).", en: "Honest nodes combine conflicting signatures into an EquivocationProof, reject both blocks, and execute automated slashing and eviction.", correct: true },
        { key: "D", tr: "Blok gaz limitini artırarak iki teklifi de işler.", en: "The proposer increases block gas limits to process both transactions." }
      ],
      tr_rationale: "Doğru Cevap: C. QBFT mimarisinde çift oy kullanıldığı an kriptografik hile kanıtı üretilir ve saldırgan doğrulayıcı kümesinden derhal ihraç edilir.",
      en_rationale: "Correct: C. In QBFT, equivocation produces an irrefutable cryptographic fraud proof that slashes and blacklists the rogue validator."
    },
    {
      id: "Q3",
      module: "2",
      tr_scenario: "Senaryo 3 (Modül 2): Bankanın ara katman API sunucusu ele geçirilmiş ve alıcı adresini saldırgan cüzdanıyla değiştirmiştir (TH-02.4). MPC kümesinin bu sahte işlemi imzalaması nasıl engellenir?",
      en_scenario: "Scenario 3 (Module 2): The bank's core middleware API is compromised, altering the beneficiary address in transit (TH-02.4). What prevents the MPC cluster from signing this fraudulent transaction?",
      options: [
        { key: "A", tr: "API sunucusuna karmaşık bir şifre koymak.", en: "Setting a complex password on the API server." },
        { key: "B", tr: "Hazine yetkilisinin FIDO2 donanım anahtarı üzerinde EIP-712 niyet imzası atmasını ve Politika Motorunun bunu bağımsız doğrulamasını zorunlu tutmak.", en: "Enforcing end-to-end cryptographic intent binding where a treasury officer signs structured EIP-712 data on a physical FIDO2 hardware token.", correct: true },
        { key: "C", tr: "MPC anahtar paylarını standart bir sanal sunucuda tutmak.", en: "Storing the MPC private key in a standard cloud virtual machine." },
        { key: "D", tr: "Ham işlem özetlerini API'den geldiği gibi körlemesine imzalamak.", en: "Blind-signing transaction hashes directly inside the middleware." }
      ],
      tr_rationale: "Doğru Cevap: B. Uçtan uca niyet bağlama (Intent Binding), insan onayını ara katmandan bağımsız olarak kriptografik şekilde işlem alanlarına bağlar.",
      en_rationale: "Correct: B. Cryptographic intent binding guarantees that middleware cannot alter fields without invalidating the officer's hardware signature."
    },
    {
      id: "Q4",
      module: "3",
      tr_scenario: "Senaryo 4 (Modül 3): Doğrulayıcı düğüm failover geçişi yaparken pasif yedek düğümün daha önce imzalanmış bir blok yüksekliğini tekrar imzalayıp ceza alması (TH-34.1) nasıl önlenir?",
      en_scenario: "Scenario 4 (Module 3): During an active-passive validator failover, what mechanism guarantees the standby node cannot re-sign a previously committed height, preventing slashing (TH-34.1)?",
      options: [
        { key: "A", tr: "Donanımsal sayaç olmaksızın işletim sistemi saatine (NTP) güvenmek.", en: "Relying on system NTP clock synchronization without hardware counters." },
        { key: "B", tr: "EIP-3076 uyumlu donanım monotonik sayaç veritabanı kullanarak kaydedilen son yükseklik ve altındaki imza isteklerini donanımsal reddetmek.", en: "Enforcing an EIP-3076 compliant monotonic counter database that refuses to sign any height less than or equal to the recorded high-water mark.", correct: true },
        { key: "C", tr: "Her iki düğümü aynı anda yeniden başlatmak.", en: "Rebooting both nodes simultaneously." },
        { key: "D", tr: "Geçiş sırasında Sentry güvenlik duvarını devre dışı bırakmak.", en: "Disabling the Sentry node firewall during failover." }
      ],
      tr_rationale: "Doğru Cevap: B. EIP-3076 monotonik sayaç koruması, geçmişe dönük (rewind) veya aynı yükseklikte mükerrer imza isteklerini fail-closed kuralıyla engeller.",
      en_rationale: "Correct: B. EIP-3076 monotonic databases strictly enforce high-water mark invariants across node restarts and failovers."
    },
    {
      id: "Q5",
      module: "4",
      tr_scenario: "Senaryo 5 (Modül 4): ERC-3643 izinli menkul kıymet sözleşmesinde harici modüler uyum kancasındaki bir hatanın veya sonsuz döngünün tüm takas defterini kilitlemesi (TH-41.4) nasıl engellenir?",
      en_scenario: "Scenario 5 (Module 4): In an ERC-3643 permissioned token, what architectural safeguard prevents a bloated or rogue compliance hook from freezing the settlement ledger (TH-41.4)?",
      options: [
        { key: "A", tr: "Tüm uyum kontrollerini kaldırıp standart ERC-20 kullanmak.", en: "Removing all compliance checks and using standard ERC-20." },
        { key: "B", tr: "Dış uyum çağrılarını (canTransfer) 50.000 gaz sınırı ile izole etmek ve EIP-1153 geçici depolama mutex'i kullanmak.", en: "Sandboxing external compliance calls with a strict 50,000 gas cap and deploying EIP-1153 transient storage reentrancy mutexes.", correct: true },
        { key: "C", tr: "Uyum kontrollerinde sınırsız gaza izin vermek.", en: "Allowing infinite gas consumption on verification callbacks." },
        { key: "D", tr: "Token bakiyelerini halka açık ve şifresiz yayınlamak.", en: "Making token balances public and unencrypted on-chain." }
      ],
      tr_rationale: "Doğru Cevap: B. 50k gaz sınırlı sandbox (Gaz İzolasyonu), dış kancaların işlem gazını tüketerek defteri kilitlemesini (Gas Griefing) kesin olarak engeller.",
      en_rationale: "Correct: B. Capping external staticcalls at 50,000 gas isolates the core token ledger from rogue or failing compliance contracts."
    },
    {
      id: "Q6",
      module: "5",
      tr_scenario: "Senaryo 6 (Modül 5): Sıfır Bilgi Rezerv Kanıtı (ZK-PoR) motorunda kötü niyetli bir operatörün toplam yükümlülüğü düşük göstermek için negatif bakiyeli sahte hesap eklemesi (TH-54.1) nasıl önlenir?",
      en_scenario: "Scenario 6 (Module 5): In a Zero-Knowledge Proof-of-Reserve (ZK-PoR) architecture, what critical constraint prevents an insolvent operator from executing a negative-balance underflow fraud (TH-54.1)?",
      options: [
        { key: "A", tr: "Denetçiden Excel tablolarını manuel incelemesini istemek.", en: "Asking the auditor to manually inspect spreadsheet entries." },
        { key: "B", tr: "Merkle Toplam Ağacındaki her yaprak ve düğümde negatif olmama menzil ispatlarını (0 <= v_i < 2^64) kriptografik olarak zorunlu tutmak.", en: "Enforcing strict non-negativity 64-bit unsigned range checks (0 <= v_i < 2^64) on every leaf and node during Merkle Sum Tree generation.", correct: true },
        { key: "C", tr: "Tüm müşteri veritabanını açık metin olarak blokzincirine yazmak.", en: "Publishing the complete customer database openly on the blockchain." },
        { key: "D", tr: "Özel anahtarları ortak ağ paylaşımlarında saklamak.", en: "Storing private keys on shared network file systems." }
      ],
      tr_rationale: "Doğru Cevap: B. 64-bit işaretsiz tam sayı menzil kontrolü, negatif bakiye hilesini engelleyerek matematiksel rezerv yeterliliğini garanti eder.",
      en_rationale: "Correct: B. Non-negativity range constraints guarantee that total liabilities represent the true sum of all non-negative individual deposits."
    },
    {
      id: "Q7",
      module: "6",
      tr_scenario: "Senaryo 7 (Modül 6): Ele geçirilmiş tek bir yönetici anahtarının kurumsal takası kasten dondurmasını (TH-63.1) engellemek için devre kesiciler nasıl kurgulanmalıdır?",
      en_scenario: "Scenario 7 (Module 6): What prevents a compromised administrative private key from maliciously weaponizing emergency pause() circuit breakers to disrupt bank clearing (TH-63.1)?",
      options: [
        { key: "A", tr: "Tek bir operasyonel yönetici anahtarına güvenmek.", en: "Relying on a single operational admin key." },
        { key: "B", tr: "ERC-7265 çıkış hız sınırları ile otomatik devre kesici tetiklemek ve yeniden açılış için 2/3 bölgesel çoğunluk ile matematiksel temizlenme ispatı aramak.", en: "Enforcing automated ERC-7265 rate limiters and requiring a multi-region 2-of-3 micro-quorum (EU, US, APAC) plus mathematical proof of eradication to unpause.", correct: true },
        { key: "C", tr: "Tüm devre kesicileri devreden çıkarmak.", en: "Disabling all circuit breakers completely." },
        { key: "D", tr: "İşlem havuzundaki herhangi bir düğümün sistemi yetkisiz açmasına izin vermek.", en: "Allowing any node in the mempool to unpause without authorization." }
      ],
      tr_rationale: "Doğru Cevap: B. Çok bölgeli 2/3 karar çoğunluğu ve temizlenme ispatı (Assets >= Liabilities), tek anahtar istismarını engeller.",
      en_rationale: "Correct: B. Multi-region quorums and invariant eradication proofs prevent unilateral administrative disruption and premature unpausing."
    },
    {
      id: "Q8",
      module: "B",
      tr_scenario: "Senaryo 8 (Bonus Modül): Basel Komitesi BCBS SCO60 standartlarına göre tokenize edilmiş bir devlet tahvilinde Lahey PRIMA uygulanacak hukuk üstverisi eksikse ne olur?",
      en_scenario: "Scenario 8 (Bonus Module): Under Basel Committee BCBS SCO60 standards, what consequence occurs if a tokenized bond lacks unconditional legal settlement finality under Hague PRIMA choice-of-law?",
      options: [
        { key: "A", tr: "Otomatik olarak %0 risk ağırlıklı egemen muafiyeti kazanır.", en: "It receives an automatic 0% risk weight sovereign exemption." },
        { key: "B", tr: "Grup 1a kapsamından çıkarılarak Grup 2 sınıfına alınır ve cezai %1250 risk ağırlığına (bire bir %100 sermaye kesintisi) tabi tutulur.", en: "It is reclassified from Group 1a to Group 2, triggering a punitive 1250% risk weight (dollar-for-dollar 100% capital deduction).", correct: true },
        { key: "C", tr: "Tahvil teminatsız bir perakende kripto varlığa dönüştürülür.", en: "The bond is converted into an unbacked retail cryptocurrency." },
        { key: "D", tr: "Basel kuralları dağıtık defter teknolojilerine uygulanmaz.", en: "Basel capital rules do not apply to distributed ledgers." }
      ],
      tr_rationale: "Doğru Cevap: B. BCBS SCO60.3 uyarınca hukuki kesinlik sağlanamazsa varlık doğrudan Grup 2'ye düşer ve %1250 cezai risk ağırlığı uygulanır.",
      en_rationale: "Correct: B. Failure of legal settlement finality forces reclassification to Group 2 with a 1250% risk weight."
    }
  ];

  let currentLang = "en";
  let currentRoute = { lang: "en", section: "gateway", id: "" };
  let currentDashboardFilter = "ALL";
  let cisoState = {};
  let examAnswers = {};
  let examResult = null;

  // Unit Knowledge Check & Module End Exam State
  let unitQuizAnswers = {}; // { "0.1": { "u01_q1": "A" } }
  let moduleExamAnswers = {}; // { "0": { "m0_q1": "A" } }
  let moduleExamResults = {}; // { "0": { score: 100, correct: 4, total: 4, passed: true } }
  let activeExamTab = "modules"; // "modules" | "final"
  let activeModuleExamKey = null; // null | "0" | "1" ... | "B"
  let currentGlossaryCategory = "all";
  let currentGlossarySearch = "";

  try {
    const saved = localStorage.getItem("ciso_audit_state");
    if (saved) cisoState = JSON.parse(saved);
    const savedUq = localStorage.getItem("ebc_unit_quizzes");
    if (savedUq) unitQuizAnswers = JSON.parse(savedUq);
    const savedMe = localStorage.getItem("ebc_module_exams");
    if (savedMe) {
      const parsedMe = JSON.parse(savedMe);
      moduleExamAnswers = parsedMe.answers || {};
      moduleExamResults = parsedMe.results || {};
    }
  } catch (e) {
    cisoState = {};
  }

  function getControlFrameworks(modKey, unitId) {
    const fw = ["ALL"];
    if (["1", "3", "5", "6", "B"].includes(modKey)) fw.push("DORA");
    if (["2", "4", "5"].includes(modKey)) fw.push("MICA");
    if (["0", "5", "B"].includes(modKey)) fw.push("BASEL");
    if (["2"].includes(modKey)) fw.push("CCSS");
    if (["1", "2", "3", "6"].includes(modKey)) fw.push("ISO_NIST");
    if (["0.4", "2.1", "2.4", "5.4", "2.2", "2.3", "3.3", "1.4", "3.1", "3.2", "5.3", "6.2", "4.1", "4.4", "0.1"].includes(unitId)) {
      fw.push("TURKEY");
    }
    return fw;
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

    window.__MERMAID_SOURCES = window.__MERMAID_SOURCES || {};
    codeBlocks.forEach((cb, idx) => {
      if (cb.lang === "mermaid") {
        window.__MERMAID_SOURCES[idx] = cb.code;
        const safeEscaped = cb.code.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
        html = html.replace(`###CODE_BLOCK_${idx}###`, `
          <div class="mermaid-diagram-card">
            <div class="mermaid-header">
              <span>📐 ${currentLang === 'tr' ? 'Mimari Şema (Mermaid)' : 'Architecture Diagram (Mermaid)'}</span>
              <button class="code-copy-btn" onclick="window.copyDiagramSource(this, ${idx})">${I18N[currentLang].copyCode}</button>
            </div>
            <pre class="mermaid-source" style="display:none;" id="mermaid-src-${idx}">${safeEscaped}</pre>
            <div class="mermaid-visual-render" id="mermaid-render-${idx}"></div>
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

    // Tables (Fixed greedy line matching + Readable Threat Matrix Card Layout)
    html = html.replace(/^(\|[^\n]+\|)\n(\|[-: |\t]+\|)\n((?:\|[^\n]+\|(?:\n|$))+)/gm, function (match, headerLine, sepLine, rows) {
      const splitRow = (line) => {
        const trimmed = line.trim().replace(/^\|/, '').replace(/\|$/, '');
        return trimmed.split('|').map(c => c.trim());
      };
      const headerCells = splitRow(headerLine);
      const rowLines = rows.trim().split('\n').filter(r => r.trim().startsWith('|'));

      const isThreatMatrix = headerCells.length >= 5 && rowLines.some(r => /\*\*TH-[A-Z0-9.\-]+\*\*/.test(r));

      if (isThreatMatrix) {
        const impactLabel = headerCells[2] || (currentLang === 'tr' ? 'Finans Kurumuna Etkisi' : 'Institutional Impact');
        const mitigationLabel = headerCells[3] || (currentLang === 'tr' ? 'Teknik Önlem ve Kontrol' : 'Technical Mitigation');
        const regLabel = headerCells[4] || (currentLang === 'tr' ? 'Regülasyon' : 'Regulatory Mapping');

        const cardsHtml = rowLines.map(row => {
          const cols = splitRow(row);
          const idHtml = (cols[0] || '').replace(/\*\*(TH-[A-Z0-9.\-]+)\*\*/g, '<span class="badge badge-threat">$1</span>');
          const vectorHtml = (cols[1] || '').replace(/\*\*(.+?)\*\*/g, '$1');
          const impactHtml = cols[2] || '';
          const mitigationHtml = cols[3] || '';
          const regHtml = cols[4] || '';

          return `
            <div class="threat-matrix-card">
              <div class="threat-card-header">
                <div class="threat-card-title-group">
                  ${idHtml}
                  <span class="threat-card-vector">${vectorHtml}</span>
                </div>
                ${regHtml ? `<span class="threat-card-reg" title="${regLabel}">⚖️ ${regHtml}</span>` : ''}
              </div>
              <div class="threat-card-grid">
                <div class="threat-card-col impact">
                  <div class="threat-card-col-label">⚠️ ${impactLabel}</div>
                  <div class="threat-card-col-body">${impactHtml}</div>
                </div>
                <div class="threat-card-col mitigation">
                  <div class="threat-card-col-label">🛡️ ${mitigationLabel}</div>
                  <div class="threat-card-col-body">${mitigationHtml}</div>
                </div>
              </div>
            </div>
          `;
        }).join('');

        return `<div class="threat-matrix-list">${cardsHtml}</div>`;
      }

      const headers = headerCells.map(c => `<th>${c}</th>`).join('');
      const rowList = rowLines.map(row => {
        const cells = splitRow(row).map(c => {
          let cell = c;
          cell = cell.replace(/\*\*(TH-[A-Z0-9.\-]+)\*\*/g, '<span class="badge badge-threat">$1</span>');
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
          Enterprise DLT & Digital Asset Security Reference Platform<br>
          <span style="color: var(--accent-cyan); font-size: 0.82em;">Kurumsal Blokzincir ve Dijital Varlık Güvenliği</span>
        </h1>
        <p class="gateway-subtitle">
          A dual-language (English / Turkish) reference architecture, operational playbook, 8 hands-on verification labs, and regulatory compliance platform for global financial institutions.<br>
          <em>Finansal kurumlar, bankalar ve saklama kuruluşları için çift dilli (İngilizce / Türkçe) referans güvenlik mimarisi, operasyonel uygulama rehberi, 8 uygulamalı doğrulama laboratuvarı ve regülasyon uyum platformu.</em>
        </p>

        <div class="gateway-metrics-strip">
          <div class="metric-box">
            <div class="metric-value">8 Modules / 32 Units</div>
            <div class="metric-label">1:1 Dual-Language Curriculum (EN & TR)</div>
          </div>
          <div class="metric-box">
            <div class="metric-value">8 Labs (42/42 Tests)</div>
            <div class="metric-label">Executable Python, Solidity & CVL Code</div>
          </div>
          <div class="metric-box">
            <div class="metric-value">221 Threat Vectors</div>
            <div class="metric-label">STRIDE-LM & CVSS v3.1 Catalog</div>
          </div>
          <div class="metric-box">
            <div class="metric-value">206 CISO Controls</div>
            <div class="metric-label">Interactive Sign-Off & Audit Scoring</div>
          </div>
          <div class="metric-box">
            <div class="metric-value">388 Diagrams</div>
            <div class="metric-label">Verified Mermaid Architecture Flows</div>
          </div>
        </div>
      </div>

      <div style="text-align: center; margin-bottom: 20px;">
        <h2 style="border: none; margin: 0; font-size: 20px;">Please Select Your Portal Language / Lütfen Eğitim ve Portal Dilini Seçiniz</h2>
      </div>

      <div class="lang-gateway-grid">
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
              <li>✅ <strong>Executive & C-Level Suite:</strong> Board briefing presentation, architecture decision trees, and Incident Response Golden Hour runbook.</li>
              <li>✅ <strong>CISO Audit Dashboard & Exam:</strong> 206 verifiable controls, regulatory crosswalks, unit quizzes, module exams, and certification.</li>
            </ul>
          </div>
          <button class="lang-cta-btn">🇬🇧 Enter English Portal & Select Features &rarr;</button>
        </div>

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
              <li>✅ <strong>Yönetici & C-Level Paketi:</strong> Yönetim Kurulu bilgilendirme sunumu, mimari karar ağaçları ve Olay Müdahale Altın Saat kılavuzu.</li>
              <li>✅ <strong>CISO Denetim Panosu & Sınav:</strong> 206 interaktif kontrol, ünite testleri, modül bitirme sınavları ve sertifikasyon.</li>
            </ul>
          </div>
          <button class="lang-cta-btn">🇹🇷 Türkçe Portala Giriş Yap ve Özellik Seç &rarr;</button>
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

      <h2 style="margin-top: 10px;">1. ${isTr ? 'Temel Eğitim Platformu ve Denetim Araçları' : 'Core Training Platform & Audit Tools'}</h2>
      <div class="hub-grid">
        <!-- 1. Training Curriculum Card -->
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

        <!-- 2. Hands-On Verification Labs Card -->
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

        <!-- 3. Certification Exam Card -->
        <div class="hub-card" style="border: 2px solid var(--accent-cyan);" onclick="window.location.hash='#/${currentLang}/exam'">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
              <span class="hub-card-icon" style="margin:0;">🎓</span>
              <span class="lab-status-pill" style="color:var(--accent-cyan); border-color:var(--accent-cyan);">${isTr ? 'Sertifikasyon' : 'Certification'}</span>
            </div>
            <div class="hub-card-title" style="color: var(--accent-cyan);">${isTr ? 'Sınav & Değerlendirme Merkezi' : 'Assessment & Certification Exam Center'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? '8 modül sonu bitirme sınavı ve tüm müfredatı kapsayan senaryo tabanlı Nihai Sertifikasyon Sınavı. Geçer not (%75) alındığında resmi başarı sertifikası üretilir.'
                : '8 Module End Exams and the Final Scenario-Based Certification Exam. Score 75% or higher to earn the official Certificate of Competence.'}
            </div>
          </div>
          <div class="hub-card-footer" style="color: var(--accent-cyan);">
            <span>${isTr ? 'Sınav Merkezini Aç' : 'Open Exam Center'}</span>
            <span>&rarr;</span>
          </div>
        </div>

        <!-- 4. CISO Dashboard Card -->
        <div class="hub-card" style="border: 2px solid var(--accent-emerald);" onclick="window.location.hash='#/${currentLang}/dashboard'">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
              <span class="hub-card-icon" style="margin:0;">📊</span>
              <span class="lab-status-pill">${isTr ? 'Canlı Pano' : 'Live Dashboard'}</span>
            </div>
            <div class="hub-card-title" style="color: var(--accent-emerald);">${isTr ? 'CISO & Yönetim Kurulu Denetim Panosu' : 'Executive CISO & Board Audit Dashboard'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? '206 mimari kontrolün DORA, MiCA, Basel, CCSS ve Türkiye Ulusal Eki bazında canlı uyum takibi, boşluk analizi ve resmi denetçi raporu (PDF/JSON).'
                : 'Real-time compliance tracking across 206 controls for EU DORA, MiCA, Basel, CCSS, and Türkiye National Annex with gap analysis and board-ready export.'}
            </div>
          </div>
          <div class="hub-card-footer" style="color: var(--accent-emerald);">
            <span>${isTr ? 'Denetim Panosunu Aç' : 'Open Audit Dashboard'}</span>
            <span>&rarr;</span>
          </div>
        </div>
      </div>

      <h2>2. ${isTr ? 'Yönetici & C-Level Karar Destek Paketi' : 'Executive & C-Level Strategic Suite'}</h2>
      <div class="hub-grid">
        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/executive/EXECUTIVE_BRIEFING'">
          <div>
            <div class="hub-card-icon">👔</div>
            <div class="hub-card-title">${isTr ? 'Yönetim Kurulu Bilgilendirme Raporu' : 'Executive Board Briefing'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'Banka genel müdür yardımcıları ve risk komiteleri için slayt yapısında hedef mimari, 4 savunma katmanı, FAIR-CAM sermaye modeli ve 90/180/360 günlük yol haritası.'
                : 'C-suite presentation deck covering target architecture, 4 concentric defense layers, FAIR-CAM capital modeling, and 90/180/360-day migration plan.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? 'Yönetici Raporunu Aç' : 'Open Briefing'}</span>
            <span>&rarr;</span>
          </div>
        </div>

        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/executive/ARCHITECTURE_DECISION_FRAMEWORKS'">
          <div>
            <div class="hub-card-icon">🌳</div>
            <div class="hub-card-title">${isTr ? 'Mimari Karar Ağaçları & Matrisler' : 'Architecture Decision Frameworks'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'HSM vs. MPC-TSS, İzinli Besu vs. Canton, DvP Model 1 vs. Model 2 ve ERC-3643 tokenizasyon kararlarını veren akış şemaları ve poster matrisleri.'
                : 'Architectural decision trees for Key Storage (HSM vs MPC), Ledger Topology (Besu vs Canton), Atomic DvP Settlement, and Asset Tokenization.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? 'Karar Ağaçlarını İncele' : 'View Decision Trees'}</span>
            <span>&rarr;</span>
          </div>
        </div>

        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/executive/INCIDENT_RESPONSE_GOLDEN_HOUR'">
          <div>
            <div class="hub-card-icon">⚡</div>
            <div class="hub-card-title">${isTr ? 'Olay Müdahale "Altın Saat" Kılavuzu' : 'Incident Response "Golden Hour" Runbook'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'T+0 ila T+60 dakika arası operasyonel masaüstü kılavuzu: otomatik devre kesici tetikleme, yeniden başlatmasız RAM adli bilişimi ve DORA/MASAK bildirimleri.'
                : 'T+0 to T+60 minute crisis runbook: automated circuit breaker trips, zero-reboot memory forensics, and mandatory DORA/MASAK regulatory reporting.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? 'Müdahale Kılavuzunu Gör' : 'Open IR Runbook'}</span>
            <span>&rarr;</span>
          </div>
        </div>
      </div>

      <h2>3. ${isTr ? 'Yönetişim, Tehdit Kataloğu ve Regülasyon Eşleştirmesi' : 'Governance, Threat Catalog & Regulatory Crosswalks'}</h2>
      <div class="hub-grid">
        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/tracking/MASTER_THREAT_CATALOG'">
          <div>
            <div class="hub-card-icon">🎯</div>
            <div class="hub-card-title">${isTr ? 'Kapsamlı Tehdit Kataloğu (221 Tehdit)' : 'Master Threat Catalog (221 Threats)'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'STRIDE-LM sınıflandırması, CVSS v3.1 puanları ve mimari hafifletme kontrollerini içeren 221 kurumsal tehdit vektörü kataloğu.'
                : 'Consolidated catalog of 221 institutional threat vectors (`TH-*`) with STRIDE-LM classifications, CVSS scores, and mitigations.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? '221 Tehdidi Görüntüle' : 'View 221 Threat Vectors'}</span>
            <span>&rarr;</span>
          </div>
        </div>

        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/tracking/TR_REGULATORY_CROSSWALK'">
          <div>
            <div class="hub-card-icon">🇹🇷</div>
            <div class="hub-card-title">${isTr ? 'Türkiye Özel Ulusal Regülasyon Eki' : 'Türkiye Specialized Regulatory Annex'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'Türkiye yargı alanına özel ulusal mevzuat eki: SPK (6362/7518 S.K.), TÜBİTAK BİLGEM, BDDK, MASAK ve KVKK teknik uyum analizi.'
                : 'Specialized national regulatory crosswalk for the Republic of Türkiye covering SPK (Law 7518), TÜBİTAK BİLGEM, BDDK, MASAK, and KVKK.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? 'Türkiye Mevzuat Ekini İncele' : 'Inspect Türkiye National Annex'}</span>
            <span>&rarr;</span>
          </div>
        </div>

        <div class="hub-card" onclick="window.location.hash='#/${currentLang}/tracking/COMPLIANCE_TRACEABILITY'">
          <div>
            <div class="hub-card-icon">⚖️</div>
            <div class="hub-card-title">${isTr ? 'Küresel Uyum İzlenebilirlik Matrisi' : 'Global Compliance Traceability Matrix'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'DORA, MiCA, Basel BCBS SCO60, CPMI-IOSCO, NIST CSF ve ISO 27001 gereksinimlerinin ünite ve lablarla teknik izlenebilirliği.'
                : 'Direct technical mapping across EU DORA, MiCA, Basel BCBS SCO60, CPMI-IOSCO, NIST CSF, and ISO 27001.'}
            </div>
          </div>
          <div class="hub-card-footer">
            <span>${isTr ? 'Uyum Matrisini Aç' : 'Open Compliance Matrix'}</span>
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

        <div class="hub-card" style="border: 1px solid var(--accent-cyan);" onclick="window.location.hash='#/${currentLang}/glossary'">
          <div>
            <div class="hub-card-icon">📖</div>
            <div class="hub-card-title" style="color: var(--accent-cyan);">${isTr ? 'Kısaltmalar & Terimler Sözlüğü (EN/TR)' : 'Acronyms & Technical Glossary (EN/TR)'}</div>
            <div class="hub-card-desc">
              ${isTr
                ? 'DvP, MPC-TSS, DORA, BCBS SCO60, SPK, BDDK ve tüm kurumsal kısaltmaların geniş EN/TR açıklamaları ve ilgili üniteleri.'
                : 'Comprehensive dual-language reference for DvP, MPC-TSS, DORA, BCBS SCO60, SPK, BDDK, and all institutional acronyms.'}
            </div>
          </div>
          <div class="hub-card-footer" style="color: var(--accent-cyan);">
            <span>${isTr ? 'Sözlüğü Aç' : 'Open Glossary'}</span>
            <span>&rarr;</span>
          </div>
        </div>
      </div>
    `;
  }

  // Render Interactive Bilingual Glossary View (#/tr/glossary & #/en/glossary)
  function renderGlossaryView() {
    const grid = document.getElementById("portal-workspace-grid");
    grid.className = "portal-container hub-mode";

    const isTr = currentLang === "tr";
    const t = I18N[currentLang];

    document.getElementById("breadcrumb-bar").innerHTML = `
      <a href="#/${currentLang}/home">${isTr ? 'Portal Menüsü' : 'Feature Hub'}</a>
      <span style="opacity:0.4;">/</span>
      <span>${t.navGlossary}</span>
    `;
    document.getElementById("jurisdiction-banner-container").innerHTML = "";
    document.getElementById("content-doc-title").style.display = "none";

    const terms = window.PORTAL_DATA.glossary || [];
    const cats = [
      { key: "all", tr: `Tümü (${terms.length})`, en: `All (${terms.length})` },
      { key: "dlt", tr: "DLT & Mutabakat", en: "DLT & Settlement" },
      { key: "crypto", tr: "Kriptografi & Saklama", en: "Cryptography & Custody" },
      { key: "infra", tr: "Altyapı & Kontratlar", en: "Infrastructure & Contracts" },
      { key: "grc", tr: "GRC, Risk & SecOps", en: "GRC, Risk & SecOps" },
      { key: "turkey", tr: "🇹🇷 Türkiye Ulusal Eki", en: "🇹🇷 Türkiye National Annex" }
    ];

    const q = (currentGlossarySearch || "").toLowerCase().trim();
    const filtered = terms.filter(item => {
      const catOk = currentGlossaryCategory === "all" || item.category === currentGlossaryCategory;
      if (!catOk) return false;
      if (!q) return true;
      return (
        item.term.toLowerCase().includes(q) ||
        item.en_full.toLowerCase().includes(q) ||
        item.tr_full.toLowerCase().includes(q) ||
        item.en_desc.toLowerCase().includes(q) ||
        item.tr_desc.toLowerCase().includes(q)
      );
    });

    const bodyEl = document.getElementById("rendered-content-body");
    bodyEl.innerHTML = `
      <div style="padding: 10px 0 40px;">
        <div style="border-bottom: 1px solid var(--border-color); padding-bottom: 20px; margin-bottom: 22px;">
          <span class="badge badge-threat" style="margin-bottom: 8px;">BILINGUAL REFERENCE GLOSSARY</span>
          <h1 style="font-size: 28px; font-weight: 800; margin-bottom: 8px;">
            ${isTr ? 'Kurumsal Kısaltmalar & Terimler Sözlüğü (TR / EN)' : 'Institutional Acronyms & Technical Glossary (EN / TR)'}
          </h1>
          <p style="font-size: 14px; color: var(--text-secondary); margin: 0;">
            ${isTr
              ? 'Eğitim müfredatı, laboratuvarlar ve regülasyon eşleştirmelerinde geçen tüm teknik, kriptografik ve hukuki kısaltmaların geniş çift dilli açıklamaları.'
              : 'Comprehensive dual-language definitions and architectural context for all technical, cryptographic, and regulatory acronyms across the platform.'}
          </p>
        </div>

        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap: 12px; margin-bottom: 20px;">
          <div style="display:flex; flex-wrap:wrap; gap: 8px;">
            ${cats.map(c => `
              <button class="dash-btn ${currentGlossaryCategory === c.key ? 'primary' : ''}" onclick="window.setGlossaryCategory('${c.key}')">
                ${isTr ? c.tr : c.en}
              </button>
            `).join('')}
          </div>
          <input type="text" class="gap-search-input" style="min-width: 260px;" value="${currentGlossarySearch.replace(/"/g, '&quot;')}" placeholder="${isTr ? 'Kısaltma veya terim ara (ör. DvP, MPC, SPK)...' : 'Search acronym or term (e.g. DvP, MPC, DORA)...'}" oninput="window.filterGlossary(this.value)">
        </div>

        <div style="display:flex; flex-direction:column; gap: 14px;">
          ${filtered.map(item => `
            <div class="threat-matrix-card" style="border-left-color: ${item.category === 'turkey' ? '#ef4444' : 'var(--accent-cyan)'};">
              <div class="threat-card-header">
                <div class="threat-card-title-group">
                  <span class="badge badge-threat" style="font-size: 13px; padding: 4px 10px;">${item.term}</span>
                  <span class="threat-card-vector">${isTr ? item.tr_full : item.en_full}</span>
                </div>
                <span class="threat-card-reg">${isTr ? item.en_full : item.tr_full}</span>
              </div>
              <div class="threat-card-grid">
                <div class="threat-card-col" style="border-top: 2px solid var(--accent-cyan);">
                  <div class="threat-card-col-label" style="color: var(--accent-cyan);">${isTr ? '🇹🇷 Türkçe Geniş Açıklama' : '🇬🇧 English Detailed Explanation'}</div>
                  <div class="threat-card-col-body">${isTr ? item.tr_desc : item.en_desc}</div>
                </div>
                <div class="threat-card-col" style="border-top: 2px solid var(--accent-emerald);">
                  <div class="threat-card-col-label" style="color: var(--accent-emerald);">${isTr ? '🇬🇧 English Context' : '🇹🇷 Türkçe Karşılığı'}</div>
                  <div class="threat-card-col-body" style="color: var(--text-secondary);">${isTr ? item.en_desc : item.tr_desc}</div>
                </div>
              </div>
              ${(item.units && item.units.length) ? `
                <div style="margin-top: 10px; display:flex; gap: 8px; flex-wrap:wrap; align-items:center;">
                  <span style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">${isTr ? 'İlgili Üniteler:' : 'Related Units:'}</span>
                  ${item.units.map(u => `<a href="#/${currentLang}/unit/${u}" class="badge badge-threat" style="text-decoration:none;">Unit ${u}</a>`).join('')}
                </div>
              ` : ''}
            </div>
          `).join('')}
          ${filtered.length === 0 ? `<p style="text-align:center; padding: 32px; color: var(--text-muted);">${t.noResults}</p>` : ''}
        </div>
      </div>
    `;
  }

  // Render Executive CISO Audit & Regulatory Readiness Dashboard (#/tr/dashboard & #/en/dashboard)
  function renderDashboardView() {
    const grid = document.getElementById("portal-workspace-grid");
    grid.className = "portal-container hub-mode";

    const isTr = currentLang === "tr";
    const t = I18N[currentLang];
    const data = window.PORTAL_DATA;

    document.getElementById("breadcrumb-bar").innerHTML = `
      <a href="#/${currentLang}/home">${isTr ? 'Portal Menüsü' : 'Feature Hub'}</a>
      <span style="opacity:0.4;">/</span>
      <span>${t.navDashboard}</span>
    `;
    document.getElementById("jurisdiction-banner-container").innerHTML = "";

    const titleEl = document.getElementById("content-doc-title");
    titleEl.style.display = "none";

    const allControls = [];
    Object.values(data.units[currentLang] || {}).forEach(u => {
      const modStd = (MODULE_STANDARDS[u.module] && MODULE_STANDARDS[u.module][currentLang]) || "";
      const frameworks = getControlFrameworks(u.module, u.id);
      u.checklists.forEach(c => {
        const key = `${u.id}::${c.title}`;
        const isApproved = Boolean(cisoState[key]);
        allControls.push({
          key: key,
          unitId: u.id,
          module: u.module,
          title: c.title,
          question: c.question,
          standard: modStd,
          frameworks: frameworks,
          approved: isApproved
        });
      });
    });

    const filteredControls = currentDashboardFilter === "ALL"
      ? allControls
      : allControls.filter(c => c.frameworks.includes(currentDashboardFilter));

    const totalCount = filteredControls.length;
    const approvedCount = filteredControls.filter(c => c.approved).length;
    const openGapsCount = totalCount - approvedCount;
    const pct = totalCount > 0 ? Math.round((approvedCount / totalCount) * 100) : 0;

    const modKeys = Object.keys(data.modules);
    const modStats = modKeys.map(mKey => {
      const mControls = filteredControls.filter(c => c.module === mKey);
      const mApproved = mControls.filter(c => c.approved).length;
      const mPct = mControls.length > 0 ? Math.round((mApproved / mControls.length) * 100) : 0;
      return {
        key: mKey,
        name: data.modules[mKey][currentLang],
        standard: (MODULE_STANDARDS[mKey] && MODULE_STANDARDS[mKey][currentLang]) || "",
        total: mControls.length,
        approved: mApproved,
        pct: mPct
      };
    }).filter(m => m.total > 0);

    const bodyEl = document.getElementById("rendered-content-body");
    bodyEl.innerHTML = `
      <div class="dashboard-container">
        <div class="dashboard-hero">
          <div class="dashboard-title-area">
            <span class="dashboard-badge-tag">🛡️ CISO & AUDIT INTELLIGENCE</span>
            <h1 style="font-size: 28px; font-weight: 800; line-height: 1.25; margin-bottom: 8px;">${t.dashTitle}</h1>
            <p style="font-size: 14px; color: var(--text-secondary); line-height: 1.5;">${t.dashSubtitle}</p>
          </div>
          <div class="dashboard-actions-area">
            <button class="dash-btn primary" onclick="window.printAuditDossier()">${t.printReportBtn}</button>
            <button class="dash-btn" onclick="window.exportCisoAuditReport()">${t.exportBtn}</button>
            <button class="dash-btn" onclick="window.signAllDashboardControls()">${t.signAllBtn}</button>
            <button class="dash-btn" onclick="window.resetCisoChecklist()">${t.resetBtn}</button>
          </div>
        </div>

        <div class="framework-filter-bar">
          <button class="filter-pill ${currentDashboardFilter === 'ALL' ? 'active' : ''}" onclick="window.filterDashboard('ALL')">${t.filterAll}</button>
          <button class="filter-pill ${currentDashboardFilter === 'DORA' ? 'active' : ''}" onclick="window.filterDashboard('DORA')">${t.filterDora}</button>
          <button class="filter-pill ${currentDashboardFilter === 'MICA' ? 'active' : ''}" onclick="window.filterDashboard('MICA')">${t.filterMica}</button>
          <button class="filter-pill ${currentDashboardFilter === 'BASEL' ? 'active' : ''}" onclick="window.filterDashboard('BASEL')">${t.filterBasel}</button>
          <button class="filter-pill ${currentDashboardFilter === 'CCSS' ? 'active' : ''}" onclick="window.filterDashboard('CCSS')">${t.filterCcss}</button>
          <button class="filter-pill ${currentDashboardFilter === 'ISO_NIST' ? 'active' : ''}" onclick="window.filterDashboard('ISO_NIST')">${t.filterIsoNist}</button>
          <button class="filter-pill turkey ${currentDashboardFilter === 'TURKEY' ? 'active' : ''}" onclick="window.filterDashboard('TURKEY')">${t.filterTurkey}</button>
        </div>

        <div class="dashboard-kpi-grid">
          <div class="kpi-card emerald">
            <div class="kpi-label">${t.kpiOverall}</div>
            <div class="kpi-value" style="color: var(--accent-emerald);">%${pct}</div>
            <div class="kpi-sub">${approvedCount} / ${totalCount} ${t.completed}</div>
          </div>
          <div class="kpi-card cyan">
            <div class="kpi-label">${t.kpiApproved}</div>
            <div class="kpi-value">${approvedCount}</div>
            <div class="kpi-sub">${isTr ? 'Denetimden geçen kontroller' : 'Verified architectural controls'}</div>
          </div>
          <div class="kpi-card amber">
            <div class="kpi-label">${t.kpiOpenGaps}</div>
            <div class="kpi-value" style="color: var(--accent-amber);">${openGapsCount}</div>
            <div class="kpi-sub">${isTr ? 'Onay bekleyen mimari açıklar' : 'Controls requiring sign-off'}</div>
          </div>
          <div class="kpi-card blue">
            <div class="kpi-label">${t.kpiFrameworks}</div>
            <div class="kpi-value">8</div>
            <div class="kpi-sub">DORA, MiCA, Basel, CCSS, SPK, BDDK, TÜBİTAK, MASAK</div>
          </div>
        </div>

        <h2 style="font-size: 18px; margin-bottom: 16px;">${t.moduleProgressTitle}</h2>
        <div class="dash-modules-grid">
          ${modStats.map(m => `
            <div class="dash-mod-card">
              <div class="dash-mod-header">
                <span class="dash-mod-title">${m.name}</span>
                <span class="dash-mod-score">%${m.pct}</span>
              </div>
              <div class="dash-mod-standards">${m.standard}</div>
              <div class="progress-bar-container" style="margin-bottom: 8px;">
                <div class="progress-bar-fill" style="width: ${m.pct}%;"></div>
              </div>
              <div style="display:flex; justify-content:space-between; align-items:center; font-size:12px; color:var(--text-muted);">
                <span>${m.approved} / ${m.total} ${t.completed}</span>
                <a href="#/${currentLang}/unit/${m.key === 'B' ? 'B.1' : m.key + '.1'}" style="font-weight:600;">${isTr ? 'Üniteye Git &rarr;' : 'Open &rarr;'}</a>
              </div>
            </div>
          `).join('')}
        </div>

        <div class="gap-analysis-card">
          <div class="gap-header">
            <div>
              <h3 style="font-size: 16px; margin: 0 0 4px 0;">${t.gapSectionTitle}</h3>
              <p style="font-size: 12.5px; color: var(--text-muted); margin: 0;">
                ${isTr
                  ? 'Filtrelenen regülasyon kapsamında henüz onaylanmamış kontrolleri aşağıda inceleyebilir, kutucukları işaretleyerek panoyu güncelleyebilirsiniz.'
                  : 'Review all unapproved controls under the active filter and check boxes directly to update readiness scores.'}
              </p>
            </div>
            <input type="text" class="gap-search-input" id="gap-search-box" placeholder="${t.gapSearchPlaceholder}" oninput="window.filterGapTable(this.value)">
          </div>

          <table class="gap-table">
            <thead>
              <tr>
                <th style="width: 40px; text-align:center;">Onay</th>
                <th style="width: 80px;">Ünite</th>
                <th style="width: 220px;">Kontrol Başlığı</th>
                <th>Denetim Sorusu & Mimari Kriter</th>
                <th style="width: 180px;">Regülasyon Çerçevesi</th>
              </tr>
            </thead>
            <tbody id="gap-table-body">
              ${filteredControls.filter(c => !c.approved).map(c => `
                <tr class="gap-row" data-search="${(c.unitId + ' ' + c.title + ' ' + c.question + ' ' + c.standard).toLowerCase()}">
                  <td style="text-align:center;">
                    <input type="checkbox" class="checklist-checkbox" data-control-key="${c.key}" onchange="window.toggleCisoControlFromDashboard(this, '${c.key}')">
                  </td>
                  <td>
                    <a href="#/${currentLang}/unit/${c.unitId}" class="badge badge-threat">${c.unitId}</a>
                  </td>
                  <td><strong>${c.title}</strong></td>
                  <td>${c.question}</td>
                  <td style="color: var(--accent-cyan); font-size:11.5px;">${c.standard}</td>
                </tr>
              `).join('')}
              ${filteredControls.filter(c => !c.approved).length === 0 ? `
                <tr>
                  <td colspan="5" style="text-align:center; padding: 24px; color: var(--accent-emerald); font-weight:700;">
                    🎉 ${isTr ? 'Tebrikler! Seçili regülasyon çerçevesindeki tüm kontroller başarıyla onaylandı (%100 Uyum).' : 'Congratulations! All controls in this framework have been signed off (100% Compliant).'}
                  </td>
                </tr>
              ` : ''}
            </tbody>
          </table>
        </div>
      </div>
    `;
  }

  // Render In-Unit Knowledge Check HTML below unit content
  function renderUnitKnowledgeCheckHtml(unitId) {
    const quizzes = (window.PORTAL_DATA.unit_quizzes || {})[unitId];
    if (!quizzes || quizzes.length === 0) return "";

    const isTr = currentLang === "tr";
    const t = I18N[currentLang];
    const savedMap = unitQuizAnswers[unitId] || {};
    const modKey = unitId.split(".")[0];
    const isLastUnitOfModule = unitId.endsWith(".4");

    const questionsHtml = quizzes.map((q, idx) => {
      const selectedKey = savedMap[q.id];
      const hasAnswered = Boolean(selectedKey);
      const qText = isTr ? q.tr_q : q.en_q;
      const rationaleText = isTr ? q.tr_rationale : q.en_rationale;

      return `
        <div class="unit-quiz-card" id="uq-card-${q.id}" style="background: var(--bg-secondary); border: 1px solid var(--border-color); border-radius: 10px; padding: 18px 20px; margin-bottom: 16px;">
          <div style="font-size: 12px; font-weight: 700; color: var(--accent-cyan); font-family: var(--font-mono); margin-bottom: 6px;">
            ${isTr ? 'SORU' : 'QUESTION'} ${idx + 1} / ${quizzes.length}
          </div>
          <div style="font-size: 14.5px; font-weight: 600; color: var(--text-primary); margin-bottom: 14px; line-height: 1.5;">
            ${qText}
          </div>
          <div style="display:flex; flex-direction:column; gap: 8px;">
            ${q.options.map(opt => {
              const isSelected = selectedKey === opt.key;
              let optStyle = "background: var(--bg-tertiary); border: 1px solid var(--border-color);";
              let statusBadge = "";
              if (hasAnswered) {
                if (opt.correct) {
                  optStyle = "background: rgba(16, 185, 129, 0.14); border: 1px solid var(--accent-emerald); font-weight: 600;";
                  statusBadge = `<span style="margin-left:auto; color: var(--accent-emerald); font-weight:700;">✅</span>`;
                } else if (isSelected && !opt.correct) {
                  optStyle = "background: rgba(239, 68, 68, 0.14); border: 1px solid var(--accent-red);";
                  statusBadge = `<span style="margin-left:auto; color: var(--accent-red); font-weight:700;">❌</span>`;
                }
              }

              return `
                <button type="button" onclick="window.selectUnitQuizOption('${unitId}', '${q.id}', '${opt.key}')" style="display:flex; align-items:center; gap: 10px; width:100%; text-align:left; padding: 11px 14px; border-radius: 8px; cursor: pointer; color: var(--text-primary); font-family: inherit; ${optStyle}">
                  <span style="font-weight:700; color: var(--accent-cyan); min-width: 22px;">${opt.key})</span>
                  <span style="font-size: 13.5px; line-height: 1.4;">${isTr ? opt.tr : opt.en}</span>
                  ${statusBadge}
                </button>
              `;
            }).join('')}
          </div>
          ${hasAnswered ? `
            <div style="margin-top: 12px; padding: 10px 14px; background: rgba(6, 182, 212, 0.08); border-left: 3px solid var(--accent-cyan); border-radius: 0 6px 6px 0; font-size: 13px; color: var(--text-secondary);">
              💡 <strong>${isTr ? 'Mimari Gerekçe:' : 'Architectural Rationale:'}</strong> ${rationaleText}
            </div>
          ` : ''}
        </div>
      `;
    }).join('');

    const modExamCta = isLastUnitOfModule ? `
      <div style="margin-top: 20px; padding: 18px 20px; background: linear-gradient(135deg, rgba(6,182,212,0.1), rgba(16,185,129,0.08)); border: 1px solid var(--accent-cyan); border-radius: 10px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap: 14px;">
        <div>
          <div style="font-weight: 700; font-size: 15px; color: var(--text-primary); margin-bottom: 4px;">
            🎓 ${isTr ? `Modül ${modKey} Ünitelerini Tamamladınız!` : `You've Reached the End of Module ${modKey}!`}
          </div>
          <div style="font-size: 13px; color: var(--text-secondary);">
            ${isTr ? 'Şimdi Sınav Merkezinde Modül Sonu Bitirme Sınavına girerek yetkinliğinizi doğrulayabilirsiniz.' : 'Head to the Assessment Center to complete the Module End Exam and earn your module badge.'}
          </div>
        </div>
        <button class="dash-btn primary" onclick="window.goToModuleExam('${modKey}')">
          ${isTr ? `Modül ${modKey} Bitirme Sınavına Git →` : `Take Module ${modKey} End Exam →`}
        </button>
      </div>
    ` : '';

    return `
      <div id="unit-knowledge-check-section" style="margin-top: 42px; padding-top: 28px; border-top: 2px solid var(--border-color);">
        <div style="margin-bottom: 18px;">
          <span class="badge badge-threat" style="margin-bottom: 6px;">IN-UNIT ASSESSMENT</span>
          <h2 style="border:none; margin: 4px 0 4px 0; padding:0; font-size: 20px;">${t.unitQuizTitle}</h2>
          <p style="margin:0; font-size: 13.5px; color: var(--text-muted);">${t.unitQuizSubtitle}</p>
        </div>
        ${questionsHtml}
        ${modExamCta}
      </div>
    `;
  }

  // Render Assessment & Certification Exam Center (#/tr/exam & #/en/exam)
  function renderExamView() {
    const grid = document.getElementById("portal-workspace-grid");
    grid.className = "portal-container hub-mode";

    const isTr = currentLang === "tr";
    const t = I18N[currentLang];

    document.getElementById("breadcrumb-bar").innerHTML = `
      <a href="#/${currentLang}/home">${isTr ? 'Portal Menüsü' : 'Feature Hub'}</a>
      <span style="opacity:0.4;">/</span>
      <span>${t.navExam}</span>
    `;
    document.getElementById("jurisdiction-banner-container").innerHTML = "";

    const titleEl = document.getElementById("content-doc-title");
    titleEl.style.display = "none";

    const bodyEl = document.getElementById("rendered-content-body");
    const moduleExams = window.PORTAL_DATA.module_exams || {};
    const moduleKeys = ["0", "1", "2", "3", "4", "5", "6", "B"];
    const passedModulesCount = moduleKeys.filter(k => (moduleExamResults[k] || {}).passed).length;

    // Count answered unit knowledge checks
    const allUnitQuizzes = window.PORTAL_DATA.unit_quizzes || {};
    let totalUnitQuestions = 0;
    let answeredUnitQuestions = 0;
    Object.keys(allUnitQuizzes).forEach(uId => {
      const qs = allUnitQuizzes[uId] || [];
      totalUnitQuestions += qs.length;
      const ans = unitQuizAnswers[uId] || {};
      qs.forEach(q => { if (ans[q.id]) answeredUnitQuestions++; });
    });

    // Summary KPI strip
    const kpiStripHtml = `
      <div class="dash-kpi-grid" style="margin-bottom: 24px;">
        <div class="dash-kpi-card">
          <div class="dash-kpi-label">${isTr ? 'Ünite Değerlendirme Soruları' : 'Unit Knowledge Checks'}</div>
          <div class="dash-kpi-val" style="color: var(--accent-cyan);">${answeredUnitQuestions} / ${totalUnitQuestions}</div>
        </div>
        <div class="dash-kpi-card">
          <div class="dash-kpi-label">${isTr ? 'Geçilen Modül Bitirme Sınavları' : 'Module End Exams Passed'}</div>
          <div class="dash-kpi-val" style="color: var(--accent-emerald);">${passedModulesCount} / 8</div>
        </div>
        <div class="dash-kpi-card">
          <div class="dash-kpi-label">${isTr ? 'Nihai Sertifikasyon Durumu' : 'Final Certification Status'}</div>
          <div class="dash-kpi-val" style="font-size: 18px; color: ${examResult && examResult.passed ? 'var(--accent-emerald)' : 'var(--text-secondary)'};">
            ${examResult && examResult.passed ? (isTr ? '🎓 SERTİFİKALI (%' + examResult.score + ')' : '🎓 CERTIFIED (' + examResult.score + '%)') : (isTr ? 'Beklemede' : 'Pending')}
          </div>
        </div>
      </div>
    `;

    // Tab Navigation
    const tabsHtml = `
      <div class="lab-tab-bar" style="margin-bottom: 24px;">
        <button class="lab-tab ${activeExamTab === 'modules' ? 'active' : ''}" onclick="window.switchExamTab('modules')">
          📚 ${isTr ? 'Modül Sonu Bitirme Sınavları (8 Modül)' : 'Module End Exams (8 Modules)'}
        </button>
        <button class="lab-tab ${activeExamTab === 'final' ? 'active' : ''}" onclick="window.switchExamTab('final')">
          🎓 ${isTr ? 'Nihai Sertifikasyon Sınavı (Final Exam)' : 'Final Security Architect Exam'}
        </button>
      </div>
    `;

    let mainContentHtml = "";

    if (activeExamTab === "modules") {
      if (activeModuleExamKey && moduleExams[activeModuleExamKey]) {
        // Render specific Module End Exam
        const mKey = activeModuleExamKey;
        const mExam = moduleExams[mKey];
        const mTitle = isTr ? mExam.tr_title : mExam.en_title;
        const mQuestions = mExam.questions || [];
        const mAnswers = moduleExamAnswers[mKey] || {};
        const mResult = moduleExamResults[mKey] || null;

        let modResultBanner = "";
        if (mResult) {
          const isPassed = mResult.passed;
          modResultBanner = `
            <div style="background: ${isPassed ? 'rgba(16, 185, 129, 0.12)' : 'rgba(239, 68, 68, 0.12)'}; border: 1px solid ${isPassed ? 'var(--accent-emerald)' : 'var(--accent-red)'}; border-radius: 12px; padding: 20px; margin-bottom: 24px;">
              <h3 style="margin: 0 0 6px 0; color: ${isPassed ? 'var(--accent-emerald)' : 'var(--accent-red)'};">
                ${isPassed
                  ? (isTr ? '✅ Tebrikler! Modül Bitirme Sınavını Başarıyla Geçtiniz.' : '✅ Congratulations! You Passed the Module End Exam.')
                  : (isTr ? '⚠️ Geçme Notu (%75) Sağlanamadı. Lütfen Modülü Tekrar İnceleyin.' : '⚠️ Below 75% Passing Threshold. Please Review the Module.')}
              </h3>
              <p style="margin: 0 0 12px 0; font-size: 14px;">
                ${isTr ? 'Modül Puanı:' : 'Module Score:'} <strong>%${mResult.score}</strong> (${mResult.correct} / ${mResult.total} ${isTr ? 'Doğru' : 'Correct'})
              </p>
              <div style="display:flex; gap: 10px; flex-wrap:wrap;">
                <button class="dash-btn" onclick="window.resetModuleExam('${mKey}')">
                  ${isTr ? '🔄 Modül Sınavını Tekrarla' : '🔄 Retake Module Exam'}
                </button>
                <button class="dash-btn primary" onclick="window.openModuleExam(null)">
                  ${isTr ? '← Tüm Modül Sınavlarına Dön' : '← Back to All Module Exams'}
                </button>
              </div>
            </div>
          `;
        }

        mainContentHtml = `
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom: 18px; flex-wrap:wrap; gap: 10px;">
              <div>
                <button class="dash-btn" onclick="window.openModuleExam(null)" style="margin-bottom: 10px;">
                  ← ${isTr ? 'Modül Listesine Dön' : 'Back to Modules'}
                </button>
                <h2 style="border:none; margin:0; padding:0; font-size: 22px;">${mTitle}</h2>
                <p style="margin: 4px 0 0 0; font-size: 13.5px; color: var(--text-muted);">
                  ${isTr ? '4 soru | Geçme eşiği: %75 (en az 3 doğru)' : '4 questions | Passing threshold: 75% (at least 3 correct)'}
                </p>
              </div>
            </div>

            ${modResultBanner}

            <form onsubmit="window.submitModuleExam(event, '${mKey}')">
              ${mQuestions.map((q, idx) => {
                const userChoice = mAnswers[q.id];
                const isGraded = Boolean(mResult);
                return `
                  <div style="background: var(--bg-secondary); border: 1px solid var(--border-color); border-radius: 12px; padding: 20px; margin-bottom: 18px;">
                    <div style="font-weight: 700; color: var(--accent-cyan); font-family: var(--font-mono); margin-bottom: 8px; font-size: 12.5px;">
                      ${isTr ? 'MODÜL SORUSU' : 'MODULE QUESTION'} ${idx + 1} / ${mQuestions.length}
                    </div>
                    <div style="font-size: 14.5px; font-weight: 600; color: var(--text-primary); margin-bottom: 14px; line-height: 1.5;">
                      ${isTr ? q.tr_q : q.en_q}
                    </div>
                    <div style="display:flex; flex-direction:column; gap: 8px;">
                      ${q.options.map(opt => {
                        const isSelected = userChoice === opt.key;
                        let optStyle = "background: var(--bg-tertiary); border: 1px solid var(--border-color);";
                        if (isGraded) {
                          if (opt.correct) {
                            optStyle = "background: rgba(16, 185, 129, 0.15); border: 1px solid var(--accent-emerald); font-weight: 700;";
                          } else if (isSelected && !opt.correct) {
                            optStyle = "background: rgba(239, 68, 68, 0.15); border: 1px solid var(--accent-red);";
                          }
                        }
                        return `
                          <label style="display:flex; align-items:flex-start; gap: 10px; padding: 11px 14px; border-radius: 8px; cursor: pointer; ${optStyle}">
                            <input type="radio" name="mod_q_${q.id}" value="${opt.key}" ${isSelected ? 'checked' : ''} ${isGraded ? 'disabled' : ''} onchange="window.selectModuleExamOption('${mKey}', '${q.id}', '${opt.key}')" style="margin-top: 3px;">
                            <span style="font-size: 13.5px; color: var(--text-primary);">
                              <strong>${opt.key})</strong> ${isTr ? opt.tr : opt.en}
                            </span>
                          </label>
                        `;
                      }).join('')}
                    </div>
                    ${isGraded ? `
                      <div style="margin-top: 12px; padding: 10px 14px; background: rgba(6, 182, 212, 0.08); border-left: 3px solid var(--accent-cyan); border-radius: 0 6px 6px 0; font-size: 13px; color: var(--text-secondary);">
                        💡 <strong>${isTr ? 'Açıklama:' : 'Rationale:'}</strong> ${isTr ? q.tr_rationale : q.en_rationale}
                      </div>
                    ` : ''}
                  </div>
                `;
              }).join('')}

              ${!mResult ? `
                <div style="text-align:center; margin-top: 22px;">
                  <button type="submit" class="dash-btn primary" style="padding: 12px 24px; font-size: 14.5px;">
                    ${isTr ? '✅ Modül Sınavını Tamamla ve Değerlendir' : '✅ Submit & Grade Module Exam'}
                  </button>
                </div>
              ` : ''}
            </form>
          </div>
        `;
      } else {
        // Render 8 Module End Exam Cards
        mainContentHtml = `
          <div class="dash-modules-grid">
            ${moduleKeys.map(mKey => {
              const mExam = moduleExams[mKey] || {};
              const mName = window.PORTAL_DATA.modules[mKey][currentLang];
              const mRes = moduleExamResults[mKey];
              const statusBadge = mRes
                ? (mRes.passed
                    ? `<span style="background: rgba(16,185,129,0.16); color: var(--accent-emerald); padding: 3px 9px; border-radius: 12px; font-size: 11.5px; font-weight: 700;">✅ %${mRes.score} (${isTr ? 'Geçti' : 'Passed'})</span>`
                    : `<span style="background: rgba(239,68,68,0.16); color: var(--accent-red); padding: 3px 9px; border-radius: 12px; font-size: 11.5px; font-weight: 700;">⚠️ %${mRes.score} (${isTr ? 'Tekrar Dene' : 'Retry'})</span>`)
                : `<span style="background: var(--bg-tertiary); color: var(--text-muted); padding: 3px 9px; border-radius: 12px; font-size: 11.5px;">${isTr ? 'Bekliyor' : 'Not Taken'}</span>`;

              const unitsList = mKey === "B" ? ["B.1", "B.2", "B.3", "B.4"] : [`${mKey}.1`, `${mKey}.2`, `${mKey}.3`, `${mKey}.4`];

              return `
                <div class="dash-mod-card" style="display:flex; flex-direction:column; justify-content:space-between; gap: 12px;">
                  <div>
                    <div class="dash-mod-header" style="margin-bottom: 8px;">
                      <span class="badge badge-threat">${mKey === 'B' ? 'BONUS' : (isTr ? 'MODÜL ' + mKey : 'MODULE ' + mKey)}</span>
                      ${statusBadge}
                    </div>
                    <div style="font-weight: 700; font-size: 15px; color: var(--text-primary); margin-bottom: 6px; line-height: 1.35;">
                      ${mName}
                    </div>
                    <div style="font-size: 12px; color: var(--text-muted);">
                      ${isTr ? 'Kapsanan Üniteler:' : 'Covered Units:'} ${unitsList.join(", ")}
                    </div>
                  </div>
                  <div style="display:flex; justify-content:space-between; align-items:center; padding-top: 8px; border-top: 1px solid var(--border-color);">
                    <span style="font-size: 12px; color: var(--text-secondary);">4 ${isTr ? 'Soru' : 'Questions'}</span>
                    <button class="dash-btn primary" onclick="window.openModuleExam('${mKey}')" style="padding: 6px 14px; font-size: 12.5px;">
                      ${mRes ? (isTr ? 'İncele / Tekrarla →' : 'Review / Retake →') : (isTr ? 'Sınava Başla →' : 'Start Exam →')}
                    </button>
                  </div>
                </div>
              `;
            }).join('')}
          </div>
        `;
      }
    } else {
      // Final Certification Exam Tab
      let resultHtml = "";
      if (examResult) {
        const isPassed = examResult.passed;
        resultHtml = `
          <div style="background: ${isPassed ? 'rgba(16, 185, 129, 0.12)' : 'rgba(239, 68, 68, 0.12)'}; border: 1px solid ${isPassed ? 'var(--accent-emerald)' : 'var(--accent-red)'}; border-radius: 12px; padding: 24px; margin-bottom: 32px;">
            <h2 style="border:none; margin:0 0 8px 0; color: ${isPassed ? 'var(--accent-emerald)' : 'var(--accent-red)'}; font-size: 22px;">
              ${isPassed ? '🎓 ' + t.examPassAlert : '⚠️ ' + t.examFailAlert}
            </h2>
            <p style="font-size: 15px; margin-bottom: 16px;">
              ${isTr ? 'Toplam Puan:' : 'Final Score:'} <strong>%${examResult.score}</strong> (${examResult.correctCount} / 8 ${isTr ? 'Doğru' : 'Correct'})
            </p>
            ${isPassed ? `
              <button class="dash-btn primary" onclick="window.printCertificate()">
                ${t.printCertBtn}
              </button>
            ` : `
              <button class="dash-btn" onclick="window.resetExam()">
                ${isTr ? '🔄 Sınavı Yeniden Başlat' : '🔄 Retake Exam'}
              </button>
            `}
          </div>
        `;
      }

      mainContentHtml = `
        <div>
          <p style="font-size: 14px; color: var(--text-secondary); margin-bottom: 20px;">
            ${isTr
              ? '8 modülün tamamından sentezlenen senaryo tabanlı kurumsal kriz ve mimari karar sınavı. Geçme barajı: %75 (6/8 doğru).'
              : 'Scenario-based institutional crisis and architectural decision certification exam spanning all 8 modules. Passing threshold: 75% (6/8 correct).'}
          </p>
          ${resultHtml}
          <form id="exam-form" onsubmit="window.submitExam(event)">
            ${EXAM_QUESTIONS.map((q, idx) => {
              const userChoice = examAnswers[q.id];
              const isGraded = Boolean(examResult);
              const scenarioText = isTr ? q.tr_scenario : q.en_scenario;
              const rationaleText = isTr ? q.tr_rationale : q.en_rationale;

              return `
                <div style="background: var(--bg-secondary); border: 1px solid var(--border-color); border-radius: 12px; padding: 22px; margin-bottom: 20px;">
                  <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom: 10px;">
                    <span style="font-weight: 700; color: var(--accent-cyan); font-family: var(--font-mono);">SORU ${idx + 1} / 8 (${isTr ? 'Modül' : 'Module'} ${q.module})</span>
                    <a href="#/${currentLang}/unit/${q.module === 'B' ? 'B.1' : q.module + '.1'}" target="_blank" style="font-size:12px; color:var(--text-muted);">${isTr ? 'Modülü İncele ↗' : 'Review Module ↗'}</a>
                  </div>
                  <div style="font-size: 14.5px; font-weight: 600; color: var(--text-primary); margin-bottom: 16px; line-height: 1.5;">
                    ${scenarioText}
                  </div>

                  <div style="display:flex; flex-direction:column; gap: 10px; margin-bottom: 12px;">
                    ${q.options.map(opt => {
                      const isSelected = userChoice === opt.key;
                      let optStyle = "background: var(--bg-tertiary); border: 1px solid var(--border-color);";
                      if (isGraded) {
                        if (opt.correct) {
                          optStyle = "background: rgba(16, 185, 129, 0.15); border: 1px solid var(--accent-emerald); font-weight: 700;";
                        } else if (isSelected && !opt.correct) {
                          optStyle = "background: rgba(239, 68, 68, 0.15); border: 1px solid var(--accent-red);";
                        }
                      }

                      return `
                        <label style="display:flex; align-items:flex-start; gap: 12px; padding: 12px 14px; border-radius: 8px; cursor: pointer; ${optStyle}">
                          <input type="radio" name="question_${q.id}" value="${opt.key}" ${isSelected ? 'checked' : ''} ${isGraded ? 'disabled' : ''} onchange="window.selectExamAnswer('${q.id}', '${opt.key}')" style="margin-top: 3px;">
                          <span style="font-size: 13.5px; color: var(--text-primary);">
                            <strong>${opt.key})</strong> ${isTr ? opt.tr : opt.en}
                          </span>
                        </label>
                      `;
                    }).join('')}
                  </div>

                  ${isGraded ? `
                    <div style="margin-top: 14px; padding: 12px 16px; background: rgba(6, 182, 212, 0.08); border-left: 3px solid var(--accent-cyan); border-radius: 0 6px 6px 0; font-size: 13px; color: var(--text-secondary);">
                      💡 <strong>${isTr ? 'Mimari Gerekçe:' : 'Architectural Rationale:'}</strong> ${rationaleText}
                    </div>
                  ` : ''}
                </div>
              `;
            }).join('')}

            ${!examResult ? `
              <div style="text-align: center; margin-top: 28px;">
                <button type="submit" class="dash-btn primary" style="padding: 14px 28px; font-size: 15px;">
                  ${t.submitExamBtn}
                </button>
              </div>
            ` : ''}
          </form>
        </div>
      `;
    }

    bodyEl.innerHTML = `
      <div style="padding: 10px 0 40px;">
        <div style="border-bottom: 1px solid var(--border-color); padding-bottom: 20px; margin-bottom: 24px;">
          <span class="badge badge-threat" style="margin-bottom: 8px;">ASSESSMENT & CERTIFICATION CENTER</span>
          <h1 style="font-size: 28px; font-weight: 800; margin-bottom: 8px;">${t.examTitle}</h1>
          <p style="font-size: 14px; color: var(--text-secondary);">${t.examSubtitle}</p>
        </div>

        ${kpiStripHtml}
        ${tabsHtml}
        ${mainContentHtml}
      </div>
    `;
  }

  const sidebarOpenSections = new Set();

  function syncSidebarAccordions() {
    const routeMap = { unit: "modules", labs: "labs", tracking: "tracking", executive: "executive" };
    const activeSection = routeMap[currentRoute.section] || null;
    if (activeSection) sidebarOpenSections.add(activeSection);

    ["modules", "labs", "tracking", "executive"].forEach(sec => {
      const acc = document.getElementById(`accordion-${sec}`);
      if (!acc) return;
      const header = acc.querySelector(".sidebar-accordion-header");
      const body = acc.querySelector(".sidebar-accordion-body");
      const chev = document.getElementById(`chevron-${sec}`);
      const isOpen = sidebarOpenSections.has(sec);
      if (header) header.classList.toggle("expanded", isOpen);
      if (body) body.classList.toggle("show", isOpen);
      if (chev) chev.innerText = isOpen ? "▼" : "▶";
    });
  }

  function renderSidebar() {
    const data = window.PORTAL_DATA;
    if (!data) return;

    const hubLink = document.getElementById("sidebar-hub-link");
    if (hubLink) {
      hubLink.href = `#/${currentLang}/home`;
      hubLink.classList.toggle("active", currentRoute.section === "home");
    }

    const examLink = document.getElementById("sidebar-exam-link");
    if (examLink) {
      examLink.href = `#/${currentLang}/exam`;
      examLink.classList.toggle("active", currentRoute.section === "exam");
    }

    const dashLink = document.getElementById("sidebar-dashboard-link");
    if (dashLink) {
      dashLink.href = `#/${currentLang}/dashboard`;
      dashLink.classList.toggle("active", currentRoute.section === "dashboard");
    }

    const glosLink = document.getElementById("sidebar-glossary-link");
    if (glosLink) {
      glosLink.href = `#/${currentLang}/glossary`;
      glosLink.classList.toggle("active", currentRoute.section === "glossary");
    }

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

    // Render Labs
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

    // Render Executive Suite
    const execContainer = document.getElementById("sidebar-executive-tree");
    const execKeys = ["EXECUTIVE_BRIEFING", "ARCHITECTURE_DECISION_FRAMEWORKS", "INCIDENT_RESPONSE_GOLDEN_HOUR"];
    if (execContainer) {
      execContainer.innerHTML = execKeys.map(k => {
        const title = (EXECUTIVE_TITLES[k] && EXECUTIVE_TITLES[k][currentLang]) || k;
        const isActive = (currentRoute.section === "executive" && currentRoute.id === k);
        return `
          <a href="#/${currentLang}/executive/${k}" class="sidebar-link ${isActive ? 'active' : ''}">
            <span>${title}</span>
          </a>
        `;
      }).join('');
    }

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

    syncSidebarAccordions();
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

    if (currentRoute.section === "dashboard") {
      renderSidebar();
      renderDashboardView();
      document.getElementById("portal-content-pane").scrollTop = 0;
      return;
    }

    if (currentRoute.section === "exam") {
      renderSidebar();
      renderExamView();
      document.getElementById("portal-content-pane").scrollTop = 0;
      return;
    }

    if (currentRoute.section === "glossary") {
      renderSidebar();
      renderGlossaryView();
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
    } else if (currentRoute.section === "executive") {
      contentObj = (data.executive && data.executive[currentLang] && data.executive[currentLang][currentRoute.id]) || null;
      const exTitle = (EXECUTIVE_TITLES[currentRoute.id] && EXECUTIVE_TITLES[currentRoute.id][currentLang]) || currentRoute.id;
      breadcrumbs = [
        `<a href="#/${currentLang}/home">${currentLang === 'tr' ? 'Portal Menüsü' : 'Feature Hub'}</a>`,
        I18N[currentLang].navExecutive,
        exTitle
      ];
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
      let html = parseMarkdown(contentObj.content);
      if (currentRoute.section === "unit") {
        html += renderUnitKnowledgeCheckHtml(currentRoute.id);
      }
      bodyEl.innerHTML = html;
      if (currentRoute.section === "executive" && currentRoute.id === "EXECUTIVE_BRIEFING") {
        formatExecutiveBriefingSlides(bodyEl);
      }
    }

    renderMermaidDiagrams();
    renderTOC(contentObj.toc || []);
    renderSidebar();
    document.getElementById("portal-content-pane").scrollTop = 0;
  }

  function formatExecutiveBriefingSlides(container) {
    const children = Array.from(container.children);
    const fragment = document.createDocumentFragment();
    let currentSlideCard = null;

    children.forEach(el => {
      const isSlideHeading = el.tagName === "H2" && /^(Slayt|Slide)\s+\d+/i.test(el.textContent.trim());
      if (isSlideHeading) {
        currentSlideCard = document.createElement("div");
        currentSlideCard.className = "executive-slide-card";
        const match = el.textContent.trim().match(/^(Slayt|Slide)\s+\d+/i);
        const badge = document.createElement("span");
        badge.className = "executive-slide-badge";
        badge.textContent = match ? match[0].toUpperCase() : "SLIDE";
        currentSlideCard.appendChild(badge);
        currentSlideCard.appendChild(el);
        fragment.appendChild(currentSlideCard);
      } else if (el.tagName === "HR" && currentSlideCard) {
        // Skip <hr> dividers inside slide sequence
      } else if (currentSlideCard) {
        currentSlideCard.appendChild(el);
      } else {
        fragment.appendChild(el);
      }
    });

    container.innerHTML = "";
    container.appendChild(fragment);
  }

  async function renderMermaidDiagrams() {
    const isDark = !document.body.classList.contains("theme-light");
    const hasMermaidJs = typeof window.mermaid !== "undefined";
    if (hasMermaidJs) {
      try {
        window.mermaid.initialize({
          startOnLoad: false,
          theme: isDark ? "dark" : "default",
          securityLevel: "loose",
          flowchart: { useMaxWidth: true, htmlLabels: true }
        });
      } catch (e) {}
    }

    const renderEls = document.querySelectorAll(".mermaid-visual-render");
    for (let i = 0; i < renderEls.length; i++) {
      const el = renderEls[i];
      const idx = el.id.replace("mermaid-render-", "");
      const srcEl = document.getElementById(`mermaid-src-${idx}`);
      const rawCode = (window.__MERMAID_SOURCES && window.__MERMAID_SOURCES[idx]) || (srcEl ? srcEl.textContent : "");
      const code = (rawCode || "").trim();
      if (!code) continue;

      let rendered = false;
      if (hasMermaidJs) {
        try {
          const uid = `mmd_${idx}_${Date.now()}_${Math.floor(Math.random() * 10000)}`;
          const res = await window.mermaid.render(uid, code);
          if (res && res.svg) {
            el.innerHTML = res.svg;
            rendered = true;
          }
        } catch (err) {
          rendered = false;
        }
      }

      if (!rendered && typeof window.renderBuiltInMermaidSvg === "function") {
        try {
          const builtInSvg = window.renderBuiltInMermaidSvg(code, isDark);
          if (builtInSvg) {
            el.innerHTML = builtInSvg;
            rendered = true;
          }
        } catch (err2) {
          rendered = false;
        }
      }

      if (!rendered) {
        const escaped = code.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/\n/g, "<br>");
        el.innerHTML = `<div style="padding: 16px; background: rgba(6, 182, 212, 0.05); border: 1px dashed var(--accent-cyan); border-radius: 6px; font-family: var(--font-mono); font-size: 12px; text-align: left; overflow-x: auto;">${escaped}</div>`;
      }
    }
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
    const setTxt = (id, val) => { const el = document.getElementById(id); if (el) el.innerText = val; };
    setTxt("nav-title-hub", t.navHub);
    setTxt("nav-title-exam", t.navExam);
    setTxt("nav-title-dashboard", t.navDashboard);
    setTxt("nav-title-glossary", t.navGlossary);
    setTxt("search-placeholder-text", t.searchPlaceholder);
    setTxt("nav-title-modules", t.navModules);
    setTxt("nav-title-tracking", t.navTracking);
    setTxt("nav-title-labs", t.navLabs);
    setTxt("nav-title-executive", t.navExecutive);
    document.getElementById("ciso-card-header").innerText = t.cisoCardHeader;
    document.getElementById("btn-export-dossier").innerText = t.exportBtn;
    document.getElementById("btn-reset-dossier").innerText = t.resetBtn;
    document.getElementById("toc-header-title").innerText = t.tocHeader;
    document.getElementById("modal-search-input").placeholder = t.searchModalPlaceholder;

    document.getElementById("btn-lang-tr").classList.toggle("active", currentLang === "tr");
    document.getElementById("btn-lang-en").classList.toggle("active", currentLang === "en");

    const dashPill = document.getElementById("header-ciso-pill");
    if (dashPill) dashPill.href = `#/${currentLang}/dashboard`;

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

  // Dashboard global methods
  window.filterDashboard = function (framework) {
    currentDashboardFilter = framework;
    renderDashboardView();
  };

  window.toggleCisoControlFromDashboard = function (checkbox, key) {
    const checked = checkbox.checked;
    cisoState[key] = checked;
    try {
      localStorage.setItem("ciso_audit_state", JSON.stringify(cisoState));
    } catch (e) {}
    updateCisoScorecard();
    renderDashboardView();
  };

  window.signAllDashboardControls = function () {
    const data = window.PORTAL_DATA;
    Object.values(data.units[currentLang] || {}).forEach(u => {
      const frameworks = getControlFrameworks(u.module, u.id);
      if (currentDashboardFilter === "ALL" || frameworks.includes(currentDashboardFilter)) {
        u.checklists.forEach(c => {
          cisoState[`${u.id}::${c.title}`] = true;
        });
      }
    });
    try {
      localStorage.setItem("ciso_audit_state", JSON.stringify(cisoState));
    } catch (e) {}
    updateCisoScorecard();
    renderDashboardView();
  };

  window.printAuditDossier = function () {
    window.print();
  };

  window.filterGapTable = function (query) {
    const q = query.trim().toLowerCase();
    const rows = document.querySelectorAll(".gap-row");
    rows.forEach(r => {
      const match = !q || r.getAttribute("data-search").includes(q);
      r.style.display = match ? "" : "none";
    });
  };

  // Unit Knowledge Check & Module End Exam global methods
  window.selectUnitQuizOption = function (unitId, questionId, key) {
    if (!unitQuizAnswers[unitId]) unitQuizAnswers[unitId] = {};
    unitQuizAnswers[unitId][questionId] = key;
    try {
      localStorage.setItem("ebc_unit_quizzes", JSON.stringify(unitQuizAnswers));
    } catch (e) {}
    const container = document.getElementById("unit-knowledge-check-section");
    if (container) {
      container.outerHTML = renderUnitKnowledgeCheckHtml(unitId);
    }
  };

  window.goToModuleExam = function (modKey) {
    activeExamTab = "modules";
    activeModuleExamKey = modKey;
    window.location.hash = `#/${currentLang}/exam`;
  };

  window.switchExamTab = function (tabName) {
    activeExamTab = tabName;
    if (tabName === "final") {
      activeModuleExamKey = null;
    }
    renderExamView();
  };

  window.openModuleExam = function (modKey) {
    activeModuleExamKey = modKey;
    renderExamView();
    document.getElementById("portal-content-pane").scrollTop = 0;
  };

  window.selectModuleExamOption = function (modKey, questionId, key) {
    if (!moduleExamAnswers[modKey]) moduleExamAnswers[modKey] = {};
    moduleExamAnswers[modKey][questionId] = key;
    try {
      localStorage.setItem("ebc_module_exams", JSON.stringify({
        answers: moduleExamAnswers,
        results: moduleExamResults
      }));
    } catch (e) {}
  };

  window.submitModuleExam = function (e, modKey) {
    e.preventDefault();
    const mExam = (window.PORTAL_DATA.module_exams || {})[modKey];
    if (!mExam) return;
    const qs = mExam.questions || [];
    const ans = moduleExamAnswers[modKey] || {};
    let correctCount = 0;
    qs.forEach(q => {
      const correctOpt = q.options.find(o => o.correct)?.key;
      if (ans[q.id] === correctOpt) correctCount += 1;
    });
    const score = qs.length > 0 ? Math.round((correctCount / qs.length) * 100) : 0;
    moduleExamResults[modKey] = {
      score: score,
      correct: correctCount,
      total: qs.length,
      passed: score >= 75,
      timestamp: new Date().toISOString()
    };
    try {
      localStorage.setItem("ebc_module_exams", JSON.stringify({
        answers: moduleExamAnswers,
        results: moduleExamResults
      }));
    } catch (e) {}
    renderExamView();
    document.getElementById("portal-content-pane").scrollTop = 0;
  };

  window.resetModuleExam = function (modKey) {
    delete moduleExamAnswers[modKey];
    delete moduleExamResults[modKey];
    try {
      localStorage.setItem("ebc_module_exams", JSON.stringify({
        answers: moduleExamAnswers,
        results: moduleExamResults
      }));
    } catch (e) {}
    renderExamView();
  };

  // Exam global methods
  window.selectExamAnswer = function (questionId, key) {
    examAnswers[questionId] = key;
  };

  window.submitExam = function (e) {
    e.preventDefault();
    let correctCount = 0;
    EXAM_QUESTIONS.forEach(q => {
      const correctOpt = q.options.find(o => o.correct)?.key;
      if (examAnswers[q.id] === correctOpt) {
        correctCount += 1;
      }
    });
    const score = Math.round((correctCount / EXAM_QUESTIONS.length) * 100);
    examResult = {
      score: score,
      correctCount: correctCount,
      passed: score >= 75,
      timestamp: new Date().toISOString()
    };
    renderExamView();
  };

  window.resetExam = function () {
    examAnswers = {};
    examResult = null;
    renderExamView();
  };

  window.printCertificate = function () {
    const isTr = currentLang === "tr";
    const name = prompt(isTr ? "Sertifikada yer alacak adınız ve unvanınız:" : "Enter your full name & title for the certificate:", "Enterprise Security Architect");
    if (!name) return;

    const certHtml = `<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Certificate of Competence</title>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; display: flex; justify-content: center; align-items: center; min-height: 100vh; background: #0B0F19; margin: 0; }
    .cert-card { width: 850px; background: #111827; border: 4px solid #06B6D4; border-radius: 16px; padding: 48px; text-align: center; color: #fff; box-shadow: 0 25px 50px rgba(0,0,0,0.5); }
    .cert-badge { display: inline-block; padding: 6px 14px; border-radius: 20px; background: rgba(6,182,212,0.15); color: #06B6D4; font-weight: 700; font-size: 13px; margin-bottom: 24px; border: 1px solid #06B6D4; }
    .cert-title { font-size: 28px; font-weight: 800; margin-bottom: 12px; }
    .cert-name { font-size: 32px; font-weight: 800; color: #10B981; margin: 24px 0; border-bottom: 2px solid #1F2937; padding-bottom: 12px; }
    .cert-desc { font-size: 15px; color: #D1D5DB; line-height: 1.6; max-width: 680px; margin: 0 auto 36px; }
    .cert-footer { display: flex; justify-content: space-between; border-top: 1px solid #1F2937; padding-top: 24px; font-size: 12px; color: #9CA3AF; }
    @media print { body { background: #fff !important; } .cert-card { background: #fff !important; color: #000 !important; border-color: #0369A1 !important; box-shadow: none !important; } .cert-name { color: #065F46 !important; } .cert-desc { color: #374151 !important; } }
  </style>
</head>
<body>
  <div class="cert-card">
    <div class="cert-badge">INSTITUTIONAL ACCREDITATION & ARCHITECTURAL VERIFICATION</div>
    <div class="cert-title">${isTr ? 'KURUMSAL DİJİTAL VARLIK GÜVENLİK MİMARI BAŞARI SERTİFİKASI' : 'CERTIFICATE OF ARCHITECTURAL COMPETENCE'}</div>
    <div>${isTr ? 'Bu belge, aşağıda adı geçen uzmanın 8 modüllük kurumsal DLT güvenlik müfredatı ve laboratuvar sınavını başarıyla tamamladığını onaylar:' : 'This certifies that the candidate has successfully demonstrated architectural competence across all 8 institutional DLT security modules:'}</div>
    <div class="cert-name">${name}</div>
    <div class="cert-desc">
      ${isTr
        ? 'Aday; kurumsal saklama (FIPS 140-3 L3 HSM / MPC-TSS), sıfır güven düğüm topolojileri (Hyperledger Besu QBFT), ERC-3643 biçimsel doğrulaması (Certora CVL), ZK-PoR rezerv kanıtı, 4 katmanlı SIEM korelasyonu ve FAIR-CAM sermaye modellemesi konularında %100 kurumsal yetkinlik göstermiştir.'
        : 'Demonstrated verifiable mastery in Institutional Custody (FIPS 140-3 L3/4 HSM & MPC-TSS), Zero-Trust Validator Topologies (Hyperledger Besu QBFT), ERC-3643 Formal Verification (Certora CVL), ZK-PoR Solvency, 4-Layer SIEM Telemetry, and FAIR-CAM Quantitative Risk Modeling.'}
    </div>
    <div class="cert-footer">
      <div><strong>Tarih / Date:</strong> ${new Date().toLocaleDateString()}</div>
      <div><strong>Doğrulama Özeti / Verification Hash:</strong> SHA256:${Date.now().toString(16).toUpperCase()}</div>
      <div><strong>Akreditasyon / Board:</strong> Global Blockchain Security Board</div>
    </div>
  </div>
  <script>window.onload = function() { window.print(); }</script>
</body>
</html>`;

    const win = window.open('', '_blank');
    win.document.write(certHtml);
    win.document.close();
  };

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
    } else if (currentRoute.section === "dashboard") {
      window.location.hash = `#/${newLang}/dashboard`;
    } else if (currentRoute.section === "exam") {
      window.location.hash = `#/${newLang}/exam`;
    } else if (currentRoute.section === "glossary") {
      window.location.hash = `#/${newLang}/glossary`;
    } else {
      window.location.hash = `#/${newLang}/${currentRoute.section}/${currentRoute.id}`;
    }
  };

  window.setGlossaryCategory = function (cat) {
    currentGlossaryCategory = cat;
    renderGlossaryView();
  };

  window.filterGlossary = function (val) {
    currentGlossarySearch = val;
    renderGlossaryView();
    const inp = document.querySelector(".gap-search-input");
    if (inp) {
      inp.focus();
      const len = inp.value.length;
      inp.setSelectionRange(len, len);
    }
  };

  window.toggleTheme = function () {
    const isLight = document.body.classList.toggle("theme-light");
    document.getElementById("theme-icon").innerText = isLight ? "☀️" : "🌙";
    localStorage.setItem("portal_theme", isLight ? "light" : "dark");
    renderMermaidDiagrams();
  };

  window.toggleSidebarSection = function (sec) {
    if (sidebarOpenSections.has(sec)) {
      sidebarOpenSections.delete(sec);
    } else {
      sidebarOpenSections.add(sec);
    }
    syncSidebarAccordions();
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
      active_framework_filter: currentDashboardFilter,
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
      updateCisoScorecard();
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

    // Search Executive Suite
    const exec = (data.executive && data.executive[currentLang]) || {};
    Object.values(exec).forEach(e => {
      if (e.title.toLowerCase().includes(q) || e.content.toLowerCase().includes(q)) {
        matches.push({
          title: `👔 ${e.title}`,
          snippet: currentLang === "tr" ? "Yönetici & Karar Destek Dokümanı" : "Executive Decision Document",
          route: `#/${currentLang}/executive/${e.key}`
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
