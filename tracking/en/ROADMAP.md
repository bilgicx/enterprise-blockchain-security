# Project Roadmap & Delivery Tracker

This document tracks delivery progress for all curriculum units and companion verification labs in English.

**Status Legend:**
- ⚪ `Not Started`
- 🟡 `In Progress`
- 🔵 `Board Review`
- 🟢 `Completed`

---

## Curriculum Units

### Module 0: DLT & Digital Asset Fundamentals for Financial Institutions

| Unit ID | Title | Status | Board Review | Target Milestone |
| :--- | :--- | :---: | :---: | :--- |
| **Unit 0.1** | From Legacy Ledger to Distributed Ledger | 🟢 | 🟢 | Sprint 1 |
| **Unit 0.2** | Cryptographic Primitives in Finance | 🟢 | 🟢 | Sprint 1 |
| **Unit 0.3** | Enterprise Topologies, Finality & Consensus | 🟢 | 🟢 | Sprint 1 |
| **Unit 0.4** | Financial Asset Taxonomy & Basel Standards (BCBS SCO60) | 🟢 | 🟢 | Sprint 1 |

*Note: All Module 0 architectural review enhancements (LSM, RTGS Triggers, Witness Privacy Enclaves, Conflict-of-Laws/PRIMA) are fully integrated into Units 0.1–0.4. Historical review audit is archived in `docs/archive/reviews/en/0.R-module-0-review-argon-comparison.mdx`.*

---

### Module 1: Threat Landscape & Security Architecture Principles

| Unit ID | Title | Status | Board Review | Target Milestone |
| :--- | :--- | :---: | :---: | :--- |
| **Unit 1.1** | TradFi vs. Enterprise DLT Threat Landscape | 🟢 | 🟢 | Sprint 2 |
| **Unit 1.2** | STRIDE & MITRE ATT&CK Mapping for DLT | 🟢 | 🟢 | Sprint 2 |
| **Unit 1.3** | Consensus & Network Attack Vectors | 🟢 | 🟢 | Sprint 2 |
| **Unit 1.4** | Defense-in-Depth & Target Architecture | 🟢 | 🟢 | Sprint 2 |

*Note: All Module 1 architectural review enhancements (Autonomous AI Fuzzing, SLSA Level 3 Supply Chain, NTS Time Sync, Confidential Computing RAM Encryption) are fully integrated into Units 1.1–1.4. Historical review audit is archived in `docs/archive/reviews/en/1.R-module-1-review-argon-comparison.mdx`.*

---

### Module 2: Institutional Custody & Cryptographic Key Management

| Unit ID | Title | Status | Board Review | Target Milestone |
| :--- | :--- | :---: | :---: | :--- |
| **Unit 2.1** | Key Lifecycle Management & Ceremonies | 🟢 | 🟢 | Sprint 3 |
| **Unit 2.2** | HSM Architectures (FIPS 140-3 L3/L4 & PKCS#11) | 🟢 | 🟢 | Sprint 3 |
| **Unit 2.3** | MPC-TSS Architectures (CGGMP21, FROST) | 🟢 | 🟢 | Sprint 3 |
| **Unit 2.4** | Wallet Tiering & Cryptographic Intent Binding | 🟢 | 🟢 | Sprint 3 |

*Note: All Module 2 architectural review enhancements (Post-Quantum HD Seed Trees, Presignature Nonce Race Zeroization, UCC Art 12 Bailment, Duress Anti-Coercion) are fully integrated into Units 2.1–2.4. Historical review audit is archived in `docs/archive/reviews/en/2.R-module-2-review-argon-comparison.mdx`.*

---

### Module 3: Secure Infrastructure & Zero-Trust Node Operations

| Unit ID | Title | Status | Board Review | Target Milestone |
| :--- | :--- | :---: | :---: | :--- |
| **Unit 3.1** | Node Isolation & Sentry Node Topologies | 🟢 | 🟢 | Sprint 4 |
| **Unit 3.2** | Zero-Trust P2P, mTLS & eBPF Telemetry | 🟢 | 🟢 | Sprint 4 |
| **Unit 3.3** | Confidential Computing (TEEs: Nitro/SGX/SEV) | 🟢 | 🟢 | Sprint 4 |
| **Unit 3.4** | High Availability, DR & Slashing Protection | 🟢 | 🟢 | Sprint 4 |

*Note: All Module 3 architectural review enhancements (Memory-Safe Rust Sentry, BGP RPKI ROV, Periodic Hourly Enclave Re-Attestation, Hardware Monotonic Counter Supremacy) are fully integrated into Units 3.1–3.4. Historical review audit is archived in `docs/archive/reviews/en/3.R-module-3-review-argon-comparison.mdx`.*

---

### Module 4: Smart Contracts, Oracles & Middleware Security

| Unit ID | Title | Status | Board Review | Target Milestone |
| :--- | :--- | :---: | :---: | :--- |
| **Unit 4.1** | Enterprise Token Standards & Permissions (ERC-3643) | 🟢 | 🟢 | Sprint 5 |
| **Unit 4.2** | Multi-Paradigm Vulnerabilities (EVM, UTXO, DAML) | 🟢 | 🟢 | Sprint 5 |
| **Unit 4.3** | Automated Testing & Formal Verification (Certora/Halmos) | 🟢 | 🟢 | Sprint 5 |
| **Unit 4.4** | Oracles, Bridges & ISO 20022 Middleware Security | 🟢 | 🟢 | Sprint 5 |

*Note: All Module 4 architectural review enhancements (ERC-3643 Gas Sandboxing, EIP-1153 Transient Mutex, Cross-Chain Time-Locked Escrow Reversion, Volatility-Adjusted Bridge Rate Limiting) are fully integrated into Units 4.1–4.4. Historical review audit is archived in `docs/archive/reviews/en/4.R-module-4-review-argon-comparison.mdx`.*

---

### Module 5: Governance, Risk & Regulatory Compliance (GRC)

| Unit ID | Title | Status | Board Review | Target Milestone |
| :--- | :--- | :---: | :---: | :--- |
| **Unit 5.1** | Global Regulations (DORA, MiCA, TLPT/TIBER-EU) | 🟢 | 🟢 | Sprint 6 |
| **Unit 5.2** | Security Standards Mapping (ISO 27001, NIST, CCSS) | 🟢 | 🟢 | Sprint 6 |
| **Unit 5.3** | GDPR vs. Immutability & Crypto-Shredding | 🟢 | 🟢 | Sprint 6 |
| **Unit 5.4** | Consortium Governance & Proof of Reserve | 🟢 | 🟢 | Sprint 6 |

*Note: All Module 5 architectural review enhancements (Contractual SLA Slashing Escrows, Continuous Compliance Drift Engine, Dual-Authorization Crypto-Shredding, Two-Tiered Staggered PoR Circuit Breaker) are fully integrated into Units 5.1–5.4. Historical review audit is archived in `docs/archive/reviews/en/5.R-module-5-review-argon-comparison.mdx`.*

---

### Module 6: SecOps, Monitoring & Incident Response

| Unit ID | Title | Status | Board Review | Target Milestone |
| :--- | :--- | :---: | :---: | :--- |
| **Unit 6.1** | Unified On-Chain & Off-Chain SIEM Correlation | 🟢 | 🟢 | Sprint 7 |
| **Unit 6.2** | KYT, Sanctions Screening & DvP Compliance Escrow | 🟢 | 🟢 | Sprint 7 |
| **Unit 6.3** | Automated Circuit Breakers & Emergency Pausing | 🟢 | 🟢 | Sprint 7 |
| **Unit 6.4** | IR Playbooks, Tabletop Exercises & Forensics | 🟢 | 🟢 | Sprint 7 |

*Note: All Module 6 architectural review enhancements (Pre-Mempool Shadow Execution, Real-Time VASP Certificate Revocation, Regional 2-of-3 Micro-Quorums, Mathematical Proof of Eradication) are fully integrated into Units 6.1–6.4. Historical review audit is archived in `docs/archive/reviews/en/6.R-module-6-review-argon-comparison.mdx`.*

---

### Bonus Module: Enterprise Threat Modeling for Financial Institutions

| Unit ID | Title | Status | Board Review | Target Milestone |
| :--- | :--- | :---: | :---: | :--- |
| **Unit B.1** | Foundations of DLT Threat Modeling (STRIDE-LM) | 🟢 | 🟢 | Bonus Sprint |
| **Unit B.2** | Data Flow Diagrams & Trust Boundaries | 🟢 | 🟢 | Bonus Sprint |
| **Unit B.3** | Quantitative Risk Scoring & Attack Trees | 🟢 | 🟢 | Bonus Sprint |
| **Unit B.4** | Threat Modeling as Code (TMaC) | 🟢 | 🟢 | Bonus Sprint |

*Note: All Bonus Module architectural review enhancements (Choice-of-Law PRIMA Metadata, Cross-Chain Trust Boundary 8, Dynamic Gas/MEV Surcharges, SLSA Level 3 SBOM Gating) are fully integrated into Units B.1–B.4. Historical review audit is archived in `docs/archive/reviews/en/B.R-bonus-module-review-argon-comparison.mdx`.*

---

## Companion Verification Labs

| Lab ID | Name | Focus | Stack | Status |
| :--- | :--- | :--- | :--- | :---: |
| **Lab 0** | `lab-00-dvp-atomic-settlement` | DvP Model 1 Atomic Settlement, LSM Netting & Basel BCBS SCO60 | Python / 2PC / Cryptographic Escrow | 🟢 |
| **Lab 1** | `lab-01-consensus-bft-simulation` | BFT Consensus State Machine, Equivocation Slashing & Sentry Defense | Python / QBFT / mTLS Firewall | 🟢 |
| **Lab 2** | `lab-02-mpc-intent-binding` | Cryptographic Intent Binding & MPC Signing Policy | Python / WebAuthn / MPC Mock | 🟢 |
| **Lab 3** | `lab-03-besu-sentry-cluster` | 4-Node Besu Cluster with Sentry Node & mTLS | Docker Compose / Hyperledger Besu | 🟢 |
| **Lab 4** | `lab-04-erc3643-verification` | ERC-3643 Compliance Token Invariant Testing & Halmos | Foundry / Solidity / Halmos | 🟢 |
| **Lab 5** | `lab-05-zk-por-crypto-shredding` | ZK Proof of Reserve & GDPR Article 17 Crypto-Shredding | Python / ZK Merkle / KMS | 🟢 |
| **Lab 6** | `lab-06-siem-circuit-breaker` | Mempool Anomaly Ingestion & Automated Circuit Breaker | Python / OpenSearch / Web3.py | 🟢 |
| **Bonus Lab** | `lab-bonus-threat-modeling` | Programmatic TMaC Graph & FAIR-CAM Monte Carlo Risk Engine | Python / pytm / Monte Carlo | 🟢 |

---

## Historical Review & Gap Analysis Archive

The foundational review modules auditing the curriculum against the baseline are archived under `docs/archive/reviews/en/`:
* `0.R-module-0-review-argon-comparison.mdx`
* `1.R-module-1-review-argon-comparison.mdx`
* `2.R-module-2-review-argon-comparison.mdx`
* `3.R-module-3-review-argon-comparison.mdx`
* `4.R-module-4-review-argon-comparison.mdx`
* `5.R-module-5-review-argon-comparison.mdx`
* `6.R-module-6-review-argon-comparison.mdx`
* `B.R-bonus-module-review-argon-comparison.mdx`
