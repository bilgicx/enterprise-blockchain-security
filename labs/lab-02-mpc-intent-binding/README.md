# Lab 2: Cryptographic Intent Binding & MPC Signing Policy

## Objective
Demonstrate how to prevent Core Banking API compromise from tricking an institutional MPC cluster into signing unauthorized transactions by implementing end-to-end cryptographic intent binding (WebAuthn / FIDO2 dual-operator signing before payload submission to the threshold cluster).

## Architecture
- **Mock Core Banking API:** Issues payment requests.
- **Intent Binding Gate:** Validates client-side cryptographic signatures against an authorized signatory registry.
- **MPC Policy Engine:** Enforces velocity, whitelist, and threshold quorum rules before generating key-share signature fragments.
