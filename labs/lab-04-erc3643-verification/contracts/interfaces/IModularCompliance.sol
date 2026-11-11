// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/**
 * @title IModularCompliance Interface
 * @notice Pluggable compliance module evaluating multi-variable regulatory constraints:
 * investor concentration limits, rolling 24h velocity caps, and jurisdictional rules.
 */
interface IModularCompliance {
    event ModuleAdded(address indexed module);
    event ModuleRemoved(address indexed module);

    function canTransfer(address from, address to, uint256 amount) external view returns (bool);
    function transferred(address from, address to, uint256 amount) external;
    function created(address to, uint256 amount) external;
    function destroyed(address from, uint256 amount) external;
}
