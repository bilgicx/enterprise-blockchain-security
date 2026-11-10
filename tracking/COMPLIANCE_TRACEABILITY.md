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
