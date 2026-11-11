# Bonus Lab: Enterprise Threat Modeling as Code (TMaC) & FAIR-CAM Quantitative Monte Carlo Risk Engine

## 1. Executive Summary & Real-World Institutional Scenario

Traditional qualitative risk matrices (Red / Amber / Green heatmaps) and generic Web2 STRIDE models fail in institutional DLT environments for three reasons:
1. **Missing Domain Vectors (Legal & Market Manipulation):** Standard STRIDE omits **Legal / Regulatory Finality Risk (`L`)** (such as missing Hague PRIMA choice-of-law metadata resulting in Basel Group 2 1250% capital charges) and **Market / Economic Manipulation (`M`)** (such as MEV sandwiching or oracle TWAP skewing).
2. **Inability to Compute Prudential Capital Reserves:** Bank Risk Committees and regulators (**DORA Art. 8** & **Basel BCBS SCO60**) require currency-denominated **Annualized Loss Expectancy ($\text{ALE}$)** and **99th Percentile Value-at-Risk ($\text{VaR}_{99\%}$)** rather than subjective "Medium/High" labels.
3. **Architecture Drift:** Static PDF threat models become obsolete the moment developers modify smart contracts, cross-chain bridges, or HSM enclave configurations in CI/CD.

This lab implements a programmatic **8-Boundary STRIDE-LM Threat Modeling as Code (TMaC) Engine** and a **10,000-Run FAIR-CAM Monte Carlo Financial Risk Simulator**.

---

## 2. Step-by-Step Architectural Walkthrough

```mermaid
flowchart LR
    subgraph TMaC ["1. Programmatic 8-Boundary DFD Graph (threat_model_dlt.py)"]
        TB1_8["Trust Boundaries TB-1 to TB-8 (HSM, MPC, Sentry, EVM, Bridge)"]
        Rules["Automated STRIDE-LM & PRIMA Rule Engine"]
        TB1_8 --> Rules
    end

    subgraph FAIR ["2. 10,000-Run FAIR-CAM Monte Carlo (risk_engine_fair.py)"]
        TEF["PERT Threat Event Frequency (TEF) + Dynamic Gas/MEV Surcharge"]
        LM["Log-Normal Loss Magnitude (Primary + Regulatory Fines)"]
        VaR["Compute ALE & 99% Tail Capital Reserve (VaR 99%)"]
        TEF & LM --> VaR
    end

    Rules -->|"Unmitigated Control Gaps"| FAIR
```

### Key Code Components in This Lab

1. **`threat_model_dlt.py` (`EnterpriseDLTThreatModel`):**
   - Models all 8 institutional trust boundaries (`TB-1` Client Edge through `TB-8` Cross-Chain Bridge Escrow) as a directed graph.
   - Automatically flags **STRIDE-LM** violations: missing FIDO2 intent binding (`S/T`), unblinded ZK-PoR (`I`), missing EIP-3076 slashing watermarks (`D`), missing Hague PRIMA legal metadata (`L`), and unencrypted mempool MEV exposure (`M`).
   - Enforces **SLSA Level 3 / Sigstore SBOM Gate** prior to CI/CD deployment.
2. **`risk_engine_fair.py` (`FAIRMonteCarloEngine`):**
   - Runs **10,000 deterministic Monte Carlo simulations** using Beta-PERT distributions for Threat Event Frequency ($\text{TEF}$) and Log-Normal distributions for Loss Magnitude ($\text{LM}$).
   - Evaluates **Adversary Economic Payoff Inversion** ($\mathbb{E}[\text{Gain}] < C_{\text{attack}} + \text{SlashedBond}$), proving how cryptographic slashing bonds make attacks economically irrational.

---

## 3. Automated Verification Test Suite (`7/7 Tests`)

| Test ID | Verification Test | Threat Mitigated | Expected Security Outcome |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_8_boundary_dfd_graph_completeness` | `TH-B2.1` (Unmapped Assets) | Verifies all 8 institutional trust boundaries (`TB-1` to `TB-8`) and cross-boundary data flows. |
| **TEST 2** | `test_stride_lm_automated_threat_generation` | `TH-B1.1`, `TH-B1.2` | Detects all 8 STRIDE-LM categories when security controls are toggled off. |
| **TEST 3** | `test_prima_choice_of_law_metadata_check` | `TH-B1.1` (Group 2 Penalty) | Flags missing Hague PRIMA governing law metadata on tokenized securities. |
| **TEST 4** | `test_cross_chain_tb8_escrow_timelock_check` | `TH-B2.3` (Bridge Freeze) | Flags cross-chain bridge flow lacking deterministic timeout auto-refunds. |
| **TEST 5** | `test_fair_cam_10000_monte_carlo_var99` | Qualitative Guesswork | Computes currency-denominated $\text{ALE}$ and $\text{VaR}_{99\%}$ across 10,000 iterations, proving $>85\%$ capital reduction with full controls. |
| **TEST 6** | `test_economic_adversary_payoff_inversion` | `TH-B3.2` (Profitable Exploit) | Proves mandatory validator slashing bond inverts net attacker ROI into negative territory. |
| **TEST 7** | `test_slsa_level3_sbom_cicd_gate` | `TH-B4.2` (Supply Chain) | Blocks CI/CD release if provenance attestation is below `SLSA_LEVEL_3`. |

---

## 4. How to Run

```bash
python3 labs/lab-bonus-threat-modeling/verify_threat_model.py
```
