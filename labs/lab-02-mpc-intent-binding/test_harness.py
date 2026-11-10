"""
Lab 2 Executable Verification Test Suite:
Demonstrates Cryptographic Intent Binding, Policy Engine enforcement, and MPC threshold signing.
"""

import sys
import time
from intent_binding import SettlementIntent, FIDO2HardwareToken
from policy_engine import PolicyEngine, PolicyViolation
from mock_mpc_signer import MockMPCCluster, UnauthorizedSigningRequest


def run_tests():
    print("=" * 70)
    print("RUNNING LAB 2: CRYPTOGRAPHIC INTENT BINDING & POLICY ENGINE TEST SUITE")
    print("=" * 70)

    # Setup Infrastructure
    policy_engine = PolicyEngine(hourly_velocity_limit=5_000_000)
    mpc_cluster = MockMPCCluster(threshold=2, total_parties=3)

    # Register Authorized Officers and Whitelisted Addresses
    officer_alice = FIDO2HardwareToken("OFFICER_ALICE_ING")
    policy_engine.register_operator("OFFICER_ALICE_ING", officer_alice.public_key)

    whitelisted_partner_bank = "0x742d35Cc6634C0532925a3b844Bc454e4438f44e"
    policy_engine.add_whitelist_address(whitelisted_partner_bank, immediate_for_test=True)

    attacker_address = "0xDeadBeefDeadBeefDeadBeefDeadBeefDeadBeef"

    # -------------------------------------------------------------
    # TEST 1: Legitimate Intent-Bound Settlement (Happy Path)
    # -------------------------------------------------------------
    print("\n[TEST 1] Legitimate Settlement with Valid FIDO2 Intent Signature...")
    intent_1 = SettlementIntent(
        operator_id="OFFICER_ALICE_ING",
        destination=whitelisted_partner_bank,
        amount=1_500_000,
        asset_id="EUR-TOKEN",
        nonce=1001,
        expiration_timestamp=int(time.time()) + 600,
        chain_id=1
    )
    sig_1 = officer_alice.sign_intent(intent_1)
    
    # Policy Evaluation
    ticket_1 = policy_engine.evaluate_settlement(intent_1, sig_1)
    print(f" -> Policy Engine Evaluation: SUCCESS (Ticket: {ticket_1[:32]}...)")
    
    # MPC Signing
    on_chain_tx_sig = mpc_cluster.request_threshold_signature(intent_1, ticket_1)
    is_valid = mpc_cluster.verify_on_chain_signature(intent_1, on_chain_tx_sig)
    assert is_valid, "Final on-chain signature must be valid"
    print(f" -> MPC Threshold Cluster Signed: SUCCESS (64-byte Sig: {on_chain_tx_sig.hex()[:24]}...)")
    print(" >>> TEST 1 PASSED: Legitimate transaction successfully authorized and signed.")

    # -------------------------------------------------------------
    # TEST 2: Attack Scenario - Intermediate API Server Alters Recipient
    # -------------------------------------------------------------
    print("\n[TEST 2] Attack Simulation: Compromised Core Banking Server Alters Recipient...")
    # Officer Alice originally signed for whitelisted_partner_bank
    intent_legit = SettlementIntent(
        operator_id="OFFICER_ALICE_ING",
        destination=whitelisted_partner_bank,
        amount=2_000_000,
        asset_id="EUR-TOKEN",
        nonce=1002,
        expiration_timestamp=int(time.time()) + 600,
        chain_id=1
    )
    alice_signature = officer_alice.sign_intent(intent_legit)

    # In-Flight Tampering: Compromised server rewrites destination to attacker's wallet
    tampered_intent = SettlementIntent(
        operator_id="OFFICER_ALICE_ING",
        destination=attacker_address,  # TAMPERED
        amount=2_000_000,
        asset_id="EUR-TOKEN",
        nonce=1002,
        expiration_timestamp=int(time.time()) + 600,
        chain_id=1
    )

    try:
        policy_engine.evaluate_settlement(tampered_intent, alice_signature)
        print(" [!] CRITICAL SECURITY FAILURE: Tampered transaction was accepted!")
        sys.exit(1)
    except PolicyViolation as e:
        print(f" -> Policy Engine Catch: SUCCESS! Blocked with reason: {e}")
        print(" >>> TEST 2 PASSED: Cryptographic Intent Binding prevented API payload manipulation.")

    # -------------------------------------------------------------
    # TEST 3: Attack Scenario - Velocity Limit Exceeded
    # -------------------------------------------------------------
    print("\n[TEST 3] Attack Simulation: Transaction Exceeding Rolling Velocity Limit...")
    intent_oversized = SettlementIntent(
        operator_id="OFFICER_ALICE_ING",
        destination=whitelisted_partner_bank,
        amount=4_000_000,  # 1.5M + 4.0M = 5.5M > 5.0M limit
        asset_id="EUR-TOKEN",
        nonce=1003,
        expiration_timestamp=int(time.time()) + 600,
        chain_id=1
    )
    sig_oversized = officer_alice.sign_intent(intent_oversized)

    try:
        policy_engine.evaluate_settlement(intent_oversized, sig_oversized)
        print(" [!] CRITICAL SECURITY FAILURE: Velocity limit was bypassed!")
        sys.exit(1)
    except PolicyViolation as e:
        print(f" -> Policy Engine Catch: SUCCESS! Blocked with reason: {e}")
        print(" >>> TEST 3 PASSED: Velocity limit strictly enforced.")

    # -------------------------------------------------------------
    # TEST 4: Attack Scenario - Bypass Attempt Directly to MPC Cluster
    # -------------------------------------------------------------
    print("\n[TEST 4] Attack Simulation: Direct-to-MPC Signing Bypass without Policy Ticket...")
    intent_bypass = SettlementIntent(
        operator_id="ATTACKER",
        destination=attacker_address,
        amount=100_000,
        asset_id="EUR-TOKEN",
        nonce=9999,
        expiration_timestamp=int(time.time()) + 600,
        chain_id=1
    )
    fake_ticket = "FAKE_TICKET_ATTEMPT"
    try:
        mpc_cluster.request_threshold_signature(intent_bypass, fake_ticket)
        print(" [!] CRITICAL SECURITY FAILURE: MPC signed without valid Policy Ticket!")
        sys.exit(1)
    except UnauthorizedSigningRequest as e:
        print(f" -> MPC Cluster Catch: SUCCESS! Blocked with reason: {e}")
        print(" >>> TEST 4 PASSED: Tier 0 MPC cluster strictly refuses direct unauthenticated signing.")

    print("\n" + "=" * 70)
    print("ALL LAB 2 VERIFICATION TESTS PASSED SUCCESSFULLY (4/4)")
    print("=" * 70)


if __name__ == "__main__":
    run_tests()
