#!/usr/bin/env python3
"""
Lab 4 Invariant Verification Test Harness
Tests ERC-3643 Token Model across deterministic compliance gates and
executes 10,000 randomized state transitions to prove solvency and compliance invariants.
"""

import time
import random
from erc3643_model import (
    ClaimTopic,
    Claim,
    OnchainIdentity,
    IdentityRegistry,
    ModularComplianceEngine,
    ERC3643Token
)

def test_compliant_settlement():
    print("[TEST 1] Testing Legitimate Compliant Settlement between Verified Entities...")
    now = int(time.time())
    trusted_issuer = "0xTrustedKYCIssuer"
    registry = IdentityRegistry({trusted_issuer})
    compliance = ModularComplianceEngine()
    agent = "0xInstitutionalAgent"
    token = ERC3643Token("Institutional Bond Token", "IBOND", registry, compliance, agent)

    # Setup Alice and Bob with valid KYC claims
    alice_id = OnchainIdentity("AliceLegalEntity", country_code=840) # 840 = US
    alice_id.add_claim(Claim(ClaimTopic.KYC_AML, trusted_issuer, "sig_alice", valid_until=now + 86400))
    registry.register_identity("0xAlice", alice_id)

    bob_id = OnchainIdentity("BobLegalEntity", country_code=840)
    bob_id.add_claim(Claim(ClaimTopic.KYC_AML, trusted_issuer, "sig_bob", valid_until=now + 86400))
    registry.register_identity("0xBob", bob_id)

    # Mint to Alice
    assert token.mint("0xAlice", 100_000), "Mint to Alice failed!"
    assert token.balances["0xalice"] == 100_000

    # Transfer Alice -> Bob
    assert token.transfer("0xAlice", "0xBob", 25_000), "Compliant transfer Alice -> Bob failed!"
    assert token.balances["0xalice"] == 75_000
    assert token.balances["0xbob"] == 25_000
    print(" -> Compliant DvP Settlement: SUCCESS (Verified investors settled within compliance boundaries).")


def test_rejection_of_unverified_and_sanctioned():
    print("[TEST 2] Testing Rejection of Unverified, Untrusted-Issuer, and Sanctioned Entities...")
    now = int(time.time())
    trusted_issuer = "0xTrustedKYCIssuer"
    registry = IdentityRegistry({trusted_issuer})
    compliance = ModularComplianceEngine()
    agent = "0xInstitutionalAgent"
    token = ERC3643Token("Institutional Bond Token", "IBOND", registry, compliance, agent)

    # Alice (Verified)
    alice_id = OnchainIdentity("AliceLegalEntity", country_code=840)
    alice_id.add_claim(Claim(ClaimTopic.KYC_AML, trusted_issuer, "sig_alice", valid_until=now + 86400))
    registry.register_identity("0xAlice", alice_id)
    token.mint("0xAlice", 100_000)

    # 1. Unregistered Eve
    assert not token.transfer("0xAlice", "0xEveUnregistered", 10_000), "Transfer to unregistered entity succeeded!"

    # 2. Charlie with Rogue Issuer Claim
    charlie_id = OnchainIdentity("CharlieRogue", country_code=840)
    charlie_id.add_claim(Claim(ClaimTopic.KYC_AML, "0xRogueIssuerFake", "fake_sig", valid_until=now + 86400))
    registry.register_identity("0xCharlie", charlie_id)
    assert not token.transfer("0xAlice", "0xCharlie", 10_000), "Transfer to rogue issuer recipient succeeded!"

    # 3. Dave in Sanctioned Jurisdiction (999)
    dave_id = OnchainIdentity("DaveSanctioned", country_code=999)
    dave_id.add_claim(Claim(ClaimTopic.KYC_AML, trusted_issuer, "sig_dave", valid_until=now + 86400))
    registry.register_identity("0xDave", dave_id)
    assert not token.transfer("0xAlice", "0xDave", 10_000), "Transfer to sanctioned jurisdiction succeeded!"

    print(" -> Regulatory Gate: SUCCESS (Rejected unverified, forged-issuer, and sanctioned recipients).")


def test_dynamic_compliance_rules():
    print("[TEST 3] Testing Dynamic Compliance Rules (Velocity Cap & Max Holders)...")
    now = int(time.time())
    trusted_issuer = "0xTrustedKYCIssuer"
    registry = IdentityRegistry({trusted_issuer})
    # Max 2 investors in Country 250 (France), velocity cap 50,000
    compliance = ModularComplianceEngine(max_investors_per_country=2, velocity_cap_per_period=50_000)
    agent = "0xInstitutionalAgent"
    token = ERC3643Token("Institutional Bond Token", "IBOND", registry, compliance, agent)

    # Setup Alice with 100,000 tokens
    alice_id = OnchainIdentity("AliceBank", country_code=840)
    alice_id.add_claim(Claim(ClaimTopic.KYC_AML, trusted_issuer, "sig_a", valid_until=now + 86400))
    registry.register_identity("0xAlice", alice_id)
    token.mint("0xAlice", 100_000)

    # Setup French Investors F1, F2, F3
    for name, addr in [("F1", "0xF1"), ("F2", "0xF2"), ("F3", "0xF3")]:
        f_id = OnchainIdentity(name, country_code=250)
        f_id.add_claim(Claim(ClaimTopic.KYC_AML, trusted_issuer, f"sig_{name}", valid_until=now + 86400))
        registry.register_identity(addr, f_id)

    # Transfer 20,000 to F1 (OK: 1 holder in France, volume 20,000 <= 50,000)
    assert token.transfer("0xAlice", "0xF1", 20_000), "Transfer to F1 failed!"

    # Transfer 20,000 to F2 (OK: 2 holders in France, volume 40,000 <= 50,000)
    assert token.transfer("0xAlice", "0xF2", 20_000), "Transfer to F2 failed!"

    # Transfer 5,000 to F3 (FAIL: Exceeds max 2 investors in country 250!)
    assert not token.transfer("0xAlice", "0xF3", 5_000), "Transfer exceeding investor cap succeeded!"

    # Transfer 20,000 to F1 again (FAIL: 40,000 + 20,000 = 60,000 > velocity cap 50,000!)
    assert not token.transfer("0xAlice", "0xF1", 20_000), "Transfer exceeding velocity cap succeeded!"

    print(" -> Modular Compliance Engine: SUCCESS (Enforced rolling velocity and investor concentration limits).")


def test_judicial_recovery_and_key_loss():
    print("[TEST 4] Testing Judicial Asset Recovery (forcedTransfer) and Key Loss Reassignment...")
    now = int(time.time())
    trusted_issuer = "0xTrustedKYCIssuer"
    registry = IdentityRegistry({trusted_issuer})
    compliance = ModularComplianceEngine()
    agent = "0xInstitutionalAgent"
    token = ERC3643Token("Institutional Bond Token", "IBOND", registry, compliance, agent)

    # Setup Fraudster and Escrow
    fraud_id = OnchainIdentity("SanctionedEntity", country_code=840)
    fraud_id.add_claim(Claim(ClaimTopic.KYC_AML, trusted_issuer, "sig_fraud", valid_until=now + 86400))
    registry.register_identity("0xFraud", fraud_id)
    token.mint("0xFraud", 500_000)

    escrow_id = OnchainIdentity("CourtEscrow", country_code=840)
    escrow_id.add_claim(Claim(ClaimTopic.KYC_AML, trusted_issuer, "sig_escrow", valid_until=now + 86400))
    registry.register_identity("0xEscrow", escrow_id)

    # Unauthorized caller attempts forced_transfer
    assert not token.forced_transfer("0xRogueAttacker", "0xFraud", "0xRogueAttacker", 100_000)

    # Authorized Agent executes forced_transfer pursuant to court order
    assert token.forced_transfer(agent, "0xFraud", "0xEscrow", 500_000), "Agent forced transfer failed!"
    assert token.balances["0xfraud"] == 0
    assert token.balances["0xescrow"] == 500_000

    # Key Loss Recovery: Alice loses private key for 0xAliceOld
    alice_id = OnchainIdentity("AliceLegalEntity", country_code=840)
    alice_id.add_claim(Claim(ClaimTopic.KYC_AML, trusted_issuer, "sig_alice", valid_until=now + 86400))
    registry.register_identity("0xAliceOld", alice_id)
    token.mint("0xAliceOld", 250_000)

    # Agent executes recoveryAddress to 0xAliceNew
    assert token.recovery_address(agent, "0xAliceOld", "0xAliceNew"), "Key recovery failed!"
    assert token.balances["0xaliceold"] == 0
    assert token.balances["0xalicenew"] == 250_000
    assert registry.is_verified("0xAliceNew")
    assert not registry.is_verified("0xAliceOld")

    print(" -> Judicial Asset Recovery: SUCCESS (Governed forcedTransfer and key recovery executed).")


def test_invariant_fuzzing():
    print("[TEST 5] Fuzzing Solvency & Compliance Invariants across 10,000 Transactions...")
    random.seed(42)
    now = int(time.time())
    trusted_issuer = "0xTrustedKYCIssuer"
    registry = IdentityRegistry({trusted_issuer})
    compliance = ModularComplianceEngine(velocity_cap_per_period=10_000_000_000)
    agent = "0xInstitutionalAgent"
    token = ERC3643Token("Institutional Bond Token", "IBOND", registry, compliance, agent)

    # Setup 10 verified actors and 2 unverified actors
    actors = []
    for i in range(10):
        addr = f"0xUser_{i}"
        u_id = OnchainIdentity(f"Entity_{i}", country_code=840)
        u_id.add_claim(Claim(ClaimTopic.KYC_AML, trusted_issuer, f"sig_{i}", valid_until=now + 86400))
        registry.register_identity(addr, u_id)
        actors.append(addr)
        token.mint(addr, 100_000)

    unverified = ["0xUnverified_A", "0xUnverified_B"]

    all_addresses = actors + unverified

    # Execute 10,000 randomized state transitions
    for run in range(10_000):
        src = random.choice(all_addresses)
        dst = random.choice(all_addresses)
        amount = random.randint(1, 20_000)

        token.transfer(src, dst, amount)

        # Periodic Invariant Assertions every 1,000 runs
        if run % 1000 == 0:
            # INVARIANT 1: Solvency Conservation Rule (totalSupply == sum(balances))
            current_sum = sum(token.balances.values())
            assert token.total_supply == current_sum, (
                f"Solvency invariant broken at run {run}! "
                f"TotalSupply={token.total_supply}, Sum={current_sum}"
            )

            # INVARIANT 2: Compliance Invariant (Unverified actors must have zero balance)
            for u in unverified:
                assert token.balances.get(u.lower(), 0) == 0, (
                    f"Compliance invariant broken at run {run}! "
                    f"Unverified actor {u} holds balance: {token.balances.get(u.lower())}"
                )

    print(" -> Invariant Fuzzing: SUCCESS (Zero solvency drift, zero ghost minting across 10,000 runs).")


def main():
    print("======================================================================")
    print("RUNNING LAB 4: ERC-3643 PERMISSIONED TOKEN & INVARIANT VERIFICATION")
    print("======================================================================")
    test_compliant_settlement()
    test_rejection_of_unverified_and_sanctioned()
    test_dynamic_compliance_rules()
    test_judicial_recovery_and_key_loss()
    test_invariant_fuzzing()
    print("======================================================================")
    print("ALL LAB 4 VERIFICATION TESTS PASSED SUCCESSFULLY (5/5)")
    print("======================================================================")


if __name__ == "__main__":
    main()
