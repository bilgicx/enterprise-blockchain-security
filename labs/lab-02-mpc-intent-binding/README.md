# Lab 2: Cryptographic Intent Binding & MPC Signing Policy

## Objective
Demonstrate how to prevent Core Banking API compromise from tricking an institutional MPC cluster into signing unauthorized transactions by implementing end-to-end cryptographic intent binding (WebAuthn / FIDO2 operator signing before payload submission to the threshold cluster).

## Architecture
- **`crypto_utils.py`:** Pure-Python implementation of Secp256k1 curve point arithmetic and Schnorr signatures (zero external pip dependencies).
- **`intent_binding.py`:** EIP-712 structured intent generation and FIDO2 hardware token signing emulation.
- **`policy_engine.py`:** Declarative policy enforcement: 72-hour counterparty address whitelisting, rolling 60-minute velocity limits, and intent signature verification.
- **`mock_mpc_signer.py`:** Simulated 2-of-3 CGGMP21 threshold cluster requiring authenticated policy tickets to release on-chain signatures.
- **`test_harness.py`:** Executable security test suite.

## Running the Verification Suite
Execute the test harness directly with Python 3:
```bash
python3 test_harness.py
```

### Verified Test Cases:
1. **Legitimate Settlement:** Human treasury officer signs canonical intent with FIDO2 key -> Policy Engine validates intent & limits -> MPC cluster generates valid 64-byte on-chain signature.
2. **API Payload Tampering Attack:** Compromised intermediate Core Banking server alters recipient address in flight -> Intent signature verification fails -> Request dropped with SOC alert.
3. **Velocity Limit Attack:** Legitimate transaction exceeding the rolling hourly threshold is blocked by the Policy Engine.
4. **Direct-to-MPC Bypass Attack:** Attacker calling the Tier 0 MPC cluster directly without an authorized Policy Engine ticket is rejected.
