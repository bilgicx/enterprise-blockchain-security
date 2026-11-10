# Lab 4: ERC-3643 Compliance Token Invariant Testing & Formal Verification

## Objective
Implement an institutional permissioned token (ERC-3643 / T-REX) with ONCHAINID identity claims, automated compliance checks, and formal verification specifications using Foundry fuzzing and Halmos symbolic execution.

## Verification Scope
- Invariant: Non-whitelisted or sanction-listed identities cannot receive or transfer tokens under any state transition.
- Invariant: `forcedTransfer` and `freeze` functions strictly adhere to multi-signatory timelock permissions.
- Symbolic proof of non-reentrancy and arithmetic safety.
