# Lab 2: End-to-End Cryptographic Intent Binding & MPC-TSS Signing Policy Engine

## 1. Executive Summary & Real-World Institutional Scenario

One of the most catastrophic attack vectors in institutional digital asset custody (exemplified by major exchange and bridge compromises) occurs when an attacker compromises the **Core Banking Application Server or Middleware API** (`TH-02.4`) and submits a tampered transaction payload (replacing the legitimate counterparty destination address with an attacker wallet) to the automated **MPC-TSS or HSM Signing Cluster**. If the MPC cluster merely checks API keys and signs raw transaction hashes (**Blind Signing**), the institution's treasury is drained in seconds.

This lab implements **End-to-End Cryptographic Intent Binding** combined with a declarative **Tier 1 Policy Engine** and a **2-of-3 Threshold Signature Scheme (MPC-TSS)** cluster:
- **Human Treasury Hardware Attestation (FIDO2 / WebAuthn + EIP-712):** Treasury officers sign structured, human-readable transaction parameters on physical hardware tokens before submission.
- **Zero-Trust Policy Engine Verification:** Recomputes the canonical EIP-712 digest from the transaction fields and verifies the human operator's elliptic-curve signature (`secp256k1` Schnorr) *independent* of the middleware server, while enforcing 72-hour whitelists and rolling hourly velocity limits.
- **Authenticated MPC Quorum Gate:** The Tier 0 MPC nodes refuse to participate in threshold signing unless presented with a cryptographically signed Policy Ticket bound to the exact payload hash.

---

## 2. Step-by-Step Architectural Walkthrough

```mermaid
sequenceDiagram
    autonumber
    actor Officer as Treasury Officer (FIDO2 Hardware Token)
    participant API as Core Banking Middleware (Untrusted Zone)
    participant Policy as Tier 1 Policy Engine (Enclave)
    participant MPC as Tier 0 MPC-TSS Cluster (2-of-3 Quorum)

    Officer->>API: 1. Sign EIP-712 Structured Intent (Recipient, Amount, Nonce)
    API->>Policy: 2. Forward Transaction Payload + Officer FIDO2 Signature
    Policy->>Policy: 3. Reconstruct Canonical Digest & Verify Officer Signature
    Policy->>Policy: 4. Check 72h Counterparty Whitelist & 60m Velocity Limit
    alt API Tampered with Recipient or Velocity Exceeded
        Policy-->>API: REJECT & Emit High-Severity SOC Alert
    else Cryptographic Intent & Policy Verified
        Policy->>MPC: 5. Issue Signed Policy Approval Ticket
        MPC->>MPC: 6. Execute 2-of-3 Threshold Signing Ceremony
        MPC-->>Officer: 7. Return Valid 64-Byte On-Chain Signature
    end
```

### Key Code Components in This Lab

1. **`crypto_utils.py`:** Pure-Python implementation of `secp256k1` elliptic curve point addition, scalar multiplication, and Schnorr signature generation/verification (zero external `pip` dependencies).
2. **`intent_binding.py`:** Constructs deterministic EIP-712 structured domain separators and payload hashes, binding destination address, asset amount, chain ID, and replay-protection nonce to the Treasury Officer's hardware key.
3. **`policy_engine.py`:** Enforces three mandatory institutional gates:
   - Gate 1: Cryptographic Intent Signature Verification (detects Man-in-the-Middle API payload tampering).
   - Gate 2: 72-Hour Cool-Down Counterparty Address Whitelist.
   - Gate 3: Rolling 60-Minute Cumulative Velocity Limit ($10,000,000 cap).
4. **`mock_mpc_signer.py`:** Simulates a 2-of-3 distributed key share cluster that verifies the Policy Engine's cryptographic authorization ticket before combining partial signatures.

---

## 3. Automated Verification Test Suite (`4/4 Tests`)

| Test ID | Test Case | Threat Mitigated | Expected Security Outcome |
| :--- | :--- | :--- | :--- |
| **TEST 1** | **Legitimate Institutional Settlement** | Baseline Operation | Valid FIDO2 intent + whitelisted destination within velocity limit produces a verified 64-byte MPC signature. |
| **TEST 2** | **Compromised Middleware API Tampering** | `TH-02.4` (API Payload Swap) | Middleware alters recipient address from `0xBankB` to `0xAttacker` in transit; Policy Engine detects signature mismatch and aborts. |
| **TEST 3** | **Rolling Velocity Limit Exhaustion** | Insider / Rapid Drain | Validly signed transactions exceeding the rolling hourly cap are blocked automatically by the Policy Engine. |
| **TEST 4** | **Direct-to-MPC Bypass Attempt** | Lateral Movement | Attacker attempting to query the MPC cluster directly without a valid Policy Engine ticket is rejected (`FAIL-CLOSED`). |

---

## 4. How to Run

```bash
python3 labs/lab-02-mpc-intent-binding/test_harness.py
```
