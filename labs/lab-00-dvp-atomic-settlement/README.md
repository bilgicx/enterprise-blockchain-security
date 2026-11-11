# Lab 0: Delivery versus Payment (DvP) Atomic Settlement & Basel BCBS SCO60 Verifier

## Architectural Overview

This laboratory implements the foundational settlement architectures and regulatory prudential capital requirements covered in **Module 0: DLT & Digital Asset Fundamentals for Financial Institutions**.

Enterprise tokenized asset transactions require absolute settlement finality and protection against principal counterparty risk. This lab provides runnable implementations of:
1. **DvP Model 1 (Gross-Gross Atomic Settlement):** Simultaneous two-phase commit (2PC) asset and cash transfers eliminating cross-chain leg desynchronization (`TH-01.1`) and settlement re-orgs (`TH-01.2`).
2. **CPMI-IOSCO PFMI Principle 8 Timeout Auto-Refund:** Deterministic time-lock clawbacks that thwart pre-settlement liquidity griefing (`TH-01.3`) where malicious counterparties attempt to lock liquidity.
3. **Liquidity Saving Mechanism (LSM):** Directed cycle-detection multilateral netting algorithm that identifies circular interbank liquidity dependencies (e.g., Bank A -> Bank B -> Bank C -> Bank A) and clears them simultaneously without requiring gross liquidity injection (`TH-01.6`).
4. **RTGS Central Bank Trigger Callback:** Cryptographically authenticated webhook and trigger gateway connecting DLT state mutations to Central Bank Real-Time Gross Settlement systems (TARGET2 / Fedwire / TCMB EFT), preventing callback desynchronization (`TH-01.7`).
5. **Basel Committee BCBS SCO60 Capital Engine:** Evaluates tokenized securities under the Basel digital asset framework, calculating Risk-Weighted Assets (RWA) and enforcing the punitive **1250% Group 2 risk weight** (100% capital deduction) if legal finality or custody segregation fails.

---

## Lab Files

| File | Description |
| :--- | :--- |
| `dvp_engine.py` | Production settlement engine supporting Model 1, Model 2, LSM cycle netting, and RTGS trigger callbacks. |
| `basel_capital_verifier.py` | BCBS SCO60 capital risk-weight engine evaluating Group 1a, Group 1b, and Group 2 exposures. |
| `verify_lab_00.py` | Comprehensive verification test harness executing 5 automated test cases. |

---

## Running the Verification Suite

Execute the automated test suite directly:

```bash
python3 labs/lab-00-dvp-atomic-settlement/verify_lab_00.py
```
