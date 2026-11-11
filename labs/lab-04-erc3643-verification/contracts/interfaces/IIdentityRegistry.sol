// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/**
 * @title IIdentityRegistry Interface
 * @notice Maintains mapping between investor wallet addresses and ONCHAINID contracts,
 * verifying cryptographic claims issued by trusted KYC/AML authorities.
 */
interface IIdentityRegistry {
    event IdentityRegistered(address indexed investorAddress, address indexed identityContract);
    event IdentityRemoved(address indexed investorAddress, address indexed identityContract);
    event CountryUpdated(address indexed investorAddress, uint16 indexed country);

    function isVerified(address userAddress) external view returns (bool);
    function identity(address userAddress) external view returns (address);
    function investorCountry(address userAddress) external view returns (uint16);
    function registerIdentity(address userAddress, address identityContract, uint16 country) external;
    function deleteIdentity(address userAddress) external;
    function updateCountry(address userAddress, uint16 country) external;
}
