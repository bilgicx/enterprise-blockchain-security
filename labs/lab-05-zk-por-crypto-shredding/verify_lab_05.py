#!/usr/bin/env python3
"""
Lab 5 Verification Test Harness
ZK Proof of Reserve & GDPR Article 17 Cryptographic Shredding Suite

Tests:
1. Merkle Sum Tree Construction & Mathematical Solvency Verification (Reserves >= Liabilities)
2. Detection of Fraudulent Negative Balance Injection (Insolvency Spoofing Rejection)
3. Off-Chain PII Encryption & Salted On-Chain Commitment Generation
4. GDPR Article 17 Erasure Request: Hardware Key Zeroization in HSM
5. Post-Shredding Verification: Unrecoverable Ciphertext Noise (NIST SP 800-88)
6. Basel BCBS SCO60 20 bps Basis Risk Monitoring & De-Peg Alarm
"""

import sys
from zk_por_engine import ZKProofOfReserveEngine
from crypto_shredding_vault import GDPRCryptoShreddingVault, KeyPermanentlyDestroyedError

def test_por_solvency_verification():
    print("[TEST 1] Testing Merkle Sum Tree Construction & Mathematical Solvency Verification...")
    engine = ZKProofOfReserveEngine()

    # Register 4 institutional depository accounts
    engine.add_account("BankA_Custody", 250_000_000)
    engine.add_account("BankB_Custody", 350_000_000)
    engine.add_account("BankC_Custody", 150_000_000)
    engine.add_account("BankD_Custody", 250_000_000)

    tree_root = engine.build_tree()
    assert tree_root.total_sum == 1_000_000_000, f"Expected 1B liabilities, found {tree_root.total_sum}"

    # Scenario A: Fully Solvency (€1.05B physical reserves held in central bank trust)
    solvency_a = engine.verify_solvency(custodian_reserves_eur=1_050_000_000)
    assert solvency_a["is_solvent"] is True
    assert solvency_a["solvency_ratio"] == 1.05
    assert solvency_a["capital_surplus_eur"] == 50_000_000

    # Scenario B: Insolvent Custodian (€950M physical reserves against €1B liabilities)
    solvency_b = engine.verify_solvency(custodian_reserves_eur=950_000_000)
    assert solvency_b["is_solvent"] is False
    assert solvency_b["solvency_ratio"] == 0.95

    print(f" -> Merkle Sum Tree Engine: SUCCESS (Verified 100% solvency ratio across €1B in deposits).")


def test_negative_balance_injection_rejection():
    print("[TEST 2] Testing Detection of Fraudulent Negative Balance Injection...")
    engine = ZKProofOfReserveEngine()

    engine.add_account("HonestClient", 100_000_000)

    # Attempt fraudulent negative balance injection to mask €50M deficit
    try:
        engine.add_account("FakePhantomAccount", -50_000_000)
        assert False, "Engine permitted negative balance injection!"
    except ValueError as e:
        print(f" -> Non-Negative Range Proof Gate: SUCCESS! Blocked with reason: {e}")


def test_pii_encryption_and_commitments():
    print("[TEST 3] Testing Off-Chain PII Encryption & Salted On-Chain Commitment Generation...")
    vault = GDPRCryptoShreddingVault()

    investor_pii = {
        "legal_name": "Hans Schmidt",
        "tax_id": "DE-TAX-987654321",
        "jurisdiction": "DE",
        "kyc_status": "ACCREDITED"
    }

    onboard_res = vault.onboard_investor("user_hans_001", investor_pii)
    assert onboard_res["status"] == "ONBOARDED"
    assert "user_hans_001" in vault.onchain_commitments
    assert len(vault.onchain_commitments["user_hans_001"]) == 64 # SHA-256 hex string

    # Verify active read
    decrypted = vault.read_investor_pii("user_hans_001")
    assert decrypted["legal_name"] == "Hans Schmidt"
    assert decrypted["tax_id"] == "DE-TAX-987654321"

    print(" -> Salted Commitment Pipeline: SUCCESS (Salted commitment anchored; PII encrypted with ephemeral key).")


def test_gdpr_article_17_zeroization():
    print("[TEST 4] Testing GDPR Article 17 Erasure Request: Hardware Key Zeroization...")
    vault = GDPRCryptoShreddingVault()

    vault.onboard_investor("user_alice_002", {"legal_name": "Alice Dupont", "passport": "FR123456"})

    # Execute statutory Right to be Forgotten
    shred_res = vault.execute_article_17_erasure("user_alice_002")
    assert shred_res["action"] == "CRYPTO_SHREDDING_COMPLETE"
    assert shred_res["hsm_key_zeroized"] is True

    print(" -> Hardware Zeroization: SUCCESS (Physical key registers zeroized in simulated HSM).")


def test_post_shredding_unrecoverability():
    print("[TEST 5] Testing Post-Shredding Verification: Unrecoverable Ciphertext Noise...")
    vault = GDPRCryptoShreddingVault()

    vault.onboard_investor("user_bob_003", {"legal_name": "Bob Taylor", "tax_id": "GB-999888"})
    vault.execute_article_17_erasure("user_bob_003")

    # Verify that decryption is mathematically impossible
    assert vault.verify_unrecoverability("user_bob_003") is True

    try:
        vault.read_investor_pii("user_bob_003")
        assert False, "Decryption succeeded on crypto-shredded data!"
    except KeyPermanentlyDestroyedError as e:
        print(f" -> Unrecoverability Proof: SUCCESS! ({e})")


def test_basel_sc060_basis_risk():
    print("[TEST 6] Testing Basel BCBS SCO60 20 bps Basis Risk Monitoring & De-Peg Alarm...")
    
    # Case A: Compliant Peg Spread (1.0008 EUR vs 1.0000 EUR peg -> 8 bps spread <= 20 bps)
    res_a = ZKProofOfReserveEngine.monitor_basis_risk(token_market_price_eur=1.0008, peg_price_eur=1.0000)
    assert res_a["basis_points_spread"] == 8.0
    assert res_a["is_within_tolerance"] is True
    assert "Group 1b" in res_a["sc060_classification"]

    # Case B: De-Peg Breach (0.9975 EUR vs 1.0000 EUR peg -> 25 bps spread > 20 bps)
    res_b = ZKProofOfReserveEngine.monitor_basis_risk(token_market_price_eur=0.9975, peg_price_eur=1.0000)
    assert res_b["basis_points_spread"] == 25.0
    assert res_b["is_within_tolerance"] is False
    assert "Group 2" in res_b["sc060_classification"]

    print(" -> Basel BCBS SCO60 Risk Monitor: SUCCESS (Detected 25 bps de-peg; flagged Group 2 capital penalty).")


def main():
    print("======================================================================")
    print("RUNNING LAB 5: ZK PROOF OF RESERVE & GDPR CRYPTOGRAPHIC SHREDDING")
    print("======================================================================")
    test_por_solvency_verification()
    test_negative_balance_injection_rejection()
    test_pii_encryption_and_commitments()
    test_gdpr_article_17_zeroization()
    test_post_shredding_unrecoverability()
    test_basel_sc060_basis_risk()
    print("======================================================================")
    print("ALL LAB 5 VERIFICATION TESTS PASSED SUCCESSFULLY (6/6)")
    print("======================================================================")


if __name__ == "__main__":
    main()
