# Institutional DLT Architecture Decision Frameworks & Poster Reference

**Classification:** Technical Architecture Reference Framework  
**Intended Use:** System Architects, Lead Engineers, Risk Committees, and Technical Auditors.

---

## Decision Tree 1: Institutional Key Storage & Custody Architecture

```mermaid
flowchart TD
    Start["New Custody / Signing Workload"] --> Q1{"Is transaction volume > 500 tx/sec or fully automated micro-payments?"}
    
    Q1 -- "Yes" --> Q2{"Are assets proprietary house funds or client omnibus?"}
    Q1 -- "No (High-Value Wholesale)" --> Q3{"Is transaction value > €1,000,000 or treasury rebalancing?"}
    
    Q2 -- "Proprietary / High-Frequency" --> Arch_MPC["ARCH-A: Tier 1 Operational MPC-TSS Cluster\n(2-of-3 CGGMP21 in Multi-Cloud Enclaves)\nwith 60-min Rolling Velocity Limits"]
    Q2 -- "Client Omnibus" --> Arch_Hybrid["ARCH-B: Tier 0/1 Hybrid HSM-Wrapped MPC\n(Master Key Shares sealed inside FIPS 140-3 L3 HSMs)\nwith Pre-Tx KYT Enforcement"]
    
    Q3 -- "Yes (> €1M Wholesale)" --> Arch_ColdHSM["ARCH-C: Tier 0 Air-Gapped Cold Storage HSM\n(FIPS 140-3 Level 4 / CC EAL4+)\nwith Faraday Cage Split-Key Ceremonies\n& FIDO2 Physical Intent Binding"]
    Q3 -- "No (Standard Settlement)" --> Arch_Hybrid
```

### Architectural Comparison Matrix

| Attribute | Pure Cloud KMS / SaaS | Pure Physical HSM (Tier 0) | Distributed MPC-TSS (Tier 1) | Hybrid HSM-Wrapped MPC |
| :--- | :--- | :--- | :--- | :--- |
| **Certification Level** | FIPS 140-2 Level 2/3 | FIPS 140-3 Level 3 or 4 | Software / Enclave (TEE) | Hardware Root + Enclave Share |
| **Signing Latency** | $< 100\text{ ms}$ | $500\text{ ms} - 2\text{ s}$ | $200 - 450\text{ ms}$ (network roundtrips) | $300 - 600\text{ ms}$ |
| **Key Theft Single Point** | Vulnerable to Cloud CSP root | Resilient against remote attacks | Eliminated (requires $t\text{-of-}n$ collusion) | Eliminated (Hardware tamper-proof) |
| **Regulatory Fit** | Non-compliant for Top-Tier FIs | **SPK / TÜBİTAK / MiCA Compliant** | **DORA / MiCA Compliant** | **Gold Standard for Global Banks** |

---

## Decision Tree 2: Enterprise DLT Ledger Topology & Consensus Selection

```mermaid
flowchart TD
    LedgerStart["Evaluate Consortium Ledger Topology"] --> LQ1{"Does the business use case require public DeFi liquidity / interoperability?"}
    
    LQ1 -- "Yes" --> LQ2{"Is public EVM execution legally permissible under banking secrecy?"}
    LQ1 -- "No (Private Interbank)" --> LQ3{"Does the consortium require zero-mempool point-to-point transaction privacy?"}
    
    LQ2 -- "Yes (via L2/L3)" --> Topo_Rollup["TOPOLOGY-A: Institutional Validium / Rollup\n(State roots posted to L1, state diffs in sovereign DA)"]
    LQ2 -- "No (Data Localization Mandate)" --> Topo_Besu["TOPOLOGY-B: Permissioned Hyperledger Besu QBFT\n(Isolated Sentry DMZ + ONCHAINID + BDDK Sovereign DC)"]
    
    LQ3 -- "Yes (Strict Bilateral Secrecy)" --> Topo_Canton["TOPOLOGY-C: DAML Canton / R3 Corda\n(Zero-Mempool, Synchronous Sub-Transaction Privacy)"]
    LQ3 -- "No (Multilateral Broadcast)" --> Topo_Besu
```

### Topology Comparison Matrix

| Dimension | Hyperledger Besu (QBFT) | DAML Canton / R3 Corda | Institutional Validium (L2) |
| :--- | :--- | :--- | :--- |
| **Consensus Mechanism** | Byzantine Fault Tolerant ($3f+1$) | Notary / Participant Sequencer | Proof-Verification on Settlement L1 |
| **Data Privacy Model** | Network & Validator-Level Encryption | Bilateral Point-to-Point (Need-to-Know) | Zero-Knowledge State Commitments |
| **Mempool Exposure** | Private P2P Mempool (Private Tx Manager) | **Zero-Mempool (No Front-Running / MEV)** | Sequencer-controlled ordering |
| **Target Use Case** | Tokenized Bonds, Interbank Wholesale Clearing | Interbank Derivatives, Wholesale Collateral | Retail Cross-Border Remittance |

---

## Decision Tree 3: Atomic DvP Settlement & Liquidity Architecture

```mermaid
flowchart TD
    DvPStart["Design Delivery versus Payment (DvP)"] --> DQ1{"Is the cash leg settled in Central Bank Money (CeBM) or Commercial Bank Money (CoBM)?"}
    
    DQ1 -- "Central Bank Money (CeBM)" --> DQ2{"Does the Central Bank support direct on-chain wholesale CBDC / trigger tokens?"}
    DQ1 -- "Commercial Bank Money (CoBM)" --> DQ3{"Are settlement dependencies circular (Bank A -> B -> C -> A)?"}
    
    DQ2 -- "Yes" --> DvP_Model1["DvP Model 1: Real-Time Gross-Gross Atomic Swap\n(Simultaneous Two-Phase Commit on-chain)"]
    DQ2 -- "No (Legacy TARGET2/EFT)" --> DvP_RTGS["DvP RTGS Trigger Bridge\n(On-Chain Asset Lock + Central Bank Signed Callback)"]
    
    DQ3 -- "Yes (Circular Gridlock)" --> DvP_LSM["DvP Model 2 + LSM Cycle Netting\n(Directed Cycle Detection + Multilateral Clearing)"]
    DQ3 -- "No (Bilateral Wholesale)" --> DvP_Model1
```

---

## Decision Tree 4: Asset Tokenization Architecture & Standards

```mermaid
flowchart TD
    TokStart["Tokenize Financial Security"] --> TQ1{"Is the asset a debt security, fund, or equity regulated by SEC / ESMA / SPK?"}
    
    TQ1 -- "Yes (Regulated Security)" --> TQ2{"Does national law require Hague PRIMA choice-of-law metadata embedding?"}
    TQ1 -- "No (Utility / Governance)" --> Tok_ERC20["Standard ERC-20 / Native Primitive\n(Unrestricted Transfers - High Regulatory Risk)"]
    
    TQ2 -- "Yes" --> Tok_ERC3643["ERC-3643 (T-REX) Permissioned Token\n(ONCHAINID KYC Registry + 50k Gas Sandbox\n+ EIP-1153 Transient Mutex + PRIMA Choice-of-Law)"]
    TQ2 -- "No" --> Tok_ERC1400["ERC-1400 Security Token Standard\n(Partitioned Ledger State)"]
```
