# Enterprise DLT & Digital Asset Security

A dual-language (**English / Turkish**) reference architecture, operational playbook, and hands-on verification platform for digital assets and blockchain security in global financial institutions (FIs).

---

## Core Philosophy

Enterprise digital asset security differs fundamentally from retail Web3/DeFi bug bounties. This curriculum and laboratory suite addresses mission-critical institutional requirements:
- **Atomic Settlement & Finality:** Delivery versus Payment (DvP) and Payment versus Payment (PvP) eliminating counterparty credit and settlement risks.
- **Institutional Custody & Key Lifecycle:** Multi-Party Computation (MPC-TSS: CGGMP21/FROST), Hardware Security Modules (FIPS 140-3 Level 3/4), and End-to-End Cryptographic Intent Binding (FIDO2/WebAuthn + EIP-712).
- **Zero-Trust Node Infrastructure:** Validator isolation via Sentry Node topologies, confidential computing (AWS Nitro Enclaves / Intel TDX / AMD SEV-SNP), Tetragon eBPF kernel enforcement, and EIP-3076 monotonic slashing protection.
- **Enterprise Smart Contracts & Middleware:** ERC-3643 (T-REX) permissioned tokens with ONCHAINID, multi-paradigm security (EVM, R3 Corda, DAML Canton), formal verification (Certora CVL / Halmos), and SWIFT ISO 20022 transactional outbox integration.
- **Regulatory Resilience (GRC):** DORA Article 26 Threat-Led Penetration Testing (TLPT / TIBER-EU), MiCA reserve segregation, GDPR Article 17 cryptographic shredding, and Basel Committee (BCBS SCO60) capital standards.
- **Unified SecOps & Incident Response:** Correlating 4-layer off-chain/on-chain telemetry into enterprise SIEMs, pre-transaction KYT & FATF Travel Rule (IVMS101), automated ERC-7265 circuit breakers, and LiME zero-reboot forensics.
- **Enterprise Threat Modeling (Bonus Module):** STRIDE-LM taxonomy (Legal & Market manipulation), 8-boundary DFD deconstruction, FAIR-CAM 10,000-run Monte Carlo risk engines ($\text{ALE}$ & $\text{VaR}_{99\%}$), and Threat Modeling as Code (TMaC).

---

## Repository Structure

```text
enterprise-blockchain-security/
├── .github/workflows/
│   └── ci-verification.yml                 # Automated CI gate (Mermaid + Parity + 42 Lab Tests)
├── docs/                                   # Dual-Language Docs-as-Code Playbook
│   ├── pages/
│   │   ├── en/                             # 32 Canonical English Units (Module 0 to Bonus)
│   │   └── tr/                             # 32 Canonical Turkish Units (Modül 0 to Bonus)
│   ├── archive/reviews/                    # 16 Historical Argon Gap Analysis Audits (0.R to B.R)
│   ├── components/                         # Interactive MDX Checklist & Matrix components
│   └── assets/diagrams/                    # Architectural diagrams
├── executive/                              # C-Level Strategic Suite & Decision Frameworks
│   ├── en/                                 # English Board Briefing & Decision Trees
│   │   ├── EXECUTIVE_BRIEFING.md           # Board Presentation Deck & 90/180/360-Day Roadmap
│   │   ├── ARCHITECTURE_DECISION_FRAMEWORKS.md # HSM vs MPC, Besu vs Canton Decision Trees
│   │   └── INCIDENT_RESPONSE_GOLDEN_HOUR.md # T+0 to T+60 Min Crisis Runbook
│   └── tr/                                 # Türkçe Yönetim Kurulu Sunumu & Karar Ağaçları
│       ├── EXECUTIVE_BRIEFING.md           # Yönetim Kurulu Sunumu & 90/180/360 Günlük Plan
│       ├── ARCHITECTURE_DECISION_FRAMEWORKS.md # Mimari Karar Ağaçları ve Karşılaştırma Matrisleri
│       └── INCIDENT_RESPONSE_GOLDEN_HOUR.md # Olay Müdahale Altın Saat Kılavuzu
├── labs/                                   # Executable Hands-on Verification Labs
│   ├── lab-00-dvp-atomic-settlement/       # DvP Model 1/2 Atomic Swap, LSM Netting & Basel BCBS SCO60 (5/5 tests)
│   ├── lab-01-consensus-bft-simulation/    # QBFT Consensus State Machine & Sentry mTLS Firewall (5/5 tests)
│   ├── lab-02-mpc-intent-binding/          # FIDO2 EIP-712 Intent Binding & MPC Policy Engine (4/4 tests)
│   ├── lab-03-besu-sentry-cluster/         # 4-node Besu QBFT + Sentry Isolation + EIP-3076 (4/4 tests)
│   ├── lab-04-erc3643-verification/        # ERC-3643 Permissioned Token & 10k Invariant Fuzzing (5/5 tests)
│   ├── lab-05-zk-por-crypto-shredding/     # ZK Proof of Reserve & GDPR Article 17 Shredding (6/6 tests)
│   ├── lab-06-siem-circuit-breaker/        # 4-Layer SIEM Telemetry & ERC-7265 Circuit Breaker (6/6 tests)
│   └── lab-bonus-threat-modeling/          # Programmatic TMaC Graph & FAIR-CAM Monte Carlo (7/7 tests)
├── portal/                                 # Zero-Dependency Dual-Language Interactive Web Portal
│   ├── index.html                          # Single-page documentation, CISO audit & exam app
│   ├── app.js                              # i18n client router, SVG renderer & checklist engine
│   ├── styles.css                          # Modern institutional dark/light fintech theme
│   ├── build_portal.py                     # Static knowledge compiler
│   └── portal_data.js                      # Compiled structured curriculum, labs & executive data
├── scripts/                                # Master QA, Linter, Packager and CISO Audit Tooling
│   ├── verify_all.py                       # Master verification runner (Mermaid + Parity + 42/42 Tests + Portal)
│   ├── serve_portal.py                     # Local web portal server launcher (Zero-dependency)
│   ├── package_airgap.py                   # Air-gapped intranet distribution packager (.zip)
│   └── ciso_audit_scorecard.py             # CISO Readiness Scorecard, JSON & HTML Exporter (206 Controls)
├── tracking/                               # Docs-as-Code i18n Governance & Regulatory Catalogs
│   ├── README.md                           # Bilingual documentation portal router
│   ├── en/                                 # Pure English Tracking Assets
│   │   ├── MASTER_THREAT_CATALOG.md        # Consolidated 221 Threat Vectors (STRIDE-LM & CVSS v3.1)
│   │   ├── TR_REGULATORY_CROSSWALK.md      # Specialized Türkiye Regulatory Annex (SPK, BDDK, TÜBİTAK, MASAK, KVKK)
│   │   ├── COMPLIANCE_TRACEABILITY.md      # Global (DORA, MiCA, BCBS, NIST) & National compliance mapping
│   │   └── ROADMAP.md                      # Milestone & unit delivery tracker (100% Complete)
│   └── tr/                                 # Pure Turkish Tracking Assets
│       ├── MASTER_THREAT_CATALOG.md        # 221 Kurumsal Tehdit Vektörü Kataloğu (STRIDE-LM ve CVSS v3.1)
│       ├── TR_REGULATORY_CROSSWALK.md      # Türkiye Cumhuriyeti Özel Mevzuat Eşleştirmesi (SPK, BDDK, TÜBİTAK, MASAK)
│       ├── COMPLIANCE_TRACEABILITY.md      # Küresel ve ulusal uyum izlenebilirlik matrisi
│       └── ROADMAP.md                      # Teslimat takip çizelgesi (100% Tamamlandı)
└── README.md
```

---

## Curriculum Overview

| Module | Title (EN / TR) | Units | Companion Lab | Status |
| :--- | :--- | :---: | :--- | :---: |
| **Module 0** | DLT & Digital Asset Fundamentals / DLT ve Dijital Varlık Temelleri | `0.1` – `0.4` | **Lab 0** (`5/5 Passed`) | 🟢 |
| **Module 1** | Threat Landscape & Architecture / Tehdit Modeli ve Güvenlik Mimarisi | `1.1` – `1.4` | **Lab 1** (`5/5 Passed`) | 🟢 |
| **Module 2** | Institutional Custody & Key Mgt / Kurumsal Saklama ve Anahtar Yönetimi | `2.1` – `2.4` | **Lab 2** (`4/4 Passed`) | 🟢 |
| **Module 3** | Secure Infrastructure & Nodes / Güvenli Altyapı ve Düğüm Operasyonları | `3.1` – `3.4` | **Lab 3** (`4/4 Passed`) | 🟢 |
| **Module 4** | Smart Contracts, Oracles & Middleware / Akıllı Sözleşmeler ve Ara Katman | `4.1` – `4.4` | **Lab 4** (`5/5 Passed`) | 🟢 |
| **Module 5** | Governance, Risk & Compliance (GRC) / Yönetişim, Risk ve Uyumluluk | `5.1` – `5.4` | **Lab 5** (`6/6 Passed`) | 🟢 |
| **Module 6** | SecOps, Monitoring & Incident Response / SecOps, İzleme ve Olay Müdahale | `6.1` – `6.4` | **Lab 6** (`6/6 Passed`) | 🟢 |
| **Bonus** | Enterprise Threat Modeling / Kurumsal Tehdit Modellemesi (STRIDE-LM) | `B.1` – `B.4` | **Bonus Lab** (`7/7 Passed`) | 🟢 |

---

## Quick Start & Verification

### 1. Launch the Interactive Web Portal (Zero-Dependency)
Serve the dual-language institutional documentation portal, live Mermaid architecture diagrams, CISO readiness dashboard, and certification exam locally with one command:

```bash
python3 scripts/serve_portal.py
# 🇹🇷 Ana Sayfa (TR): http://localhost:8080/#/tr/home
# 🇬🇧 Home Page (EN): http://localhost:8080/#/en/home
# 📊 CISO Dashboard: http://localhost:8080/#/tr/dashboard
# 🎓 Security Exam:  http://localhost:8080/#/tr/exam
```

### 2. Package for Air-Gapped Intranet Distribution
Package the entire portal, offline assets, curriculum, labs, executive briefs, and a standalone server into an air-gapped distribution archive (`dist/enterprise_blockchain_security_airgap.zip`):

```bash
python3 scripts/package_airgap.py
```

### 3. Run the Master QA & Verification Suite
Verify 388 Mermaid diagrams across 240 markdown files, audit 1:1 EN/TR structural parity (221 canonical threats, 206 checklist controls, tracking and executive files), and execute all 42 automated lab tests with a single command:

```bash
python3 scripts/verify_all.py
```

### 4. Generate the CISO & Auditor Readiness Scorecard
View the 206 architectural sign-off controls across all modules or export machine-readable JSON/HTML audit templates:

```bash
# Console summary (English or Turkish)
python3 scripts/ciso_audit_scorecard.py --lang en
python3 scripts/ciso_audit_scorecard.py --lang tr

# Export JSON audit dossier
python3 scripts/ciso_audit_scorecard.py --lang tr --export audit_dossier_tr.json

# Export standalone printable HTML audit dossier
python3 scripts/ciso_audit_scorecard.py --lang tr --export-html audit_dossier_tr.html
```

### 5. Run Individual Lab Test Suites
```bash
python3 labs/lab-00-dvp-atomic-settlement/verify_lab_00.py
python3 labs/lab-01-consensus-bft-simulation/verify_lab_01.py
python3 labs/lab-02-mpc-intent-binding/test_harness.py
python3 labs/lab-03-besu-sentry-cluster/verify_cluster.py
python3 labs/lab-04-erc3643-verification/test_invariants.py
python3 labs/lab-05-zk-por-crypto-shredding/verify_lab_05.py
python3 labs/lab-06-siem-circuit-breaker/verify_siem_engine.py
python3 labs/lab-bonus-threat-modeling/verify_threat_model.py
```
