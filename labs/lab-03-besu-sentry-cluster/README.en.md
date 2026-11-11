# Lab 3: Hyperledger Besu 4-Validator Sentry Cluster, Microsegmentation & EIP-3076 Slashing Protection

## 1. Executive Summary & Real-World Institutional Scenario

Exposing an institutional validator node directly to public or consortium WAN networks—or enabling JSON-RPC APIs on a block-signing validator—violates **EU DORA Article 9** and **NIST CSF 2.0 (PR.AC)**, creating immediate risk of remote code execution, DDoS consensus starvation (`TH-31.1`), or private key extraction. Furthermore, during High Availability (HA) active-passive validator failovers, if the standby node boots with a stale block watermark, it can accidentally sign a block height already signed by the primary node, triggering an irreversible **Double-Signing Slashing Penalty (`TH-34.1`)**.

This lab provides a complete infrastructure-as-code specification and verification suite for an air-gapped **4-Validator Hyperledger Besu QBFT Cluster** shielded behind dual-homed **Sentry Proxies** and protected by an **EIP-3076 Monotonic Slashing Protection Engine**.

---

## 2. Step-by-Step Architectural Walkthrough

```mermaid
flowchart TB
    subgraph WAN ["Consortium WAN / External Peers"]
        ExtPeer["Partner Bank Node"]
    end

    subgraph DMZ ["sentry-dmz Network (Dual-Homed Boundary)"]
        S1["sentry-1 (P2P: 30303)"]
        S2["sentry-2 (P2P: 30304)"]
        RPC["rpc-gateway (Read-Only ETH,NET,WEB3)"]
    end

    subgraph Core ["validator-net (internal: true / Zero Public Ingress)"]
        V1["validator-1 (QBFT Signer)"]
        V2["validator-2 (QBFT Signer)"]
        V3["validator-3 (QBFT Signer)"]
        V4["validator-4 (QBFT Signer)"]
        EIP["EIP-3076 Hardware Monotonic High-Water Mark DB"]
    end

    ExtPeer <-->|"Static Enode Allowlist"| S1 & S2
    S1 & S2 <-->|"Internal RLPx Mesh"| V1 & V2 & V3 & V4
    RPC -->|"Read-Only State Sync"| S1 & S2
    V1 & V2 & V3 & V4 -->|"Pre-Sign Watermark Check"| EIP
```

### Key Infrastructure & Code Components

1. **`docker-compose.yml`:** Defines three strictly isolated Docker networks (`sentry-dmz`, `client-net`, and `validator-net` with `internal: true`). Validators have `--rpc-http-enabled=false`, `--discovery-enabled=false`, and zero host port bindings.
2. **`genesis.json`:** Configures deterministic **QBFT** consensus (`chainId: 1337`, `blockperiodseconds: 2`, `epochlength: 30000`, `requesttimeoutseconds: 4`) with 4 initial institutional validator addresses encoded in `extraData`.
3. **`permissions_config.toml`:** Enforces node-level and account-level static allowlisting (`nodes-allowlist`) so unauthorized enode URIs are rejected at the TCP/RLPx handshake layer.
4. **`verify_cluster.py`:** Audits the container topology, genesis QBFT parameters, static P2P allowlists, and runs the **EIP-3076 Slashing Protection State Machine** against double-signing and rewind attacks.

---

## 3. Automated Verification Test Suite (`4/4 Tests`)

| Test ID | Verification Stage | Threat Mitigated | Expected Security Outcome |
| :--- | :--- | :--- | :--- |
| **STAGE 1** | **Docker Network Microsegmentation Audit** | `TH-31.1`, `TH-31.2` | Confirms `validator-net` is `internal: true` and all 4 validators have HTTP/WS RPC and port forwarding disabled. |
| **STAGE 2** | **QBFT Genesis & Finality Audit** | Fork / Finality Delay | Confirms deterministic QBFT parameters (`blockperiodseconds: 2`) and 4 validator identities. |
| **STAGE 3** | **Zero-Trust P2P Permissions Audit** | `TH-32.1` (Rogue Enode) | Confirms `permissions_config.toml` enforces explicit `enode://` static peering across all 7 nodes. |
| **STAGE 4** | **EIP-3076 Monotonic Slashing Engine** | `TH-34.1` (HA Failover Double-Sign) | Blocks double-signing at height 105 and blocks stale failover rewind signing at height 102 (`FAIL-CLOSED`). |

---

## 4. How to Run

```bash
python3 labs/lab-03-besu-sentry-cluster/verify_cluster.py
```
