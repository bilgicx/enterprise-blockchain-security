# Lab 1: BFT Consensus Simulation & Zero-Trust Sentry Defense

## Architectural Overview

This laboratory implements the consensus security, Byzantine fault tolerance, and network-layer defense models taught in **Module 1: Threat Landscape & Security Architecture Principles**.

Permissioned financial consortia require deterministic finality and resilience against both adversarial network attacks and compromised validator nodes. This lab provides runnable implementations of:
1. **QBFT / IBFT 2.0 State Machine ($N = 3f + 1$):** Complete round progression (`PrePrepare` -> `Prepare` -> `Commit` -> `Finalized`) enforcing the supermajority quorum requirement of $2f + 1$ commit signatures to generate an immutable Finality Certificate.
2. **Cryptographic Equivocation & Slashing Detection:** Automatic detection of double-proposing or double-voting (`TH-03.1`), extracting conflicting signed messages as cryptographic proof of fraud and evicting/slashing the rogue validator.
3. **Zero-Trust Sentry Node Firewall:** Outer perimeter DMZ proxy enforcing mutual TLS (mTLS) certificate handshakes and static consortium allowlists, preventing Sybil spoofing (`TH-03.4`) and P2P Eclipse isolation attacks (`TH-03.2`).
4. **33% Byzantine Fault Boundary Verification:** Demonstrates deterministic liveness when $f$ nodes fail or disconnect, alongside fail-closed safety preservation (halting block production rather than risking split-brain forks) when $> f$ nodes are unreachable.
5. **STRIDE-LM & MITRE ATT&CK DLT Telemetry Logger:** Standardized security alerting for enterprise SIEM correlation (e.g., `T1498 - Network DoS / Eclipse`, `STRIDE-R - Repudiation via Equivocation`).

---

## Lab Files

| File | Description |
| :--- | :--- |
| `bft_consensus_node.py` | Core BFT validator node state machine with quorum enforcement and equivocation detection. |
| `network_threat_simulator.py` | Sentry firewall, peer evaluator, and adversarial network attack simulator. |
| `verify_lab_01.py` | Comprehensive verification test harness executing 5 automated test cases. |

---

## Running the Verification Suite

Execute the automated test suite directly:

```bash
python3 labs/lab-01-consensus-bft-simulation/verify_lab_01.py
```
