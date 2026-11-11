# Lab 4: ERC-3643 (T-REX) Permissioned Token Architecture, Formal Verification (Certora) & 10,000-Run Invariant Fuzzing

## 1. Executive Summary & Real-World Institutional Scenario

Regulated financial institutions issuing tokenized sovereign bonds, money market funds, or wholesale settlement tokens cannot use standard retail `ERC-20` contracts, which allow unrestricted transfers to sanctioned or unverified wallets. **ERC-3643 (T-REX)** solves this by enforcing on-chain identity registries (`ONCHAINID`) and modular compliance gates on every transfer, mint, and forced recovery. However, institutional token contracts face sophisticated smart contract threats:
- **Compliance Registry Bypass (`TH-41.1`):** An investor whose KYC/AML claim has expired or been revoked attempts to transfer tokens peer-to-peer or via a secondary DEX pool.
- **External Compliance Hook Gas Griefing (`TH-41.4`):** A maliciously crafted or bloated modular compliance contract consumes all transaction gas during `canTransfer()`, causing systemic Denial of Service across the settlement ledger.
- **Cross-Function Reentrancy (`TH-42.1`):** During complex multi-token settlement or forced recovery hooks, reentrant calls attempt to manipulate accounting balances before state updates finalize.
- **Forced Recovery Supply Inflation (`TH-41.2`):** When a custodian executes a regulatory `forcedTransfer` (court order or lost key recovery), a bug in balance accounting could inflate or deflate `totalSupply`, violating solvency invariants.

---

## 2. Step-by-Step Architectural Walkthrough

```mermaid
sequenceDiagram
    autonumber
    actor Investor as Institutional Investor
    participant Token as InstitutionalERC3643.sol (EIP-1153 Mutex)
    participant IDReg as IIdentityRegistry (ONCHAINID / KYC)
    participant Comp as IModularCompliance (50k Gas Sandbox)

    Investor->>Token: 1. Call transfer(to, amount)
    Token->>Token: 2. Acquire EIP-1153 Transient Storage Mutex (TSTORE / TLOAD)
    Token->>Token: 3. Check Sovereign PRIMA Jurisdiction Metadata != ""
    Token->>IDReg: 4. Verify isVerified(from) && isVerified(to) && !frozen
    Token->>Comp: 5. Staticcall canTransfer{gas: 50_000}(from, to, amount)
    alt Gas Exhausted (>50k) or Compliance / KYC Failed
        Comp-->>Token: Revert Transaction (Fail-Closed)
    else All Institutional Gates Passed
        Token->>Token: 6. Mutate Balances & Preserve Solvency Invariant (Sum == TotalSupply)
        Token->>Token: 7. Release EIP-1153 Transient Mutex
    end
```

### Key Code Components in This Lab

1. **`contracts/InstitutionalERC3643.sol` & `contracts/EIP1153TransientMutex.sol`:**
   - Production Solidity (`^0.8.24`) implementation featuring **EIP-1153 Transient Storage** (`tload` / `tstore` assembly opcodes) for gas-efficient cross-function reentrancy protection.
   - Enforces a strict **50,000 gas cap** (`COMPLIANCE_GAS_LIMIT`) on external compliance calls and embeds **Hague PRIMA** choice-of-law legal metadata.
2. **`certora/solvency.spec`:**
   - Formal verification specification in Certora Verification Language (CVL) mathematically proving `ghostSumOfBalances() == totalSupply()`, zero unverified transfers, and forced recovery conservation of supply.
3. **`test/BondTokenInvariant.t.sol` & `erc3643_model.py` / `test_invariants.py`:**
   - Foundry stateful invariant suite alongside a Python digital twin executing **10,000 randomized stateful fuzzing actions** across `mint`, `burn`, `transfer`, `forcedTransfer`, `freeze`, and `revoke_kyc`.

---

## 3. Automated Verification Test Suite (`5/5 Tests`)

| Test ID | Verification Test | Threat Mitigated | Expected Security Outcome |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_10000_stateful_fuzzing_invariants` | `TH-41.2` (Accounting Bug) | Executes 10,000 randomized state transitions; proves $\sum \text{balances} + \text{escrow} == \text{totalSupply}$ holds 100% of the time. |
| **TEST 2** | `test_kyc_revocation_blocks_transfer` | `TH-41.1` (KYC Bypass) | Immediately blocks transfer when sender or receiver KYC claim is revoked in `ONCHAINID` registry. |
| **TEST 3** | `test_compliance_hook_gas_sandboxing` | `TH-41.4` (Gas Griefing) | Caps external compliance check at 50,000 gas, reverting safely if a rogue hook exceeds the limit. |
| **TEST 4** | `test_eip1153_transient_mutex_reentrancy` | `TH-42.1` (Reentrancy) | Blocks reentrant state mutation attempts within the same transaction frame via `TSTORE`/`TLOAD` lock. |
| **TEST 5** | `test_prima_jurisdiction_metadata_enforcement` | Legal Nullity | Prevents token initialization or settlement if Hague PRIMA governing law metadata is missing. |

---

## 4. How to Run

```bash
python3 labs/lab-04-erc3643-verification/test_invariants.py
```
