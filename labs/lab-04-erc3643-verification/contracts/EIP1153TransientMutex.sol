// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/**
 * @title EIP1153TransientMutex
 * @notice Ultra-low-gas cross-function and read-only reentrancy guard utilizing
 * EVM Cancun transient storage opcodes (tstore / tload).
 * Cost: ~100 gas vs ~5,000 gas for conventional sstore mutexes.
 */
abstract contract EIP1153TransientMutex {
    // Custom error: ReentrancyGuardReentrantCall()
    error ReentrancyGuardReentrantCall();

    // bytes32(uint256(keccak256("institutional.security.transient.mutex")) - 1)
    bytes32 private constant MUTEX_SLOT = 0x8a92e105e1a7b055964893798cf0c6f582761895a9757657155601c4485786f1;

    modifier nonReentrant() {
        assembly {
            if tload(MUTEX_SLOT) {
                // Store selector for ReentrancyGuardReentrantCall()
                mstore(0x00, 0x3ee5aeb5)
                revert(0x1c, 0x04)
            }
            tstore(MUTEX_SLOT, 1)
        }
        _;
        assembly {
            tstore(MUTEX_SLOT, 0)
        }
    }
}
