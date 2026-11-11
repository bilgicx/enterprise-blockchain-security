// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "forge-std/Test.sol";
import "../InstitutionalERC3643.sol";

contract MockIdentityRegistry is IIdentityRegistry {
    mapping(address => bool) public verifiedWallets;
    mapping(address => address) public walletToIdentity;
    mapping(address => uint16) public walletCountry;

    function isVerified(address user) external view override returns (bool) {
        return verifiedWallets[user];
    }
    function identity(address user) external view override returns (address) {
        return walletToIdentity[user];
    }
    function investorCountry(address user) external view override returns (uint16) {
        return walletCountry[user];
    }
    function registerIdentity(address user, address idContract, uint16 country) external override {
        verifiedWallets[user] = true;
        walletToIdentity[user] = idContract;
        walletCountry[user] = country;
    }
    function deleteIdentity(address user) external override {
        verifiedWallets[user] = false;
    }
    function updateCountry(address user, uint16 country) external override {
        walletCountry[user] = country;
    }
}

contract MockCompliance is IModularCompliance {
    function canTransfer(address, address, uint256) external pure override returns (bool) { return true; }
    function transferred(address, address, uint256) external override {}
    function created(address, uint256) external override {}
    function destroyed(address, uint256) external override {}
}

contract BondTokenInvariantTest is Test {
    InstitutionalERC3643 public token;
    MockIdentityRegistry public registry;
    MockCompliance public compliance;

    address public agent = address(0xAA);
    address[] public actors;

    function setUp() public {
        registry = new MockIdentityRegistry();
        compliance = new MockCompliance();
        token = new InstitutionalERC3643(
            "Institutional Commercial Paper",
            "ICER",
            address(registry),
            address(compliance),
            agent
        );

        // Register 5 KYC-verified institutional actors
        for (uint160 i = 1; i <= 5; i++) {
            address a = address(i);
            registry.registerIdentity(a, address(0x100 + i), 840);
            actors.push(a);
            vm.prank(agent);
            token.mint(a, 1_000_000e18);
        }
    }

    // INVARIANT 1: Solvency Conservation Rule across Fuzzed State Sequences
    function invariant_solvency_conservation() public view {
        uint256 sumOfBalances = 0;
        for (uint256 i = 0; i < actors.length; i++) {
            sumOfBalances += token.balanceOf(actors[i]);
        }
        assertEq(token.totalSupply(), sumOfBalances, "Solvency breach: TotalSupply diverged from sum of balances!");
    }

    // INVARIANT 2: Unverified Wallets Must Never Hold Assets
    function invariant_unverified_balance_is_zero() public view {
        address unverified = address(0xDEAD);
        assertEq(token.balanceOf(unverified), 0, "Compliance breach: Unverified address holds non-zero balance!");
    }
}
