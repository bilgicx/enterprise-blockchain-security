// Certora Verification Language (CVL) Specification for InstitutionalERC3643
// Mathematical Proof of Solvency Conservation and Regulatory Invariants

methods {
    function totalSupply() external returns (uint256) envfree;
    function balanceOf(address) external returns (uint256) envfree;
    function isFrozen(address) external returns (bool) envfree;
    function canTransfer(address, address, uint256) external returns (bool);
    function transfer(address, uint256) external returns (bool);
    function forcedTransfer(address, address, uint256) external returns (bool);
    function recoveryAddress(address, address) external returns (bool);
}

// INVARIANT 1: Solvency Conservation Theorem
// Total supply must equal the sum of all individual account balances across all possible execution paths.
ghost mathint sum_of_balances {
    init_state axiom sum_of_balances == 0;
}

hook Sstore _balances[KEY address a] uint256 new_balance (uint256 old_balance) STORAGE {
    sum_of_balances = sum_of_balances + new_balance - old_balance;
}

invariant solvency_conservation()
    to_mathint(totalSupply()) == sum_of_balances
    {
        preserved {
            require to_mathint(totalSupply()) == sum_of_balances;
        }
    }

// RULE 2: Transfer Never Mints or Burns
// A standard peer-to-peer transfer must never alter the total supply of the asset.
rule transfer_preserves_total_supply(address to, uint256 amount) {
    env e;
    uint256 supply_before = totalSupply();

    transfer(e, to, amount);

    uint256 supply_after = totalSupply();
    assert supply_before == supply_after, "Solvency breach: transfer altered total supply!";
}

// RULE 3: Agent Supremacy on Forced Transfer
// Non-agent callers must unconditionally revert if attempting a judicial forcedTransfer.
rule non_agent_cannot_forced_transfer(address from, address to, uint256 amount) {
    env e;
    require e.msg.sender != currentContract.agent;
    require e.msg.sender != currentContract.owner;

    forcedTransfer@withrevert(e, from, to, amount);
    assert lastReverted, "Access control breach: unauthorized entity executed forcedTransfer!";
}
