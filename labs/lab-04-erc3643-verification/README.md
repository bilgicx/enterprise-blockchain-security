# Lab 4: ERC-3643 Permissioned Token & Invariant Verification

## Objective
Implement and verify an institutional-grade permissioned security token (ERC-3643 / T-REX) with decentralized ONCHAINID identity claims, dynamic modular compliance rules (investor caps, rolling velocity limits, sanctions filtering), judicial asset recovery (`forcedTransfer`), and automated invariant fuzzing.

## Architecture

```text
+-----------------------------------------------------------------------------------+
|                            ONCHAINID Claim Registry                               |
|   Alice ONCHAINID: Topic 1 (KYC) signed by Euroclear (Valid: True, Country: US)   |
|   Bob ONCHAINID:   Topic 1 (KYC) signed by Euroclear (Valid: True, Country: US)   |
|   Eve (Unregistered) / Dave (Sanctioned Country 999) / Charlie (Forged Claim)     |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                        Institutional Identity Registry                            |
|             Maps: 0xAlice -> Alice ONCHAINID | 0xBob -> Bob ONCHAINID             |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                         Modular Compliance Engine                                 |
|  1. Sanctions Check: Country != 999                                               |
|  2. Investor Concentration: Max 2,000 holders per jurisdiction                   |
|  3. Rolling Velocity Cap: Maximum $1,000,000 per rolling 24-hour period           |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                        ERC-3643 Token Core Engine                                 |
|  Functions: transfer(), forcedTransfer(), freeze(), recoveryAddress()             |
|  Invariants: TotalSupply == Sum(Balances) | Unverified Balance == 0               |
+-----------------------------------------------------------------------------------+
```

## Lab Files
- `erc3643_model.py`: Pure-Python institutional implementation of the decoupled ERC-3643 standard (ONCHAINID, Identity Registry, Modular Compliance Engine, Token Core).
- `test_invariants.py`: Automated 5-stage invariant verification test suite verifying compliant settlement, regulatory rejection, dynamic rules, judicial recovery, and 10,000 multi-actor invariant fuzzing iterations.

## Verification
Execute the test harness:
```bash
python3 test_invariants.py
```

All 5 verification test stages must pass with `SUCCESS`.
