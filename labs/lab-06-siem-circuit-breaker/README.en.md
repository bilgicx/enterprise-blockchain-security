# Lab 6: Unified 4-Layer SIEM Telemetry Correlation, Pre-Transaction KYT Gate & ERC-7265 Circuit Breaker

## 1. Executive Summary & Real-World Institutional Scenario

Traditional bank Security Operations Centers (SOCs) monitor firewall logs and host endpoints, remaining blind to on-chain smart contract exploits, mempool front-running, or unbacked minting until funds have already exited via cross-chain bridges. Conversely, purely on-chain monitors fail to detect off-chain HSM PKCS#11 brute-forcing or kernel-level container escapes (`TH-61.1`). Moreover, if an emergency `pause()` circuit breaker relies on a single admin key or unauthenticated webhook, an attacker can weaponize the circuit breaker itself to freeze bank settlement (`TH-63.1`).

This lab implements a **4-Layer Unified SIEM Correlation Engine** paired with a **Pre-Transaction KYT / FATF Travel Rule (IVMS101) Gate** and an **ERC-7265 Automated Rate-Limited Circuit Breaker**:
- **4-Layer Telemetry Ingestion:** Normalizes events across Layer 1 (Host/eBPF Tetragon), Layer 2 (HSM/MPC Enclave), Layer 3 (P2P/JSON-RPC), and Layer 4 (EVM Mempool & Event Logs) into OpenSearch ECS format.
- **Pre-Mempool Shadow Execution & KYT Sanctions Gate:** Simulates transactions prior to signing and blocks OFAC/MASAK sanctioned counterparties (`FAIL-CLOSED` on KYT API timeout).
- **ERC-7265 Outflow Rate Limiter & Regional 2-of-3 Unpause Quorum:** Automatically trips when rolling window outflows exceed liquidity thresholds, and requires a multi-region 2-of-3 quorum (`EU_FRANKFURT`, `US_NEW_YORK`, `APAC_SINGAPORE`) to unpause.

---

## 2. Step-by-Step Architectural Walkthrough

```mermaid
sequenceDiagram
    autonumber
    participant L1_4 as 4-Layer Telemetry (eBPF, HSM, RPC, EVM)
    participant SIEM as Unified SIEM Correlation Engine
    participant KYT as Pre-Tx KYT & IVMS101 Travel Rule Gate
    participant CB as ERC-7265 Smart Contract Circuit Breaker

    L1_4->>SIEM: 1. Stream Host eBPF, HSM PKCS#11, and EVM Logs
    SIEM->>SIEM: 2. Correlate Cross-Layer Attack Pattern (e.g., HSM Probe + Large Mint)
    SIEM->>CB: 3. Dispatch Authenticated Pause Trigger
    CB->>CB: 4. Trip ERC-7265 Outflow Breaker & Lock Settlement
    KYT->>KYT: 5. Screen Pre-Sign Payload Against Sanctions & Travel Rule
    Note over CB: Recovery Requires 2-of-3 Regional Quorum + Mathematical Proof of Eradication
```

### Key Code Components in This Lab

1. **`telemetry_parser.py` (`UnifiedSIEMCorrelator`):**
   - Ingests raw logs from Tetragon eBPF (`SYS_PTRACE`), HSM audit trails (`CKR_PIN_INCORRECT`), Besu JSON-RPC, and EVM `UnbackedMint` / `FlashLoan` traces, correlating multi-stage attacks within a 60-second sliding window.
2. **`circuit_breaker_engine.py` (`ERC7265CircuitBreaker` & `PreTransactionKYTGate`):**
   - Tracks rolling institutional vault outflows and automatically transitions contract state to `PAUSED_RATE_LIMIT` when outflow exceeds the threshold (e.g., >20% of TVL).
   - Enforces **Fail-Closed KYT Screening** (`TH-62.1`): if the external KYT provider times out or flags a sanctioned entity, signing is aborted before reaching the mempool.
   - Enforces **2-of-3 Regional Micro-Quorum** and **Mathematical Proof of Eradication** before allowing state resumption.

---

## 3. Automated Verification Test Suite (`6/6 Tests`)

| Test ID | Verification Test | Threat Mitigated | Expected Security Outcome |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_4_layer_siem_telemetry_normalization` | `TH-61.1` (Siloed Logs) | Normalizes eBPF, HSM, RPC, and EVM logs into unified ECS schema with severity scoring. |
| **TEST 2** | `test_cross_layer_attack_correlation` | Multi-Stage Intrusion | Correlates off-chain HSM PIN failure with anomalous on-chain mint attempt into a `CRITICAL` incident. |
| **TEST 3** | `test_erc7265_automatic_outflow_circuit_breaker` | Rapid Vault Drain | Automatically trips circuit breaker when cumulative outflow breaches the 15% rolling cap. |
| **TEST 4** | `test_pre_tx_kyt_sanctions_and_fail_closed` | `TH-62.1` (Sanctions Evasion) | Blocks sanctioned recipient and fails closed when KYT screening API is unreachable. |
| **TEST 5** | `test_regional_2_of_3_quorum_unpause` | `TH-63.1` (Single-Key Abuse) | Rejects single-region unpause; succeeds only when 2-of-3 global regions sign off. |
| **TEST 6** | `test_mathematical_proof_of_eradication_gate` | Premature Unpause | Blocks unpause if post-incident invariant check (`Assets >= Liabilities`) fails. |

---

## 4. How to Run

```bash
python3 labs/lab-06-siem-circuit-breaker/verify_siem_engine.py
```
