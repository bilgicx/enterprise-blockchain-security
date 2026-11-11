# Project Roadmap & Delivery Tracker

This document tracks delivery progress for all curriculum units (dual-language EN/TR) and companion verification labs.

**Status Legend:**
- ⚪ `Not Started`
- 🟡 `In Progress`
- 🔵 `Board Review`
- 🟢 `Completed`

---

## Curriculum Units

### Module 0: DLT & Digital Asset Fundamentals for Financial Institutions

| Unit ID | Title (EN / TR) | EN Status | TR Status | Board Review | Target Date |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Unit 0.1** | From Legacy Ledger to Distributed Ledger / Geleneksel Altyapıdan DLT'ye Geçiş | 🟢 | 🟢 | 🟢 | Sprint 1 |
| **Unit 0.2** | Cryptographic Primitives in Finance / Finansal Kurumlar İçin Kriptografik Yapı Taşları | 🟢 | 🟢 | 🟢 | Sprint 1 |
| **Unit 0.3** | Enterprise Topologies, Finality & Consensus / Kurumsal Blokzincir Topolojileri ve Kesinlik | 🟢 | 🟢 | 🟢 | Sprint 1 |
| **Unit 0.4** | Financial Asset Taxonomy & Basel Standards (BCBS SCO60) / Finansal Varlık Taksonomisi ve Basel Standartları | 🟢 | 🟢 | 🟢 | Sprint 1 |

*Note: All Module 0 architectural review enhancements (LSM, RTGS Triggers, Witness Privacy Enclaves, Conflict-of-Laws/PRIMA) are fully integrated into Units 0.1–0.4. Historical review audit is archived in `docs/archive/reviews/0.R-*`.*

---

### Module 1: Threat Landscape & Security Architecture Principles

| Unit ID | Title (EN / TR) | EN Status | TR Status | Board Review | Target Date |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Unit 1.1** | TradFi vs. Enterprise DLT Threat Landscape / TradFi vs. Kurumsal DLT Tehdit Modeli | 🟢 | 🟢 | 🟢 | Sprint 2 |
| **Unit 1.2** | STRIDE & MITRE ATT&CK Mapping for DLT / DLT Mimarilerinde STRIDE ve MITRE ATT&CK | 🟢 | 🟢 | 🟢 | Sprint 2 |
| **Unit 1.3** | Consensus & Network Attack Vectors / Konsensüs ve Ağ Seviyesi Saldırı Vektörleri | 🟢 | 🟢 | 🟢 | Sprint 2 |
| **Unit 1.4** | Defense-in-Depth & Target Architecture / Savunma Derinliği ve Hedef Mimari | 🟢 | 🟢 | 🟢 | Sprint 2 |

*Note: All Module 1 architectural review enhancements (Autonomous AI Fuzzing, SLSA Level 3 Supply Chain, NTS Time Sync, Confidential Computing RAM Encryption) are fully integrated into Units 1.1–1.4. Historical review audit is archived in `docs/archive/reviews/1.R-*`.*

---

### Module 2: Institutional Custody & Cryptographic Key Management

| Unit ID | Title (EN / TR) | EN Status | TR Status | Board Review | Target Date |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Unit 2.1** | Key Lifecycle Management & Ceremonies / Kurumsal Anahtar Yaşam Döngüsü | 🟢 | 🟢 | 🟢 | Sprint 3 |
| **Unit 2.2** | HSM Architectures (FIPS 140-3 L3/L4 & PKCS#11) / HSM Mimarileri ve Eğriler | 🟢 | 🟢 | 🟢 | Sprint 3 |
| **Unit 2.3** | MPC-TSS Architectures (CGGMP21, FROST) / MPC-TSS ve Dağıtık Anahtar Üretimi | 🟢 | 🟢 | 🟢 | Sprint 3 |
| **Unit 2.4** | Wallet Tiering & Cryptographic Intent Binding / Cüzdan Katmanlaması ve Niyet Doğrulama | 🟢 | 🟢 | 🟢 | Sprint 3 |

*Note: All Module 2 architectural review enhancements (Post-Quantum HD Seed Trees, Presignature Nonce Race Zeroization, UCC Art 12 Bailment, Duress Anti-Coercion) are fully integrated into Units 2.1–2.4. Historical review audit is archived in `docs/archive/reviews/2.R-*`.*

---

### Module 3: Secure Infrastructure & Zero-Trust Node Operations

| Unit ID | Title (EN / TR) | EN Status | TR Status | Board Review | Target Date |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Unit 3.1** | Node Isolation & Sentry Node Topologies / Düğüm İzolasyonu ve Sentry Topolojisi | 🟢 | 🟢 | 🟢 | Sprint 4 |
| **Unit 3.2** | Zero-Trust P2P, mTLS & eBPF Telemetry / Zero-Trust İletişim ve eBPF Güvenliği | 🟢 | 🟢 | 🟢 | Sprint 4 |
| **Unit 3.3** | Confidential Computing (TEEs: Nitro/SGX/SEV) / Gizli Bilişim ve Güvenli Ortamlar | 🟢 | 🟢 | 🟢 | Sprint 4 |
| **Unit 3.4** | High Availability, DR & Slashing Protection / Yüksek Erişilebilirlik ve Slashing Koruması | 🟢 | 🟢 | 🟢 | Sprint 4 |

*Note: All Module 3 architectural review enhancements (Memory-Safe Rust Sentry, BGP RPKI ROV, Periodic Hourly Enclave Re-Attestation, Hardware Monotonic Counter Supremacy) are fully integrated into Units 3.1–3.4. Historical review audit is archived in `docs/archive/reviews/3.R-*`.*

---

### Module 4: Smart Contracts, Oracles & Middleware Security

| Unit ID | Title (EN / TR) | EN Status | TR Status | Board Review | Target Date |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Unit 4.1** | Enterprise Token Standards & Permissions (ERC-3643) / İzinli Kurumsal Tokenlar | 🟢 | 🟢 | 🟢 | Sprint 5 |
| **Unit 4.2** | Multi-Paradigm Vulnerabilities (EVM, UTXO, DAML) / Çoklu Paradigma Kontrat Güvenliği | 🟢 | 🟢 | 🟢 | Sprint 5 |
| **Unit 4.3** | Automated Testing & Formal Verification (Certora/Halmos) / Formal Doğrulama | 🟢 | 🟢 | 🟢 | Sprint 5 |
| **Unit 4.4** | Oracles, Bridges & ISO 20022 Middleware Security / Oracle, Köprü ve SWIFT Entegrasyonu | 🟢 | 🟢 | 🟢 | Sprint 5 |

*Note: All Module 4 architectural review enhancements (ERC-3643 Gas Sandboxing, EIP-1153 Transient Mutex, Cross-Chain Time-Locked Escrow Reversion, Volatility-Adjusted Bridge Rate Limiting) are fully integrated into Units 4.1–4.4. Historical review audit is archived in `docs/archive/reviews/4.R-*`.*

---

### Module 5: Governance, Risk & Regulatory Compliance (GRC)

| Unit ID | Title (EN / TR) | EN Status | TR Status | Board Review | Target Date |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Unit 5.1** | Global Regulations (DORA, MiCA, TLPT/TIBER-EU) / DORA, MiCA ve Tehdit Odaklı Sızma Testleri | 🟢 | 🟢 | 🟢 | Sprint 6 |
| **Unit 5.2** | Security Standards Mapping (ISO 27001, NIST, CCSS) / Güvenlik Standartları Eşleştirmesi | 🟢 | 🟢 | 🟢 | Sprint 6 |
| **Unit 5.3** | GDPR vs. Immutability & Crypto-Shredding / Veri Gizliliği ve Kriptografik Silme | 🟢 | 🟢 | 🟢 | Sprint 6 |
| **Unit 5.4** | Consortium Governance & Proof of Reserve / Konsorsiyum Yönetişimi ve Rezerv Kanıtları | 🟢 | 🟢 | 🟢 | Sprint 6 |

*Note: All Module 5 architectural review enhancements (Contractual SLA Slashing Escrows, Continuous Compliance Drift Engine, Dual-Authorization Crypto-Shredding, Two-Tiered Staggered PoR Circuit Breaker) are fully integrated into Units 5.1–5.4. Historical review audit is archived in `docs/archive/reviews/5.R-*`.*

---

### Module 6: SecOps, Monitoring & Incident Response

| Unit ID | Title (EN / TR) | EN Status | TR Status | Board Review | Target Date |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Unit 6.1** | Unified On-Chain & Off-Chain SIEM Correlation / Birleşik SIEM Korelasyonu | 🟢 | 🟢 | 🟢 | Sprint 7 |
| **Unit 6.2** | KYT, Sanctions Screening & DvP Compliance Escrow / KYT, Yaptırım Taraması ve Emanet Kontratları | 🟢 | 🟢 | 🟢 | Sprint 7 |
| **Unit 6.3** | Automated Circuit Breakers & Emergency Pausing / Otomatik Devre Kesiciler | 🟢 | 🟢 | 🟢 | Sprint 7 |
| **Unit 6.4** | IR Playbooks, Tabletop Exercises & Forensics / Olay Müdahale ve Masaüstü Tatbikatları | 🟢 | 🟢 | 🟢 | Sprint 7 |

*Note: All Module 6 architectural review enhancements (Pre-Mempool Shadow Execution, Real-Time VASP Certificate Revocation, Regional 2-of-3 Micro-Quorums, Mathematical Proof of Eradication) are fully integrated into Units 6.1–6.4. Historical review audit is archived in `docs/archive/reviews/6.R-*`.*

---

### Bonus Module: Enterprise Threat Modeling for Financial Institutions

| Unit ID | Title (EN / TR) | EN Status | TR Status | Board Review | Target Date |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Unit B.1** | Foundations of DLT Threat Modeling (STRIDE-LM) / DLT Tehdit Modellemesinin Temelleri | 🟢 | 🟢 | 🟢 | Bonus |
| **Unit B.2** | Data Flow Diagrams & Trust Boundaries / Veri Akış Diyagramları ve Güven Sınırları | 🟢 | 🟢 | 🟢 | Bonus |
| **Unit B.3** | Quantitative Risk Scoring & Attack Trees / Sayısal Risk Puanlama ve Saldırı Ağaçları | 🟢 | 🟢 | 🟢 | Bonus |
| **Unit B.4** | Threat Modeling as Code (TMaC) / Kod Olarak Tehdit Modelleme (TMaC) | 🟢 | 🟢 | 🟢 | Bonus |

*Note: All Bonus Module architectural review enhancements (Choice-of-Law PRIMA Metadata, Cross-Chain Trust Boundary 8, Dynamic Gas/MEV Surcharges, SLSA Level 3 SBOM Gating) are fully integrated into Units B.1–B.4. Historical review audit is archived in `docs/archive/reviews/B.R-*`.*

---

## Companion Verification Labs

| Lab ID | Name | Focus | Stack | Status |
| :--- | :--- | :--- | :--- | :---: |
| **Lab 2** | `lab-02-mpc-intent-binding` | Cryptographic Intent Binding & MPC Signing Policy | Python / WebAuthn / MPC Mock | 🟢 |
| **Lab 3** | `lab-03-besu-sentry-cluster` | 4-Node Besu Cluster with Sentry Node & mTLS | Docker Compose / Hyperledger Besu | 🟢 |
| **Lab 4** | `lab-04-erc3643-verification` | ERC-3643 Compliance Token Invariant Testing & Halmos | Foundry / Solidity / Halmos | 🟢 |
| **Lab 5** | `lab-05-zk-por-crypto-shredding` | ZK Proof of Reserve & GDPR Article 17 Crypto-Shredding | Python / ZK Merkle / KMS | 🟢 |
| **Lab 6** | `lab-06-siem-circuit-breaker` | Mempool Anomaly Ingestion & Automated Circuit Breaker | Python / OpenSearch / Web3.py | 🟢 |
| **Bonus Lab** | `lab-bonus-threat-modeling` | Programmatic TMaC Graph & FAIR-CAM Monte Carlo Risk Engine | Python / pytm / Monte Carlo | 🟢 |

---

## Historical Review & Gap Analysis Archive

The foundational review modules auditing the curriculum against Argon's baseline are archived for compliance and audit trail records under `docs/archive/reviews/`:
* `0.R-module-0-review-argon-comparison.mdx` (EN / TR)
* `1.R-module-1-review-argon-comparison.mdx` (EN / TR)
* `2.R-module-2-review-argon-comparison.mdx` (EN / TR)
* `3.R-module-3-review-argon-comparison.mdx` (EN / TR)
* `4.R-module-4-review-argon-comparison.mdx` (EN / TR)
* `5.R-module-5-review-argon-comparison.mdx` (EN / TR)
* `6.R-module-6-review-argon-comparison.mdx` (EN / TR)
* `B.R-bonus-module-review-argon-comparison.mdx` (EN / TR)
