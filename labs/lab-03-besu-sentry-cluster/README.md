# Lab 3: 4-Node Besu Cluster with Sentry Node Isolation & mTLS

## Objective
Deploy a containerized 4-node private Hyperledger Besu QBFT network that isolates consensus validators behind a public-facing Sentry node layer, enforcing mTLS peer whitelisting and eBPF-based host inspection.

## Architecture
- **Validators (4 Nodes):** Placed in an isolated Docker network with no direct ingress from the public/DMZ layer.
- **Sentry Nodes (2 Nodes):** Reside in the DMZ network, mediating all P2P discovery and transaction forwarding.
- **RPC Endpoint:** Exposes rate-limited JSON-RPC with strict method filtering.
