# Lab 0: Delivery versus Payment (DvP) Atomic Settlement, LSM Netting & Basel BCBS SCO60 Capital Engine

## 1. Executive Summary & Real-World Institutional Scenario

In traditional financial markets (TradFi), securities settlement and cash clearing often occur on separate ledgers (e.g., Central Securities Depositories vs. Central Bank RTGS systems), creating **Herstatt Risk** (principal counterparty risk) if one leg executes while the reciprocal leg fails. When institutions transition to Distributed Ledger Technology (DLT), naive smart contract implementations or unauthenticated cross-chain bridges introduce catastrophic vulnerabilities:
- **Leg Desynchronization (`TH-01.1`):** The cash leg settles on Network B, while the tokenized bond fails to release on Network A due to gas exhaustion or network partition.
- **Pre-Settlement Liquidity Griefing (`TH-01.3`):** A malicious counterparty initiates a large DvP swap, locking the bank's high-quality liquid assets (HQLA) in escrow without ever providing the cash leg, starving the bank's intraday liquidity.
- **Intraday Gross DvP Gridlock (`TH-01.6`):** Under pure Model 1 gross-gross settlement, circular dependencies among banks (Bank A owes Bank B, Bank B owes Bank C, Bank C owes Bank A) freeze clearing when individual intraday cash buffers run low.
- **Basel BCBS SCO60 Punitive Capital Charge:** Under the Basel Committee's prudential treatment of crypto-asset exposures (**BCBS SCO60**), if a tokenized bond lacks unconditional legal settlement finality (PRIMA) or bankruptcy-remote custody segregation, it is stripped of its **Group 1a** status and reclassified as **Group 2**, triggering a punitive **1250% risk weight** (requiring 100% dollar-for-dollar capital deduction).

---

## 2. Step-by-Step Architectural Walkthrough

```mermaid
sequenceDiagram
    autonumber
    participant BankA as Bank A (Seller)
    participant DvP as DvP Atomic Engine (2PC & LSM)
    participant RTGS as Central Bank RTGS (TARGET2 / EFT)
    participant BankB as Bank B (Buyer)

    BankA->>DvP: 1. Lock Tokenized Bond (GOVT_BOND_2030) in Cryptographic Escrow
    BankB->>DvP: 2. Submit DvP Instruction & Lock Cash / RTGS Trigger
    alt Model 1 Direct Gross-Gross Swap
        DvP->>DvP: 3a. Verify Pre-Conditions (Solvency & Asset Availability)
        DvP->>BankB: 4a. Simultaneously Deliver Bond
        DvP->>BankA: 4b. Simultaneously Credit Cash (SHA-256 Settlement Hash)
    else Circular Intraday Liquidity Gridlock (A -> B -> C -> A)
        DvP->>DvP: 3b. Run Directed Cycle Detection (DFS Netting Engine)
        DvP->>DvP: 4c. Settle Offsetting Cash Net & Deliver Securities Gross
    else Counterparty Defaults / Time-Lock Expires
        DvP->>BankA: 3c. Execute Deterministic Auto-Refund (CPMI-IOSCO PFMI 8)
    end
```

### Key Code Components in This Lab

1. **`dvp_engine.py` (`DvPEngine` Class):**
   - `execute_model_1_atomic_settlement()`: Implements a strict Two-Phase Commit (2PC) state transition. Phase 1 validates both seller security balances and buyer cash balances; Phase 2 mutates both balances atomically and generates a deterministic `SHA-256` settlement finality certificate.
   - `process_timeout_refund()`: Enforces **CPMI-IOSCO PFMI Principle 8** deterministic expiration time-locks, automatically clawing back escrowed securities if the counterparty fails to fund within the window.
   - `solve_liquidity_gridlock_lsm()`: Constructs a directed graph of pending settlement instructions and executes Depth-First Search (DFS) cycle detection to resolve multilateral gridlocks atomically without requiring external cash injection.
   - `verify_rtgs_central_bank_callback()`: Verifies `HMAC-SHA256` cryptographic signatures from Central Bank RTGS webhooks (e.g., TARGET2, Fedwire, TCMB EFT) before releasing on-chain assets.
2. **`basel_capital_verifier.py` (`BaselBCBS60Verifier` Class):**
   - `evaluate_asset()`: Evaluates tokenized traditional assets (`GROUP_1A`), stablecoins (`GROUP_1B`), and unbacked/non-compliant assets (`GROUP_2`). Checks legal settlement finality, bankruptcy-remote custody, and the **20 bps** stabilization test.

---

## 3. Automated Verification Test Suite (`5/5 Tests`)

| Test ID | Test Function | Threat Mitigated | Expected Security Outcome |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_dvp_model_1_atomic_settlement` | `TH-01.1`, `TH-01.2` | Simultaneous transfer of 50 `GOVT_BOND_2030` units and €5,000,000 cash with cryptographic receipt. |
| **TEST 2** | `test_dvp_model_1_timeout_refund` | `TH-01.3` (Liquidity Griefing) | Unfunded instruction rejected; deterministic auto-refund triggered after 60-second escrow expiry. |
| **TEST 3** | `test_liquidity_saving_mechanism_netting` | `TH-01.6` (Intraday Gridlock) | Circular €10M obligation across Bank A, Bank B, and Bank C resolved with only €500k cash buffer via LSM cycle netting. |
| **TEST 4** | `test_rtgs_central_bank_trigger_and_rollback` | `TH-01.7` (RTGS Desync) | Forged Central Bank callback (`deadbeef...`) rejected (`FAIL-CLOSED`); valid HMAC callback settles asset. |
| **TEST 5** | `test_basel_bcbs60_capital_adequacy` | BCBS SCO60 Non-Compliance | Compliant bond assigned 20% risk weight (€160k capital); bond lacking legal finality penalized with **1250% risk weight** (€10M capital charge). |

---

## 4. How to Run & Expected Output

Run the test harness from the repository root:

```bash
python3 labs/lab-00-dvp-atomic-settlement/verify_lab_00.py
```
