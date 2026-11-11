# Institutional Compliance & Standards Traceability Matrix

This matrix maps technical architecture requirements to financial regulations and cybersecurity standards across all curriculum units and labs.

| Standard / Framework | Domain / Requirement | Mapped Units & Labs | Technical Implementation |
| :--- | :--- | :--- | :--- |
| **DORA (Regulation EU 2022/2554)** | Article 9: Protection & Prevention (ICT Systems) | Unit 1.4, Unit 3.1, Lab 3 | Sentry node isolation, DMZ segmentation, and mTLS peer filtering. |
| **DORA (Regulation EU 2022/2554)** | Article 10: Detection (Anomalies & Breaches) | Unit 6.1, Lab 6 | Correlated On-Chain (Mempool/Logs) + Off-Chain (RPC/Host) SIEM ingestion. |
| **DORA (Regulation EU 2022/2554)** | Article 11: Response & Recovery | Unit 6.3, Unit 6.4, Lab 6 | Automated smart contract circuit breakers and structured IR playbooks. |
| **DORA (Regulation EU 2022/2554)** | Article 26: Threat-Led Penetration Testing (TLPT) | Unit 5.1 | TIBER-EU aligned red team engagements against permissioned validator clusters. |
| **DORA (Regulation EU 2022/2554)** | Article 28-30: ICT Third-Party Risk | Unit 2.3, Unit 4.4 | Assessing SaaS MPC custody providers, bridge relayers, and cloud HSM dependencies. |
| **MiCA (Regulation EU 2023/1114)** | Title III/IV: Custody & Asset Segregation | Unit 2.1, Unit 2.4, Lab 2 | Cryptographic key segregation, multi-signatory quorums, and intent binding. |
| **MiCA (Regulation EU 2023/1114)** | White Paper & Operational IT Requirements | Unit 5.1, Unit 5.4 | Mathematical proofs of reserves and verifiable audit trails. |
| **BCBS SCO60 (Basel Committee)** | Group 1a (Tokenized Assets) & Group 1b (Stablecoins) | Unit 0.4 | Prudential capital criteria, liquidation horizons, and legal settlement finality. |
| **GDPR (Regulation EU 2016/679)** | Article 17: Right to Erasure vs. Immutability | Unit 5.3 | Zero PII on-chain, off-chain encrypted vaults, and crypto-shredding keys. |
| **NIST CSF 2.0** | Protect (PR.AC, PR.DS), Detect (DE.CM), Respond (RS.MA) | Modules 1, 2, 3, 6 | Zero-trust node identity, policy-enforced signing, and automated defense. |
| **ISO/IEC 27001:2022** | A.8.24 (Cryptography), A.8.20 (Network Security) | Unit 2.2, Unit 3.2 | FIPS 140-3 HSM root-of-trust and secure P2P mesh communication. |
| **CCSS (CryptoCurrency Security Standard)** | Levels 1, 2, and 3 Key Storage & Quorum Standards | Unit 2.1, Unit 2.4 | Air-gapped key generation ceremonies, n-of-m threshold approvals. |
| **DORA (Regulation EU 2022/2554)** | Article 8: ICT Risk Identification & Asset Mapping | Unit B.1, Unit B.4, Bonus Lab | Threat Modeling as Code (TMaC) in Python with Git-lineage automated risk dossiers. |
| **BCBS SCO60 (Basel Committee)** | Prudential Operational Capital Reserves (99% VaR) | Unit B.3, Bonus Lab | FAIR-CAM 10,000-run Monte Carlo modeling computing currency-denominated capital requirements. |
| **CPMI-IOSCO Principles** | Principle 1 (Legal Basis) & Principle 17 (Operational Risk) | Unit B.1, Unit B.2, Unit B.3 | PRIMA choice-of-law token metadata embedding and economic adversary payoff inversion. |

---

## National Regulatory Annex: Republic of Türkiye (Specialized Jurisdictional Crosswalk)
## Ulusal Uyum Eki: Türkiye Cumhuriyeti Özel Yargı Alanı Eşleştirmesi

> **Jurisdictional Notice / Yargı Alanı Açıklaması:**  
> **EN:** The entries below represent a **specialized national compliance mapping applicable exclusively within the jurisdiction of the Republic of Türkiye (Türkiye Cumhuriyeti)**, complementing the global/international frameworks above. See [`tracking/TR_REGULATORY_CROSSWALK.md`](TR_REGULATORY_CROSSWALK.md) for the exhaustive statutory article-by-article audit mapping.  
> **TR:** Aşağıdaki maddeler, yukarıdaki küresel/uluslararası standartların yanı sıra, **münhasıran Türkiye Cumhuriyeti yargı alanı altındaki finansal kurumlar ve KVHS'ler için geçerli ulusal uyum eşleştirmesini** temsil etmektedir. Madde bazında ayrıntılı denetim analizi için [`tracking/TR_REGULATORY_CROSSWALK.md`](TR_REGULATORY_CROSSWALK.md) dokümanını inceleyiniz.

| Regulatory Authority (Türkiye) | Primary Law & Regulation | Domain / Requirement | Mapped Units & Labs | Technical Implementation |
| :--- | :--- | :--- | :--- | :--- |
| **SPK (Capital Markets Board)** | 6362 S.K. Art. 35/B & 35/C (Law 7518) | Client Asset Segregation & Cold Storage Mandate | Unit 0.4, Unit 2.1, Unit 2.4, Unit 5.4, Lab 2, Lab 5 | Mandatory cold wallet quorums, client fiat segregation in domestic banks, and ZK proof-of-reserve solvency. |
| **TÜBİTAK BİLGEM** | CASP Cryptographic Key Security Criteria | FIPS 140-3 L3 / CC EAL4+ HSM & Faraday Key Ceremonies | Unit 2.1, Unit 2.2, Unit 2.3, Unit 3.3, Lab 2, Lab 3 | Hardware-enforced tamper-proof HSM key lifecycle, Nitro enclaves, and split-key ceremonies. |
| **BDDK (Banking Regulation)** | Banks IS Regulation Art. 9, 10 & 33 | Data Localization & In-Country Primary/Secondary Systems | Unit 1.4, Unit 3.1, Unit 3.2, Lab 3 | In-country sovereign data center deployment (Istanbul/Ankara) with dual-homed sentry proxy boundary. |
| **BDDK** | Banking Law No. 5411 Art. 73 | Client Confidentiality (*Müşteri Sırrı*) Protection | Unit 4.1, Unit 5.3, Lab 4, Lab 5 | Zero on-chain PII, 256-bit salted Poseidon commitments, and zk-SNARK verification. |
| **MASAK (Financial Crimes)** | Law No. 5549 & Communiqué No. 21 | Pre-Transaction KYT, Sanctions Gating & Travel Rule (IVMS101) | Unit 6.2, Lab 6 | Pre-transaction screening API gate before MPC signing, fail-closed rule, and encrypted TRISA/IVMS101 exchange. |
| **KVKK (Data Protection)** | Law No. 6698 Art. 7 & 9 | Right to Erasure (Crypto-Shredding) & Cross-Border Restrictions | Unit 4.1, Unit 5.3, Lab 4, Lab 5 | Per-subject ephemeral key zeroization (`C_DestroyObject`) in HSM and off-chain PII sovereign storage. |
| **TCMB (Central Bank)** | Crypto Payment Disuse Regulation (2021) | Wholesale Settlement Separation (No Retail Consumer Payments) | Unit 0.1, Unit 4.1, Unit 4.4, Lab 4 | Architectural limitation to wholesale interbank settlement (DvP/PvP) and tokenized debt securities (ERC-3643). |
