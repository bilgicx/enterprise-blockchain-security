# Lab 5: ZK Proof of Reserve & GDPR Article 17 Cryptographic Shredding

## Objective
Implement and verify an institutional-grade Zero-Knowledge Proof of Reserve (PoR) Merkle Sum Tree engine and a GDPR Article 17 Cryptographic Shredding Vault enforcing per-subject hardware key zeroization, salted on-chain commitments, and Basel BCBS SCO60 basis risk monitoring.

## Architecture

```text
+-----------------------------------------------------------------------------------+
|                        GDPR Article 17 Crypto-Shredding                           |
|  1. Onboarding: Generate Per-Subject AES-256 Key in FIPS HSM                      |
|  2. Off-Chain Vault: Store Encrypted PII                                         |
|  3. On-Chain Ledger: Anchor 256-bit Salted Commitment (SHA-256(PII || Salt))      |
|  4. Right to be Forgotten: Hardware Zeroization (C_DestroyObject) in HSM          |
|  5. Result: Ciphertext becomes mathematically irrecoverable noise (NIST SP 800-88)|
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                    ZK Merkle Sum Tree Proof of Reserve (PoR)                      |
|  - Invariant 1: Non-Negative Leaf Balance Range Proofs (Prevents fake balances)   |
|  - Invariant 2: Node_parent = (Hash(L || R), L.sum + R.sum)                      |
|  - Invariant 3: Solvency Verification: Physical Custodian Reserves >= Liabilities|
|  - Basel BCBS SCO60: Monitor 20 bps basis risk spread; flag Group 2 penalty risk  |
+-----------------------------------------------------------------------------------+
```

## Lab Files
- `zk_por_engine.py`: Merkle Sum Tree implementation with non-negative balance range assertions, solvency ratio calculation, and Basel BCBS SCO60 20 bps peg monitoring.
- `crypto_shredding_vault.py`: GDPR Article 17 privacy vault simulating FIPS 140-3 HSM key lifecycle, salted cryptographic commitments, and hardware zeroization.
- `verify_lab_05.py`: Executable 6-stage test harness verifying solvency, negative balance rejection, commitment anchoring, key zeroization, post-shred unrecoverability, and basis risk alarms.

## Verification
Execute the test harness:
```bash
python3 verify_lab_05.py
```

All 6 test stages must pass with `SUCCESS`.
