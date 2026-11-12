#!/usr/bin/env python3
"""
Enterprise Blockchain Security Portal: Comprehensive EN/TR Acronym & Glossary Data
Provides detailed institutional explanations in both English and Turkish for all
technical, cryptographic, architectural, and regulatory acronyms used across the portal.
"""

GLOSSARY_TERMS = [
    # --- DLT & Settlement ---
    {
        "term": "DLT",
        "category": "dlt",
        "en_full": "Distributed Ledger Technology",
        "tr_full": "Dağıtık Defter Teknolojisi",
        "en_desc": "A consensus-driven, cryptographically linked ledger replicated across multiple independent institutional nodes without a single central database administrator. Enterprise finance utilizes permissioned DLTs (such as Hyperledger Besu or Canton) to unify messaging and settlement.",
        "tr_desc": "Tek bir merkezi veritabanı yöneticisi olmaksızın birden fazla bağımsız kurumsal düğüm arasında kriptografik olarak çoğaltılan, konsensüs tabanlı defter teknolojisi. Kurumsal finansta mesajlaşma ile takası birleştirmek için izinli DLT ağları (Hyperledger Besu, Canton vb.) kullanılır.",
        "units": ["0.1", "0.3"]
    },
    {
        "term": "DvP",
        "category": "dlt",
        "en_full": "Delivery versus Payment",
        "tr_full": "Teslimat Karşılığı Ödeme (Takas Karşılığı Ödeme)",
        "en_desc": "A settlement mechanism ensuring that the transfer of securities or tokenized assets occurs if and only if the corresponding cash payment transfers simultaneously (Atomicity), eliminating Herstatt/Principal Risk.",
        "tr_desc": "Menkul kıymet veya tokenize varlık teslimatının, yalnızca ve eşzamanlı olarak nakit ödemenin gerçekleşmesi şartına bağlandığı atomik takas mekanizması. Anapara (Herstatt) riskini sıfırlar.",
        "units": ["0.1", "6.2"]
    },
    {
        "term": "PvP",
        "category": "dlt",
        "en_full": "Payment versus Payment",
        "tr_full": "Ödeme Karşılığı Ödeme",
        "en_desc": "A foreign exchange (FX) settlement mechanism guaranteeing that the final transfer of a payment in one currency takes place only if the final transfer of a payment in another currency also completes.",
        "tr_desc": "Döviz (FX) işlemlerinde bir para birimindeki ödemenin kesinleşmesinin, karşı para birimindeki ödemenin kesinleşmesine atomik olarak bağlandığı mutabakat modeli.",
        "units": ["0.1"]
    },
    {
        "term": "LSM",
        "category": "dlt",
        "en_full": "Liquidity Saving Mechanism",
        "tr_full": "Likidite Tasarruf Mekanizması",
        "en_desc": "An on-chain or middleware cycle-detection and multilateral netting engine used in Model 1 gross DvP systems to resolve circular payment dependencies (gridlock) without sacrificing settlement finality.",
        "tr_desc": "Model 1 brüt DvP sistemlerinde bankalar arası dairesel ödeme kilitlenmelerini (gridlock) çok taraflı döngü tespiti ve netleştirme ile çözen akıllı takas mekanizması.",
        "units": ["0.1"]
    },
    {
        "term": "RTGS",
        "category": "dlt",
        "en_full": "Real-Time Gross Settlement",
        "tr_full": "Gerçek Zamanlı Brüt Mutabakat",
        "en_desc": "Central bank payment infrastructure (such as TARGET2/T2, Fedwire, or EFT/FAST) settling high-value interbank funds individually in central bank money with immediate finality.",
        "tr_desc": "Merkez bankası parası üzerinden yüksek tutarlı bankalararası transferleri netleştirme beklemeksizin tekil ve anlık kesinlikle sonuçlandıran ödeme sistemi (ör. TARGET2, TCMB EFT).",
        "units": ["0.1", "4.4"]
    },
    {
        "term": "CBDC",
        "category": "dlt",
        "en_full": "Central Bank Digital Currency",
        "tr_full": "Merkez Bankası Dijital Parası",
        "en_desc": "A digital liability of a central bank. Wholesale CBDC (wCBDC) serves as the risk-free cash settlement leg for tokenized securities and interbank DvP on permissioned DLT rails.",
        "tr_desc": "Doğrudan merkez bankasının yükümlülüğü olan dijital para. Toptan CBDC (wCBDC), izinli DLT ağlarında tokenize menkul kıymet takaslarının risksiz nakit bacağını oluşturur.",
        "units": ["0.1", "0.4"]
    },
    {
        "term": "BFT / QBFT",
        "category": "dlt",
        "en_full": "Byzantine Fault Tolerance / Quorum BFT",
        "tr_full": "Bizans Hata Toleransı / Quorum BFT",
        "en_desc": "Deterministic consensus protocols tolerating up to f malicious/faulty nodes out of N >= 3f + 1 validators while guaranteeing zero-fork, single-block immediate settlement finality required by EU Directive 98/26/EC.",
        "tr_desc": "N >= 3f + 1 doğrulayıcı arasında en fazla f kötü niyetli/arızalı düğümü tolere ederek sıfır çatallanma (zero-fork) ve tek blokta anlık hukuki kesinlik sağlayan deterministik mutabakat algoritmaları.",
        "units": ["0.3", "1.3"]
    },
    {
        "term": "MEV",
        "category": "dlt",
        "en_full": "Maximal Extractable Value",
        "tr_full": "Maksimum Çıkarılabilir Değer",
        "en_desc": "Value extracted by validators or observers reordering, inserting, or censoring pending mempool transactions (front-running / sandwich attacks). Mitigated in wholesale finance via private mempools and threshold encryption.",
        "tr_desc": "Doğrulayıcıların veya gözlemcilerin mempool'daki bekleyen işlemleri öne geçerek (front-running) veya sıralamayı değiştirerek elde ettiği haksız kazanç. Özel mempool ve eşik şifreleme ile önlenir.",
        "units": ["0.1", "1.3"]
    },
    {
        "term": "ISO 20022",
        "category": "dlt",
        "en_full": "ISO 20022 Universal Financial Industry Message Scheme",
        "tr_full": "ISO 20022 Evrensel Finansal Mesajlaşma Standardı",
        "en_desc": "Global XML/JSON financial messaging standard (e.g., pacs.008, camt.053) bridged to DLT smart contracts via middleware. Requires strict idempotency and fixed-point decimal conversion.",
        "tr_desc": "Geleneksel bankacılık ile DLT akıllı sözleşmeleri arasındaki ara katmanda kullanılan küresel finansal mesajlaşma standardı (pacs.008, camt.053). Mükerrer işlem engelleme ve kesin ondalık dönüşüm gerektirir.",
        "units": ["4.4"]
    },

    # --- Cryptography & Custody ---
    {
        "term": "HSM",
        "category": "crypto",
        "en_full": "Hardware Security Module",
        "tr_full": "Donanımsal Güvenlik Modülü",
        "en_desc": "Tamper-resistant physical cryptographic appliance (certified to FIPS 140-3 Level 3/4) that generates, stores, and uses root keys inside hardware boundaries with active tamper-zeroization.",
        "tr_desc": "Kök kriptografik anahtarları fiziksel donanım sınırı içinde üreten, saklayan ve fiziksel müdahale anında belleği sıfırlayan (zeroization) FIPS 140-3 Seviye 3/4 sertifikalı güvenlik donanımı.",
        "units": ["2.1", "2.2"]
    },
    {
        "term": "MPC-TSS",
        "category": "crypto",
        "en_full": "Multi-Party Computation — Threshold Signature Scheme",
        "tr_full": "Çok Taraflı Hesaplama — Eşik İmza Şeması",
        "en_desc": "Cryptographic protocol (e.g., CGGMP21, FROST) splitting key generation and signing across independent nodes so the full private key is never reconstructed in one place, eliminating single points of failure.",
        "tr_desc": "Özel anahtarı hiçbir zaman tek bir yerde birleştirmeden dağıtık düğümlerin kısmi imzalarla ortak imza üretmesini sağlayan (CGGMP21, FROST) ve tek hata noktasını ortadan kaldıran kriptografik mimari.",
        "units": ["2.3", "2.4"]
    },
    {
        "term": "CGGMP21",
        "category": "crypto",
        "en_full": "Canetti-Gennaro-Goldfeder-Makriyannis-Peled 2021 Protocol",
        "tr_full": "CGGMP21 Eşik ECDSA Protokolü",
        "en_desc": "State-of-the-art institutional threshold ECDSA protocol supporting identifiable aborts, pre-signing for low latency, and proactive key share refresh without changing the public blockchain address.",
        "tr_desc": "Hatalı/kötü niyetli imzalayıcıyı tespit edebilen (identifiable abort), düşük gecikmeli ön-imzalama ve genel adresi değiştirmeden proaktif pay yenileme sunan modern eşik ECDSA protokolü.",
        "units": ["2.3"]
    },
    {
        "term": "FROST",
        "category": "crypto",
        "en_full": "Flexible Round-Optimized Schnorr Threshold Signatures",
        "tr_full": "FROST Eşik Schnorr İmza Protokolü",
        "en_desc": "Two-round threshold Schnorr signature scheme offering high signing throughput and compact multi-party signatures for modern digital asset networks.",
        "tr_desc": "İki turlu (two-round) düşük gecikmeli yapısıyla yüksek hızlı ve kompakt çok taraflı imza üreten modern Schnorr eşik imza şeması.",
        "units": ["2.3"]
    },
    {
        "term": "FIPS 140-3",
        "category": "crypto",
        "en_full": "Federal Information Processing Standard 140-3",
        "tr_full": "FIPS 140-3 Kriptografik Modül Güvenlik Standardı",
        "en_desc": "NIST standard specifying security requirements for cryptographic modules across 4 levels. Institutional custody mandates Level 3 or Level 4 for physical tamper detection and automatic key zeroization.",
        "tr_desc": "Kriptografik donanım ve yazılım modülleri için 4 seviyeli güvenlik şartlarını belirleyen NIST standardı. Kurumsal saklamada fiziksel kurcalama koruması ve sıfırlama için Seviye 3/4 zorunludur.",
        "units": ["2.2"]
    },
    {
        "term": "PKCS#11",
        "category": "crypto",
        "en_full": "Public-Key Cryptography Standards #11 (Cryptoki)",
        "tr_full": "PKCS#11 Kriptografik Token Arayüz Standardı",
        "en_desc": "Platform-independent API governing communication with HSMs. Institutional policies enforce `CKA_EXTRACTABLE=FALSE` and `CKA_SENSITIVE=TRUE` so private keys can never be exported in plaintext.",
        "tr_desc": "Uygulamaların HSM cihazlarıyla iletişim kurmasını sağlayan standart API. Anahtarların dışarıya düz metin çıkarılmasını önlemek için `CKA_EXTRACTABLE=FALSE` ayarı zorunludur.",
        "units": ["2.2"]
    },
    {
        "term": "EIP-712",
        "category": "crypto",
        "en_full": "Ethereum Improvement Proposal 712 (Typed Structured Data Hashing)",
        "tr_full": "EIP-712 Yapılandırılmış Veri İmzalama Standardı",
        "en_desc": "Standard enabling human-readable structured transaction payloads rather than opaque hex strings, forming the basis of Cryptographic Intent Binding (WYSIWYS) against blind-signing attacks.",
        "tr_desc": "Kullanıcıların anlamsız hex verisi yerine insan-okunabilir yapılandırılmış alanları (tutar, alıcı, sözleşme) görerek imzalamasını sağlayan ve kör imzalama saldırılarını önleyen standart.",
        "units": ["2.4"]
    },
    {
        "term": "PQC",
        "category": "crypto",
        "en_full": "Post-Quantum Cryptography",
        "tr_full": "Kuantum Sonrası Kriptografi",
        "en_desc": "Cryptographic algorithms (such as NIST ML-DSA and ML-KEM) designed to resist Shor's and Grover's algorithms on quantum computers, deployed via crypto-agile hybrid architectures.",
        "tr_desc": "Kuantum bilgisayarların klasik açık anahtarlı şifrelemeyi kırma riskine karşı geliştirilen (NIST ML-DSA, ML-KEM) ve kriptografik çeviklikle entegre edilen yeni nesil algoritmalar.",
        "units": ["0.2"]
    },
    {
        "term": "TEE",
        "category": "crypto",
        "en_full": "Trusted Execution Environment",
        "tr_full": "Güvenilir Yürütme Ortamı",
        "en_desc": "Hardware-enforced isolated memory enclaves (Intel SGX, AMD SEV-SNP, AWS Nitro Enclaves) that encrypt runtime RAM so even root OS admins or cloud hypervisors cannot inspect keys or transaction data.",
        "tr_desc": "İşlemci düzeyinde belleği şifreleyerek (Intel SGX, AMD SEV-SNP, AWS Nitro) bulut sağlayıcısı veya root sistem yöneticisinin dahi RAM'deki anahtarları okumasını engelleyen donanımsal izole alan.",
        "units": ["3.3"]
    },
    {
        "term": "DEK / KEK",
        "category": "crypto",
        "en_full": "Data Encryption Key / Key Encryption Key",
        "tr_full": "Veri Şifreleme Anahtarı / Anahtar Şifreleme Anahtarı",
        "en_desc": "Envelope encryption hierarchy where per-record DEKs encrypt sensitive off-chain PII and are themselves wrapped by an HSM-backed KEK. Destroying a user's DEK executes GDPR/KVKK crypto-shredding.",
        "tr_desc": "Zarf şifreleme (envelope encryption) hiyerarşisi. Kişisel verileri şifreleyen kullanıcıya özel DEK anahtarları HSM içindeki KEK ile korunur; DEK imha edildiğinde veri kalıcı olarak silinmiş sayılır.",
        "units": ["5.3"]
    },

    # --- Infrastructure & Smart Contracts ---
    {
        "term": "mTLS",
        "category": "infra",
        "en_full": "Mutual Transport Layer Security",
        "tr_full": "Karşılıklı Taşıma Katmanı Güvenliği",
        "en_desc": "Zero-Trust network authentication requiring both client and server nodes to present and verify X.509 certificates before establishing consortium P2P or Sentry-to-Validator connections.",
        "tr_desc": "Sıfır Güven ağ mimarisinde hem bağlanan istemci hem de sunucu düğümün X.509 sertifikasıyla birbirini kriptografik olarak doğrulamasını zorunlu kılan şifreli iletişim protokolü.",
        "units": ["3.1", "3.2"]
    },
    {
        "term": "eBPF",
        "category": "infra",
        "en_full": "Extended Berkeley Packet Filter",
        "tr_full": "Genişletilmiş Berkeley Paket Filtresi",
        "en_desc": "Linux kernel technology enabling tamper-resistant, ultra-low-overhead observability into syscalls (`execve`), file reads, and network sockets on validator and MPC signer hosts.",
        "tr_desc": "DLT doğrulayıcı ve MPC düğümlerinde sistem çağrılarını (`execve`), dosya erişimlerini ve ağ soketlerini performans kaybı olmadan çekirdek düzeyinde izleyen güvenlik telemetri teknolojisi.",
        "units": ["3.2", "6.1"]
    },
    {
        "term": "EIP-3076",
        "category": "infra",
        "en_full": "Validator Client Interchange Format (Slashing Protection)",
        "tr_full": "EIP-3076 Doğrulayıcı Slashing Koruma Standardı",
        "en_desc": "Standardized JSON format tracking monotonic signing watermarks (slots/epochs) across validator migrations and disaster recovery failovers to strictly prevent double-signing slashing penalties.",
        "tr_desc": "Doğrulayıcı düğümler yedek veri merkezine taşınırken daha önce imzalanmış blok/epoch geçmişini aktararak çift imzalama (slashing) cezasını önleyen standart değişim formatı.",
        "units": ["3.4"]
    },
    {
        "term": "ERC-3643",
        "category": "infra",
        "en_full": "T-REX Permissioned Security Token Standard",
        "tr_full": "ERC-3643 (T-REX) İzinli Menkul Kıymet Token Standardı",
        "en_desc": "Institutional security token standard enforcing pre-transfer KYC/AML compliance, jurisdiction rules, asset freezing, and regulated key recovery via ONCHAINID identity registries.",
        "tr_desc": "ONCHAINID kimlik kayıt sistemi aracılığıyla her transfer öncesinde KYC/AML uyumunu, ülke kısıtlamalarını, varlık dondurmayı ve yasal kurtarmayı zorunlu kılan kurumsal token standardı.",
        "units": ["4.1"]
    },
    {
        "term": "ERC-7265",
        "category": "infra",
        "en_full": "Smart Contract Circuit Breaker Standard",
        "tr_full": "ERC-7265 Akıllı Sözleşme Devre Kesici Standardı",
        "en_desc": "Automated on-chain defense standard that rate-limits net asset outflows over rolling time windows, instantly halting catastrophic treasury drains without bricking normal operations.",
        "tr_desc": "Belirli zaman penceresindeki net varlık çıkışlarını hız sınırına (rate-limit) bağlayarak anormal fon boşaltma saldırılarını saniyeler içinde otomatik durduran devre kesici standardı.",
        "units": ["6.3"]
    },
    {
        "term": "ONCHAINID",
        "category": "infra",
        "en_full": "Decentralized Identity Claims Registry for ERC-3643",
        "tr_full": "ERC-3643 İçin Zincir Üstü Kimlik Doğrulama Kaydı",
        "en_desc": "Smart contract identity system binding cryptographic investor addresses to signed regulatory claims (KYC, Accredited Investor, Jurisdiction) issued by authorized compliance registrars.",
        "tr_desc": "Yatırımcı cüzdanlarını yetkili kurumlarca imzalanmış KYC, nitelikli yatırımcı ve yargı alanı beyanlarına bağlayan akıllı sözleşme kimlik sistemi.",
        "units": ["4.1"]
    },
    {
        "term": "TWAP",
        "category": "infra",
        "en_full": "Time-Weighted Average Price",
        "tr_full": "Zaman Ağırlıklı Ortalama Fiyat",
        "en_desc": "Oracle price aggregation method averaging asset prices over a defined block/time window to neutralize single-block flash loan price manipulation exploits.",
        "tr_desc": "Tek blokluk flaş kredi (flash loan) fiyat manipülasyonlarını etkisizleştirmek için varlık fiyatını belirli zaman aralığındaki ağırlıklı ortalamayla hesaplayan oracle mekanizması.",
        "units": ["4.4"]
    },

    # --- GRC, Risk & SecOps ---
    {
        "term": "DORA",
        "category": "grc",
        "en_full": "EU Digital Operational Resilience Act (Regulation 2022/2554)",
        "tr_full": "AB Dijital Operasyonel Dayanıklılık Yasası (2022/2554)",
        "en_desc": "Binding EU regulation governing ICT risk management (Art. 9), anomaly detection (Art. 10), rapid incident reporting (Art. 19), and Threat-Led Penetration Testing (Art. 26 TLPT) for financial entities.",
        "tr_desc": "AB finansal kurumları için BİT risk yönetimi (Md. 9), anomali tespiti (Md. 10), sıkı olay bildirimi (Md. 19) ve Tehdit Odaklı Sızma Testlerini (Md. 26 TLPT) zorunlu kılan bağlayıcı tüzük.",
        "units": ["5.1", "6.1", "6.4"]
    },
    {
        "term": "TLPT / TIBER-EU",
        "category": "grc",
        "en_full": "Threat-Led Penetration Testing / Threat Intelligence-Based Ethical Red Teaming",
        "tr_full": "Tehdit Odaklı Sızma Testi (TLPT) / TIBER-EU Kırmızı Takım Tatbikatı",
        "en_desc": "Mandatory 3-year live production red-teaming framework under DORA Art. 26 driven by real-world threat intelligence under strict White Team risk controls.",
        "tr_desc": "DORA Madde 26 uyarınca kritik finansal kurumların en az 3 yılda bir gerçek tehdit istihbaratına dayalı olarak canlı üretim sistemlerinde yürüttüğü kırmızı takım tatbikatı çerçevesi.",
        "units": ["5.1"]
    },
    {
        "term": "MiCA",
        "category": "grc",
        "en_full": "EU Markets in Crypto-Assets Regulation (Regulation 2023/1114)",
        "tr_full": "AB Kripto Varlık Piyasaları Tüzüğü (2023/1114)",
        "en_desc": "Comprehensive EU regulatory framework for crypto-asset service providers (CASPs), requiring strict client asset segregation, custody liability, whitepaper disclosures, and market abuse prevention.",
        "tr_desc": "AB genelinde kripto varlık hizmet sağlayıcıları (CASP) için kesin müşteri varlık ayrımı, saklama sorumluluğu, izahname şeffaflığı ve piyasa suistimali önleme kuralları getiren tüzük.",
        "units": ["0.4", "5.4"]
    },
    {
        "term": "BCBS SCO60",
        "category": "grc",
        "en_full": "Basel Committee on Banking Supervision — Cryptoasset Exposures Standard",
        "tr_full": "Basel Bankacılık Denetim Komitesi — Kripto Varlık Risk Standartları (SCO60)",
        "en_desc": "Global prudential banking standard classifying tokenized assets into Group 1a (traditional asset equivalence), Group 1b (effective stabilization), and Group 2b (1250% punitive risk weight).",
        "tr_desc": "Bankaların bilançolarındaki dijital varlıkları Grup 1a (geleneksel menkul kıymet eşdeğeri), Grup 1b ve Grup 2b (%1250 cezai risk ağırlığı) olarak sınıflandıran küresel sermaye yeterliliği standardı.",
        "units": ["0.4", "5.4"]
    },
    {
        "term": "CPMI-IOSCO PFMI",
        "category": "grc",
        "en_full": "Principles for Financial Market Infrastructures",
        "tr_full": "Finansal Piyasa Altyapıları İlkeleri",
        "en_desc": "Global standards for clearing and settlement systems, mandating explicit settlement finality (Principle 8), liquidity risk controls (Principle 7), and central bank money settlement (Principle 9).",
        "tr_desc": "Takas ve mutabakat altyapıları için mutabakat kesinliği (İlke 8), likidite risk yönetimi (İlke 7) ve merkez bankası parasıyla takas (İlke 9) şartlarını koyan küresel standartlar.",
        "units": ["0.1"]
    },
    {
        "term": "CCSS",
        "category": "grc",
        "en_full": "CryptoCurrency Security Standard",
        "tr_full": "Kripto Para Güvenlik Standardı",
        "en_desc": "Industry standard defining 10 specialized custody security aspects (key generation, wallet creation, compromise recovery, audit logs) across 3 maturity levels; Level 3 is the institutional benchmark.",
        "tr_desc": "Dijital varlık saklama sistemleri için anahtar üretimi, cüzdan yönetimi ve denetim izlerini 3 olgunluk seviyesinde tanımlayan küresel güvenlik standardı (Kurumsal hedef: Seviye 3).",
        "units": ["2.1", "5.2"]
    },
    {
        "term": "ZK-PoR",
        "category": "grc",
        "en_full": "Zero-Knowledge Proof of Reserve",
        "tr_full": "Sıfır Bilgi Rezerv İspatı",
        "en_desc": "Cryptographic solvency proof combining Merkle Sum Trees and ZK-SNARK/STARK range proofs to verify liabilities <= on-chain reserves without exposing individual client balances.",
        "tr_desc": "Merkle Toplam Ağacı ve sıfır bilgi aralık kanıtlarıyla (balance >= 0) müşteri bakiyelerini ifşa etmeden kurumun tam ödeme gücünü matematiksel olarak ispatlayan sistem.",
        "units": ["5.4"]
    },
    {
        "term": "KYT",
        "category": "grc",
        "en_full": "Know Your Transaction",
        "tr_full": "İşlemini Tanı (Zincir Üstü Risk & Yaptırım Taraması)",
        "en_desc": "Real-time pre-transaction blockchain analytics screening counterparty addresses against OFAC/UN/MASAK sanctions, darknet clusters, and multi-hop mixer exposure prior to cryptographic signing.",
        "tr_desc": "İşlem kriptografik olarak imzalanmadan önce karşı adresin yaptırım listeleri, mikserler ve yasa dışı kümelerle çok sıçramalı (multi-hop) ilişkisini tarayan önleyici uyum motoru.",
        "units": ["6.2"]
    },
    {
        "term": "SIEM / SOC",
        "category": "grc",
        "en_full": "Security Information and Event Management / Security Operations Center",
        "tr_full": "Güvenlik Bilgi ve Olay Yönetimi / Güvenlik Operasyon Merkezi",
        "en_desc": "Unified 4-layer telemetry correlation platform ingesting eBPF host syscalls, P2P/consensus health, smart contract events, and MPC/HSM policy logs for real-time P1 threat detection.",
        "tr_desc": "eBPF çekirdek kayıtlarını, P2P ağ sağlığını, akıllı sözleşme olaylarını ve MPC/HSM politika loglarını tek ekranda korele ederek gerçek zamanlı P1 alarm üreten izleme merkezi.",
        "units": ["6.1"]
    },
    {
        "term": "STRIDE-LM",
        "category": "grc",
        "en_full": "Spoofing, Tampering, Repudiation, Information Disclosure, DoS, Elevation of Privilege + Lateral Movement",
        "tr_full": "STRIDE + Yanal Hareket (Lateral Movement) Tehdit Modellemesi",
        "en_desc": "Enterprise threat modeling methodology extended with Lateral Movement (-LM) to capture attack paths pivoting from traditional IT/CI-CD pipelines into DLT signing planes.",
        "tr_desc": "Geleneksel IT ve CI/CD sistemlerinden sıçrayarak (Lateral Movement) kriptografik imzalama ve doğrulayıcı katmanlarına ulaşan saldırı zincirlerini modelleyen metodoloji.",
        "units": ["1.2", "B.1"]
    },
    {
        "term": "FAIR-CAM",
        "category": "grc",
        "en_full": "Factor Analysis of Information Risk — Controls Analytics Model",
        "tr_full": "Bilgi Riski Faktör Analizi — Kontrol Analitiği Modeli",
        "en_desc": "Quantitative Monte Carlo risk modeling framework translating technical vulnerabilities and control effectiveness into Annualized Loss Expectancy (ALE), 99% VaR, and Return on Security Investment (ROSI).",
        "tr_desc": "Teknik zafiyetleri ve güvenlik kontrollerinin etkinliğini Monte Carlo simülasyonlarıyla parasal Yıllık Beklenen Kayıp (ALE) ve %99 VaR metriklerine çeviren sayısal risk modeli.",
        "units": ["B.3"]
    },
    {
        "term": "TMaC",
        "category": "grc",
        "en_full": "Threat Modeling as Code",
        "tr_full": "Kod Olarak Tehdit Modelleme",
        "en_desc": "DevSecOps practice defining system components, trust boundaries, and mandatory mitigations in version-controlled YAML/JSON graphs so CI/CD pipelines fail-closed if critical controls are missing.",
        "tr_desc": "Sistem bileşenlerini, güven sınırlarını ve zorunlu kontrolleri sürüm kontrollü kod olarak tanımlayıp eksik kontrolde CI/CD dağıtımını otomatik durduran (fail-closed) DevSecOps yaklaşımı.",
        "units": ["B.4"]
    },

    # --- Türkiye National Annex ---
    {
        "term": "SPK",
        "category": "turkey",
        "en_full": "Capital Markets Board of Türkiye (Sermaye Piyasası Kurulu)",
        "tr_full": "Türkiye Cumhuriyeti Sermaye Piyasası Kurulu",
        "en_desc": "National capital markets regulator governing Crypto Asset Service Providers (KVHS) under Law No. 6362 (amended by Law No. 7518), mandating client asset segregation, cold wallet custody ratios, and licensing.",
        "tr_desc": "6362 sayılı Sermaye Piyasası Kanunu (7518 S.K. değişiklikleri) kapsamında Türkiye'deki KVHS'leri ve saklama kuruluşlarını düzenleyen, müşteri varlık ayrımı ve soğuk cüzdan kurallarını belirleyen otorite.",
        "units": ["2.1", "2.4", "5.4"]
    },
    {
        "term": "BDDK",
        "category": "turkey",
        "en_full": "Banking Regulation and Supervision Agency (Bankacılık Düzenleme ve Denetleme Kurumu)",
        "tr_full": "Bankacılık Düzenleme ve Denetleme Kurumu",
        "en_desc": "Turkish banking regulator enforcing strict domestic hosting of primary and secondary information systems (Articles 9, 10, 33) and banking/customer secrecy rules for bank-led DLT initiatives.",
        "tr_desc": "Bilgi Sistemleri Yönetmeliği Madde 9, 10 ve 33 kapsamında birincil ve ikincil bankacılık sistemlerinin yurt içinde barındırılmasını ve müşteri sırrının korunmasını zorunlu kılan düzenleyici kurum.",
        "units": ["1.4", "3.1", "5.3"]
    },
    {
        "term": "TÜBİTAK BİLGEM",
        "category": "turkey",
        "en_full": "Informatics and Information Security Research Center of TÜBİTAK",
        "tr_full": "TÜBİTAK Bilişim ve Bilgi Güvenliği İleri Teknolojiler Araştırma Merkezi",
        "en_desc": "National technical authority setting cryptographic infrastructure, FIPS 140-3 Level 3+ HSM, split-knowledge key ceremony, and security audit criteria (Sections 3 & 4) for Turkish KVHS platforms.",
        "tr_desc": "KVHS'lerin bilgi sistemleri ve teknolojik altyapılarına ilişkin kriterleri (Bölüm 3 & 4), FIPS 140-3 L3+ HSM ve çoklu anahtar töreni standartlarını belirleyen ulusal teknik otorite.",
        "units": ["2.1", "2.2", "3.3"]
    },
    {
        "term": "MASAK",
        "category": "turkey",
        "en_full": "Financial Crimes Investigation Board (Mali Suçları Araştırma Kurulu)",
        "tr_full": "Mali Suçları Araştırma Kurulu",
        "en_desc": "Turkish AML/CFT financial intelligence unit enforcing Law No. 5549 and Communiqué No. 21, mandating pre-transaction KYT screening, Travel Rule messaging, and suspicious transaction reporting (STR).",
        "tr_desc": "5549 sayılı Kanun ve 21 No'lu Tebliğ kapsamında işlem öncesi KYT taraması, Seyahat Kuralı (Travel Rule) ve şüpheli işlem bildirimlerini (ŞİB) denetleyen mali istihbarat kurumu.",
        "units": ["6.2"]
    },
    {
        "term": "KVKK",
        "category": "turkey",
        "en_full": "Personal Data Protection Authority (Kişisel Verileri Koruma Kurumu — Law No. 6698)",
        "tr_full": "Kişisel Verileri Koruma Kurumu (6698 Sayılı Kanun)",
        "en_desc": "National data protection authority enforcing Law No. 6698 Articles 7 (erasure via off-chain crypto-shredding) and 9 (strict cross-border data transfer controls on distributed nodes).",
        "tr_desc": "6698 sayılı Kanun Madde 7 (kriptografik imha ile veri silme) ve Madde 9 (dağıtık düğümlerde yurt dışına veri aktarım kısıtları) hükümlerini uygulayan ulusal veri koruma kurumu.",
        "units": ["4.1", "5.3"]
    },
    {
        "term": "TCMB",
        "category": "turkey",
        "en_full": "Central Bank of the Republic of Türkiye (Türkiye Cumhuriyet Merkez Bankası)",
        "tr_full": "Türkiye Cumhuriyet Merkez Bankası",
        "en_desc": "Central bank overseeing wholesale payment finality, the 2021 Regulation Disallowing Crypto Assets in Retail Payments, and institutional CBDC / RTGS settlement separation.",
        "tr_desc": "Toptan ödeme sistemlerinin kesinliğini, 2021 tarihli Ödemelerde Kripto Varlıkların Kullanılmamasına Dair Yönetmeliği ve Dijital Türk Lirası / RTGS ayrımını yöneten merkez bankası.",
        "units": ["0.1", "4.1", "4.4"]
    },
    {
        "term": "KVHS",
        "category": "turkey",
        "en_full": "Crypto Asset Service Provider (Kripto Varlık Hizmet Sağlayıcı)",
        "tr_full": "Kripto Varlık Hizmet Sağlayıcı (Borsa & Saklama Kuruluşu)",
        "en_desc": "Legal entity classification under Turkish Law No. 7518 encompassing crypto-asset trading platforms and institutional custodians regulated by SPK and audited against TÜBİTAK BİLGEM criteria.",
        "tr_desc": "7518 sayılı Kanun ile tanımlanan, SPK tarafından yetkilendirilen ve TÜBİTAK BİLGEM teknik kriterlerine tabi kripto varlık alım satım platformları ile saklama kuruluşları.",
        "units": ["2.1", "5.4"]
    }
]
