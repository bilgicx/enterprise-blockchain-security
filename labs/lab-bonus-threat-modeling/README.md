# Bonus Lab: Enterprise DLT Threat Modeling & Quantitative Risk Engine

## Objective
Implement and verify an institutional Threat Modeling as Code (TMaC) framework and FAIR-CAM quantitative risk engine for enterprise financial DLT architectures, enforcing automated CI/CD security assertion gates, calibrated DREAD scoring, 10,000-iteration Monte Carlo loss modeling, and programmatic DORA Article 8 compliance dossiers.

## Architecture

```text
+-----------------------------------------------------------------------------------+
|                        Threat Modeling as Code (pytm Graph)                       |
|   - 4 Trust Boundaries: Internet WAN | DMZ Perimeter | Validator VPC | Silicon   |
|   - 6 Components: Consortium Peer | Sentries 1 & 2 | Besu Validator | Signer | HSM|
|   - 5 Data Flows: mTLS P2P | Outbound Tunnel | Local Signing Bus | Hardware Bus   |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                      STRIDE-LM & CI/CD Assertion Gate Engine                      |
|   - Gate 1: Boundary Crossings MUST Enforce mTLS 1.3 Encryption                   |
|   - Gate 2: Air-Gapped Validator VPC strictly forbids direct inbound connections   |
|   - Gate 3: Cryptographic Signers must enforce hardware FIPS 140-3 hardening      |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                    FAIR-CAM Quantitative Risk Engine (Monte Carlo)                |
|   - BetaPert Loss Event Frequency (LEF) x Lognormal Loss Magnitude (LM)           |
|   - 10,000 Iterations: Annualized Loss Expectancy (ALE) & 99% Value-at-Risk (VaR) |
|   - Basel BCBS SCO60 Regulatory Capital Reserve Provisioning                      |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                     Adversarial Payoff Matrix & DORA Dossier                      |
|   - Economic Inversion: E[Profit] = P(Success)*Yield - (C_base + Gas + MEV) < 0   |
|   - Programmatic DORA Article 8 Risk Assessment Dossier with Git Commit SHA       |
+-----------------------------------------------------------------------------------+
```

## Lab Files
- `threat_model_dlt.py`: Programmatic TMaC graph engine with component modeling, trust boundary evaluation, STRIDE-LM rule evaluation, and DORA Article 8 export.
- `risk_engine_fair.py`: Calibrated DREAD scoring engine, 10,000-run FAIR-CAM Monte Carlo simulator (computing ALE and $\text{VaR}_{99\%}$), and adversarial economic payoff engine.
- `verify_threat_model.py`: Executable 7-stage verification test harness.

## Verification
Execute the test harness:
```bash
python3 verify_threat_model.py
```

All 7 test stages must pass with `SUCCESS`.
