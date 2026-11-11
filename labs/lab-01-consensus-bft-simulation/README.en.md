# Lab 1: BFT Consensus State Machine, Equivocation Slashing & Zero-Trust Sentry Defense

## 1. Executive Summary & Real-World Institutional Scenario

Permissioned institutional DLT networks (such as Hyperledger Besu QBFT, Quorum IBFT 2.0, and Canton BFT) rely on deterministic Byzantine Fault Tolerant consensus ($N = 3f + 1$) to guarantee zero-fork settlement finality. However, enterprise validator clusters face severe network-layer and consensus-layer threats:
- **Validator Equivocation / Double-Signing (`TH-03.1`):** A compromised or malicious validator signs two conflicting block hashes at the same sequence height and round, attempting to create a split-brain fork across two banks.
- **P2P Eclipse & Sybil Isolation (`TH-03.2`, `TH-03.4`):** An attacker monopolizes incoming peer connections to an institution's node or spoofs validator identities without mutual TLS (mTLS), starving the node of real consensus messages.
- **Byzantine Fault Boundary Violation (`> 33%` Offline):** If more than $f = \lfloor(N-1)/3\rfloor$ validators go offline, the network must immediately fail closed (halting block production) rather than allowing a minority partition to finalize unverified blocks.

---

## 2. Step-by-Step Architectural Walkthrough

```mermaid
sequenceDiagram
    autonumber
    participant Peer as External P2P Node
    participant Sentry as Zero-Trust Sentry Firewall (mTLS + Allowlist)
    participant Val0 as Validator 0 (Proposer)
    participant Quorum as Validator Cluster (VAL_1, VAL_2, VAL_3)

    Peer->>Sentry: 1. Inbound TCP/RLPx Connection Attempt
    Sentry->>Sentry: 2. Verify Mutual TLS Certificate & Static Consortium Allowlist
    alt Untrusted Peer / Failed mTLS
        Sentry-->>Peer: Drop Connection & Emit SIEM Alert (MITRE T1498 / STRIDE-D)
    else Authenticated Consortium Validator
        Val0->>Quorum: 3. Broadcast PRE_PREPARE (Sequence 1, Round 0)
        Quorum->>Quorum: 4. Verify No Equivocation & Broadcast PREPARE (2f+1 Quorum)
        Quorum->>Quorum: 5. Broadcast COMMIT & Assemble Finality Certificate (2f+1 Signatures)
    end
```

### Key Code Components in This Lab

1. **`bft_consensus_node.py` (`BFTValidatorNode` Class):**
   - Implements the complete QBFT state machine (`NEW_ROUND` $\to$ `PRE_PREPARE` $\to$ `PREPARE` $\to$ `COMMIT` $\to$ `FINALIZED`).
   - Enforces the mathematical quorum formula $Q = 2f + 1$ where $f = \lfloor(N-1)/3\rfloor$. For $N=4$, $f=1$ and $Q=3$.
   - `check_equivocation()`: Detects when a validator broadcasts two distinct block hashes for the same `(sequence, round, msg_type)`, automatically constructing an immutable `EquivocationProof` and adding the offender to `slashed_validators`.
2. **`network_threat_simulator.py` (`SentryNodeFirewall` & `BFTConsensusClusterSimulator`):**
   - `evaluate_peer_connection()`: Enforces dual-gate perimeter protection requiring both cryptographic `mTLS` authentication and membership in the consortium static allowlist.
   - Generates structured SIEM telemetry mapped to **STRIDE-LM** categories and **MITRE ATT&CK** techniques (`T1190`, `T1498`, `T1565`).

---

## 3. Automated Verification Test Suite (`5/5 Tests`)

| Test ID | Test Function | Threat Mitigated | Expected Security Outcome |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_benign_bft_consensus_round` | Probabilistic Re-org | 4-validator cluster completes PrePrepare/Prepare/Commit and produces a 3-of-4 `FinalityCertificate`. |
| **TEST 2** | `test_byzantine_equivocation_slashing` | `TH-03.1` (Double Signing) | Rogue validator `ADV_3` sends conflicting `0xAAAA` and `0xBBBB` votes; honest nodes extract `EquivocationProof` and slash `ADV_3`. |
| **TEST 3** | `test_sentry_mtls_peer_defense` | `TH-03.2`, `TH-03.4` (Sybil/Eclipse) | Spoofed mTLS peer and non-allowlisted Eclipse attacker dropped at Sentry DMZ boundary. |
| **TEST 4** | `test_fault_tolerance_threshold_safety` | Split-Brain Partition | Network maintains liveness with 1 node offline ($3/4 \ge 2f+1$), and halts safely when 2 nodes are offline ($2/4 < 2f+1$). |
| **TEST 5** | `test_stride_mitre_telemetry_alerts` | Blind SOC Operations | Emits structured `CRITICAL` alert tagged with `STRIDE-D` and `MITRE T1498`. |

---

## 4. How to Run

```bash
python3 labs/lab-01-consensus-bft-simulation/verify_lab_01.py
```
