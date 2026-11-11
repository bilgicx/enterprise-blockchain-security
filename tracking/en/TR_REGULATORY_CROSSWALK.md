# Republic of Türkiye: Specialized National Regulatory Crosswalk & Compliance Annex

> **SPECIALIZED JURISDICTIONAL ANNEX (NOT A GLOBAL STANDARD):**  
> While the core curriculum and technical blueprints of this repository map to global, international, and supranational frameworks (including EU DORA, EU MiCA, Basel Committee BCBS SCO60, CPMI-IOSCO PFMI, NIST CSF 2.0, ISO/IEC 27001:2022, and CCSS Level 3), this document constitutes a **specialized National Regulatory Annex exclusively applicable to institutions operating within or providing services under the sovereign jurisdiction of the Republic of Türkiye (Türkiye Cumhuriyeti)**. It establishes direct technical traceability between the curriculum's architectural defense layers and the statutory requirements promulgated by Turkish regulatory authorities: the **Capital Markets Board of Türkiye (SPK)**, the **Banking Regulation and Supervision Agency (BDDK)**, the **Financial Crimes Investigation Board (MASAK)**, the **Scientific and Technological Research Council of Türkiye - Informatics and Information Security Advanced Technologies Research Center (TÜBİTAK BİLGEM)**, the **Personal Data Protection Authority (KVKK)**, and the **Central Bank of the Republic of Türkiye (TCMB)**.

---

## Statutory Authorities & Technical Traceability

### 1. Statutory Authorities & Primary Regulatory Instruments

1. **SPK (Capital Markets Board of Türkiye / Sermaye Piyasası Kurulu):**
   * **Law No. 6362 (Capital Markets Law):** As amended by **Law No. 7518** (effective July 2, 2024), establishing the statutory licensing, capital adequacy, and operational principles for Crypto-Asset Service Providers (CASPs / KVHS).
   * **SPK Principle Decisions (İlke Kararları):** Mandating client asset segregation, requiring client cash to be held strictly in licensed Turkish banks, mandating cold wallet storage for non-operational digital assets, and establishing board-level IT governance.
2. **TÜBİTAK BİLGEM (Informatics & Information Security Advanced Technologies Research Center):**
   * **CASP Cryptographic Key and Information Security Criteria:** Technical standards establishing Hardware Security Module (HSM) certifications (FIPS 140-2 / 140-3 Level 3+ or Common Criteria EAL4+), Multi-Party Computation (MPC-TSS) parameter thresholds, air-gapped cold storage ceremonies, and multi-factor approval workflows.
3. **BDDK (Banking Regulation and Supervision Agency / Bankacılık Düzenleme ve Denetleme Kurumu):**
   * **Regulation on Information Systems of Banks and Electronic Banking Services:**
     * **Article 9 & Article 10 (Data Localization & Primary/Secondary Systems):** Statutory mandate requiring banks' primary and secondary information systems, customer records, and ledger mutation logs to reside physically within the borders of the Republic of Türkiye.
     * **Article 33 (Cryptographic Key Management):** Hardware-enforced cryptographic lifecycle controls.
     * **Article 73 of Banking Law No. 5411:** Strict client confidentiality (*Müşteri Sırrı*) preventing unencrypted financial data leakage.
4. **MASAK (Financial Crimes Investigation Board / Mali Suçları Araştırma Kurulu):**
   * **Law No. 5549 on Prevention of Laundering Proceeds of Crime & General Communiqués (Nos. 5, 19, 21):**
     * Customer Due Diligence (CDD/KYC) verification prior to establishing business relationships.
     * Suspicious Transaction Reporting (ŞİB / SAR) to MASAK within statutory deadlines.
     * **FATF Recommendation 16 (The Travel Rule):** Synchronous originator and beneficiary identity data exchange for cross-institution transfers.
5. **KVKK (Personal Data Protection Authority / Kişisel Verilerin Korunması Kurumu):**
   * **Law No. 6698 on the Protection of Personal Data:**
     * **Article 7:** Erasure, destruction, or anonymization of personal data (Crypto-shredding on immutable ledgers).
     * **Article 9:** Cross-border transfer restrictions on personal and pseudonymous identifiers.
6. **TCMB (Central Bank of the Republic of Türkiye / Türkiye Cumhuriyet Merkez Bankası):**
   * **Regulation on Disuse of Crypto Assets in Payments (2021):** Prohibits direct use of crypto-assets as a medium of payment for goods and services, while permitting asset tokenization, custody, and capital markets clearing.

---

### 2. Comprehensive Traceability Matrix: Turkish Regulations to Curriculum Units & Labs

| Turkish Regulatory Body | Statutory Instrument & Article | Core Regulatory Mandate | Mapped Curriculum Units & Labs | Technical Implementation & Architectural Enforcement |
| :--- | :--- | :--- | :--- | :--- |
| **SPK** | Law No. 6362 Art. 35/B & 35/C (via Law 7518) | **Custodial Segregation of Client Assets:** Client fiat must reside in domestic banks; client crypto-assets must not be co-mingled with CASP proprietary assets; mandatory cold wallet custody for idle assets. | Unit 0.4, Unit 2.1, Unit 2.4, Unit 5.4, **Lab 2** | Cryptographic wallet tiering (Hot/Warm/Cold), M-of-N multi-operator quorums, bankruptcy-remote statutory custody agreements, and proof-of-reserve solvency tracking. |
| **TÜBİTAK BİLGEM** | CASP Cryptographic Key Security Criteria Section 3 | **FIPS 140-3 L3 / Common Criteria EAL4+ HSM Mandate:** Master signing keys and MPC shares must be stored in certified hardware with physical tamper response and zero cleartext disk export. | Unit 2.2, Unit 2.3, Unit 3.3, **Lab 2**, **Lab 3** | Thales/Utimaco FIPS 140-3 Level 3/4 HSMs, AWS Nitro Enclave silicon isolation, and Feldman Verifiable Secret Sharing (VSS). |
| **TÜBİTAK BİLGEM** | CASP Cryptographic Key Security Criteria Section 4 | **Key Generation & Recovery Ceremonies:** Multi-person root key generation inside radio-frequency shielded Faraday rooms; verifiable split-key distribution. | Unit 2.1, Unit 3.4, **Lab 2** | Documented CCSS Level 3 / TÜBİTAK ceremony runbooks, video-audited quorums, and hardware monotonic counter locks. |
| **BDDK** | Banks Information Systems Regulation Art. 9 & 10 | **Data Localization & Sovereign Residency:** Primary and secondary blockchain nodes, RPC gateways, and transaction archives must be located within Turkish sovereign borders. | Unit 1.4, Unit 3.1, Unit 3.2, **Lab 3** | Dedicated private data center deployment (Istanbul / Ankara) with dual-homed sentry proxies routing consortium traffic without off-shoring primary ledgers. |
| **BDDK** | Banking Law No. 5411 Art. 73 & Regulation Art. 33 | **Client Confidentiality (Müşteri Sırrı):** Prevention of financial transaction and identity leakage to third parties or public ledgers. | Unit 4.1, Unit 4.2, Unit 5.3, **Lab 4**, **Lab 5** | Zero on-chain PII, 256-bit salted Poseidon commitments, zero-knowledge compliance proofs (zk-SNARKs), and DAML/Canton sub-transaction privacy filters. |
| **MASAK** | Law No. 5549 & Communiqué No. 21 | **Pre-Transaction KYT & Sanctions Gating:** Verification of recipient wallet addresses prior to transaction authorization; immediate freeze on terrorist financing / sanctions matches. | Unit 6.2, Unit B.1, **Lab 6**, **Bonus Lab** | Pre-transaction screening API gates prior to MPC signing; automated fail-closed rule blocking signatures on risk score > 6. |
| **MASAK** | FATF Rec. 16 Implementation Guidelines | **Travel Rule (Seyahat Kuralı) Mandate:** Transmission of verified originator and beneficiary identity data (IVMS101) alongside inter-CASP crypto transfers. | Unit 6.2, **Lab 6** | End-to-end encrypted IVMS101 payload transmission over TRISA / Notabene protocols synchronized with two-phase smart contract compliance escrows. |
| **KVKK** | Law No. 6698 Art. 7 (Right to Erasure) | **Personal Data Deletion & Anonymization:** Data subjects have statutory right to erasure; immutable ledgers must not retain perpetual un-shredded personal identifiers. | Unit 4.1, Unit 5.3, **Lab 4**, **Lab 5** | Per-subject ephemeral AES-256 key management in HSM; hardware zeroization (`C_DestroyObject`) rendering on-chain salted commitments mathematically irrecoverable noise. |
| **KVKK** | Law No. 6698 Art. 9 | **Cross-Border Personal Data Transfer Restrictions:** Prohibition on transferring personal data abroad without explicit consent or adequate jurisdiction determination. | Unit 3.1, Unit 5.3, **Lab 3**, **Lab 5** | Off-chain PII isolation in domestic encrypted databases; broadcasting purely anonymous zero-knowledge proofs to consortium peers. |
| **TCMB** | Regulation on Disuse in Payments (2021) | **Payment Rail Separation:** Smart contract and asset architectures must not facilitate direct crypto-asset retail consumer payments for goods/services. | Unit 0.1, Unit 4.1, Unit 4.4, **Lab 4** | Restricted to wholesale interbank settlement (DvP/PvP), capital market debt issuance (ERC-3643 regulated bonds), and tokenized wholesale deposit clearing. |
| **SPK / BDDK** | Information Systems Audit Guidelines | **Continuous Auditability & Incident Notification:** Mandatory incident reporting to supervisory authorities within defined SLAs and annual independent audits. | Unit 5.1, Unit 6.4, Unit B.4, **Lab 6**, **Bonus Lab** | Automated DORA / BDDK Article 17 incident notification generators (< 4h SLA), TIBER-EU aligned TLPT exercises, and Threat Modeling as Code (TMaC). |

---
