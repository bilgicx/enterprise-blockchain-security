# Lab 5: Zero-Knowledge Proof of Reserve (ZK-PoR) & GDPR Article 17 / KVKK Article 7 Cryptographic Shredding

## 1. Executive Summary & Real-World Institutional Scenario

Financial institutions operating digital asset custody platforms or issuing tokenized deposits face two seemingly contradictory regulatory mandates:
1. **Verifiable Solvency Without Customer Data Leakage (MiCA Title III/IV & SPK Art. 35/B-C):** Custodians must prove that their on-chain vault reserves are strictly greater than or equal to total customer liabilities ($\text{Assets}_{\text{Vault}} \ge \sum \text{Liabilities}_i$) without publishing individual institutional client balances on a public ledger, and must prevent malicious **Negative-Balance Liability Underflow Attacks (`TH-54.1`)** where an insolvent operator inserts a negative dummy account to artificially lower total liabilities.
2. **Right to Erasure vs. Blockchain Immutability (GDPR Art. 17 & KVKK Law No. 6698 Art. 7):** Because an immutable blockchain ledger cannot be edited or deleted retroactively, storing raw or deterministically hashed Personally Identifiable Information (PII) on-chain is a direct statutory violation (`TH-53.1`).

This lab implements a **Zero-Knowledge Merkle Sum Tree Proof-of-Reserve Engine** and a **Dual-Authorization Cryptographic Shredding Vault** (`PKCS#11 C_DestroyObject`) alongside a **Basel BCBS SCO60 20 bps Basis Risk Monitor**.

---

## 2. Step-by-Step Architectural Walkthrough

```mermaid
flowchart LR
    subgraph PoR ["1. ZK Merkle Sum Tree (Proof of Reserve)"]
        L1["Client A: $5M (256-bit Salt)"]
        L2["Client B: $12M (256-bit Salt)"]
        Root["Merkle Sum Root: $17M <= Vault Reserve ($20M)"]
        L1 & L2 -->|"Non-Negativity Range Check (>= 0)"| Root
    end

    subgraph Shred ["2. GDPR Art. 17 / KVKK Art. 7 Crypto-Shredding"]
        OnChain["On-Chain Commitment: H(SubjectID || Salt)"]
        OffChain["Off-Chain AES-256-GCM Ciphertext"]
        HSM["HSM Per-Subject Key (DPO + CISO Quorum)"]
        HSM -.->|"C_DestroyObject Zeroization"| OffChain
    end
```

### Key Code Components in This Lab

1. **`zk_por_engine.py` (`MerkleSumTreeEngine` & `BaselBasisRiskMonitor`):**
   - Enforces strict 64-bit unsigned range checks ($0 \le v_i < 2^{64}$) on every leaf and internal node addition, blocking negative balance injection (`TH-54.1`).
   - Uses 256-bit cryptographic blinding salts per client leaf so inclusion proofs reveal zero information about sibling balances.
   - Evaluates **Two-Tiered Staggered PoR Circuit Breakers**: Tier 1 Alert if discrepancy exceeds **25 bps** (`0.25%`); Tier 2 Hard Pause if discrepancy exceeds **100 bps** (`1.00%`).
2. **`crypto_shredding_vault.py` (`CryptoShreddingVault`):**
   - Stores zero PII on-chain (only salted commitments) and encrypts off-chain KYC records using unique per-subject `HKDF-SHA256` keys held in an HSM.
   - Enforces **Dual-Authorization Quorum** (**Data Protection Officer + CISO** signatures) before executing `C_DestroyObject` key zeroization, preventing malicious insider mass-shredding (`TH-53.2`).

---

## 3. Automated Verification Test Suite (`6/6 Tests`)

| Test ID | Verification Test | Threat Mitigated | Expected Security Outcome |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_merkle_sum_tree_solvency_and_inclusion` | Insolvency / Balance Leak | Verifies root liability sum against vault reserves and validates blinded client inclusion proof. |
| **TEST 2** | `test_negative_balance_injection_blocked` | `TH-54.1` (Underflow Fraud) | Rejects attempt to insert a `-5,000,000` balance leaf via strict non-negativity range constraints. |
| **TEST 3** | `test_staggered_por_circuit_breaker` | Oracle / Reserve Drift | Triggers `TIER_1_WARNING` at 50 bps and `TIER_2_HARD_PAUSE` at 150 bps reserve deficit. |
| **TEST 4** | `test_gdpr_crypto_shredding_right_to_erasure` | `TH-53.1` (On-Chain PII) | Destroys per-subject HSM key (`C_DestroyObject`), rendering off-chain ciphertext permanently unrecoverable while preserving ledger block hashes. |
| **TEST 5** | `test_unauthorized_shredding_blocked` | `TH-53.2` (Insider Sabotage) | Rejects unilateral key deletion attempt lacking joint `DPO + CISO` cryptographic authorization. |
| **TEST 6** | `test_basel_bcbs_sco60_basis_risk_monitor` | BCBS SCO60 Group 2 Reclass | Confirms Group 1b eligibility at $\le 20\text{ bps}$ and triggers Group 2 reclassification alert at $> 20\text{ bps}$. |

---

## 4. How to Run

```bash
python3 labs/lab-05-zk-por-crypto-shredding/verify_lab_05.py
```
