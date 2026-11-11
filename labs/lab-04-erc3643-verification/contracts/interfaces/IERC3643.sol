// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/**
 * @title IERC3643 (T-REX) Permissioned Security Token Interface
 * @notice Standard interface for regulated digital assets requiring decentralized
 * identity verification (ONCHAINID) and modular compliance.
 */
interface IERC3643 {
    // --- Events ---
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event ForcedTransfer(address indexed from, address indexed to, uint256 value, address indexed agent);
    event AddressFrozen(address indexed target, bool isFrozen, address indexed agent);
    event AddressRecovered(address indexed lostWallet, address indexed newWallet, address indexed agent);
    event Paused(address indexed agent);
    event Unpaused(address indexed agent);

    // --- Core ERC-20 Compatibility ---
    function name() external view returns (string memory);
    function symbol() external view returns (string memory);
    function decimals() external view returns (uint8);
    function totalSupply() external view returns (uint256);
    function balanceOf(address account) external view returns (uint256);
    function transfer(address to, uint256 amount) external returns (bool);
    function allowance(address owner, address spender) external view returns (uint256);
    function approve(address spender, uint256 amount) external returns (bool);
    function transferFrom(address from, address to, uint256 amount) external returns (bool);

    // --- Institutional Regulatory Hooks ---
    function canTransfer(address from, address to, uint256 amount) external view returns (bool);
    function forcedTransfer(address from, address to, uint256 amount) external returns (bool);
    function freezeAddress(address target) external returns (bool);
    function unfreezeAddress(address target) external returns (bool);
    function isFrozen(address account) external view returns (bool);
    function recoveryAddress(address lostWallet, address newWallet) external returns (bool);
    function pause() external;
    function unpause() external;
    function isPaused() external view returns (bool);
}
