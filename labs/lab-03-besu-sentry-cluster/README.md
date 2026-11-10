# Lab 3: Hyperledger Besu Sentry Cluster & Slashing Protection Engine

## Objective
Deploy and verify an institutional-grade containerized 4-node private Hyperledger Besu QBFT network that isolates consensus validators behind dual-homed Sentry nodes, enforcing static P2P permissions and EIP-3076 monotonic slashing protection.

## Architecture

```text
                               +-----------------------------+
                               |     Consortium Transit      |
                               +--------------+--------------+
                                              |
                     +------------------------+------------------------+
                     |                                                 |
            +--------v--------+                               +--------v--------+
            |    sentry-1     |                               |    sentry-2     |
            | (DMZ: 30303/tcp)|                               | (DMZ: 30304/tcp)|
            +--------+--------+                               +--------+--------+
                     |                                                 |
=====================|=================================================|=====================
[validator-net: internal=true] (Zero Public Ingress / Isolated RFC1918 Microsegment)
                     |                                                 |
         +-----------+-----------+-------------------------+-----------+-----------+
         |                       |                         |                       |
+--------v--------+     +--------v--------+       +--------v--------+     +--------v--------+
|   validator-1   |     |   validator-2   |       |   validator-3   |     |   validator-4   |
| (QBFT Consensus)|     | (QBFT Consensus)|       | (QBFT Consensus)|     | (QBFT Consensus)|
+-----------------+     +-----------------+       +-----------------+     +-----------------+
```

- **Validators (4 Nodes):** Placed in an isolated Docker network (`validator-net`) configured with `internal: true`. Zero port forwarding, zero direct WAN routing, and local JSON-RPC interfaces disabled.
- **Sentry Nodes (2 Nodes):** Dual-homed on `sentry-dmz` and `validator-net`, mediating all P2P block and message propagation. Dynamic peer discovery is strictly disabled (`--discovery-enabled=false`).
- **RPC Gateway (1 Node):** Dedicated read-only RPC endpoint situated in `client-net` and `sentry-dmz` with filtered JSON-RPC APIs (`ETH,NET,WEB3`).
- **Slashing Protection:** Monotonic block height engine strictly adhering to **EIP-3076**, refusing double-signing and historical re-signing during failovers.

## Lab Files
- `docker-compose.yml`: Multi-network microsegmentation specification for 4 validators, 2 sentries, and 1 RPC gateway.
- `genesis.json`: Deterministic QBFT consensus configuration (ChainID: 1337, Block period: 2 seconds, 4 initial validators).
- `permissions_config.toml`: Static P2P permissions whitelist configuration.
- `verify_cluster.py`: Executable verification test harness testing network topology, QBFT consensus parameters, permissions whitelist, and EIP-3076 monotonic slashing invariants.

## Verification
Execute the automated test harness:
```bash
python3 verify_cluster.py
```

All 4 test stages must pass with `SUCCESS`.
