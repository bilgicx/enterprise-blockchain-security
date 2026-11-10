# Enterprise DLT & Digital Asset Security

A dual-language (English / Turkish) comprehensive reference architecture, playbook, and hands-on training platform for digital assets and blockchain security in global financial institutions.

## Core Philosophy

Enterprise digital asset security differs fundamentally from public Web3/DeFi bug bounties. This platform addresses institutional requirements:
- **Atomic Settlement & Finality:** Delivery versus Payment (DvP) and Payment versus Payment (PvP) eliminating counterparty and settlement risks.
- **Institutional Custody & Key Lifecycle:** Multi-Party Computation (MPC-TSS), Hardware Security Modules (FIPS 140-3 L3/4), and End-to-End Cryptographic Intent Binding.
- **Zero-Trust Infrastructure:** Validator isolation via Sentry Node topologies, confidential computing (TEEs), and P2P mTLS communication.
- **Enterprise Smart Contracts & Middleware:** Role-Based Access Control (RBAC), ERC-3643 compliance tokens, multi-paradigm contract verification (EVM, UTXO, DAML), and Core Banking / SWIFT ISO 20022 integration.
- **Regulatory Resilience:** DORA Article 26 Threat-Led Penetration Testing (TLPT / TIBER-EU), MiCA compliance, GDPR vs. immutability crypto-shredding, and Basel Committee (BCBS SCO60) prudential capital standards.
- **Unified SecOps & Incident Response:** Correlating off-chain infrastructure/HSM logs with on-chain mempool telemetry, automated circuit breakers, and on-chain forensics.

---

## Repository Structure

```text
enterprise-blockchain-security/
├── docs/                             # Docs-as-Code Platform (Nextra / Docusaurus)
│   ├── pages/
│   │   ├── en/                       # English Units (Module 0 to Module 6)
│   │   └── tr/                       # Turkish Units (Modül 0 to Modül 6)
│   ├── components/                   # Interactive MDX Checklist & Matrix components
│   └── assets/diagrams/              # Architecture diagrams (Mermaid / Excalidraw)
├── labs/                             # Hands-on Verification Labs (Docker & Foundry)
│   ├── lab-02-mpc-intent-binding/    # Orchestration API & MPC signing policy harness
│   ├── lab-03-besu-sentry-cluster/   # 4-node private Besu + Sentry node isolation
│   ├── lab-04-erc3643-verification/  # Foundry + Halmos invariant tests for compliance tokens
│   └── lab-06-siem-circuit-breaker/  # Mempool anomaly detection + automated pause hook
├── tracking/                         # Governance, roadmaps, and compliance tracking
│   ├── ROADMAP.md                    # Master curriculum progress tracker
│   └── COMPLIANCE_TRACEABILITY.md    # DORA, MiCA, NIST, ISO 27001, and BCBS mapping
└── README.md
```

---

## Unit Blueprint Standard

Every unit follows a strict 5-part architecture playbook standard in both EN and TR:
1. **Executive Summary & Business Context:** Business driver, settlement impact, and core problem solved.
2. **Technical Deep-Dive:** Protocol, cryptographic, or infrastructural mechanics.
3. **Reference Architecture & Diagrams:** Mermaid.js diagrams illustrating data flows, network boundaries, and trust zones.
4. **Threat & Control Matrix:** Attack vectors, mitigations, and standards mapping (DORA, ISO 27001, NIST CSF, CCSS).
5. **Security Architect's Checklist:** Design sign-off audit criteria for security reviews.

---

## Getting Started

### Documentation Platform
The documentation platform is built using a Docs-as-Code approach. See `docs/` for setup and build instructions.

### Tracking Progress
Review `tracking/ROADMAP.md` for current unit drafting statuses, review milestones, and lab delivery progress.
