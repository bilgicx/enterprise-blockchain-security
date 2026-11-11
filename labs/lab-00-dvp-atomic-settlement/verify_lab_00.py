#!/usr/bin/env python3
"""
Verification Suite for Lab 0: DvP Atomic Settlement, LSM Netting & Basel BCBS SCO60
Validates:
1. DvP Model 1 Gross-Gross Atomic Swap (Two-Phase Commit)
2. Timeout & Griefing Protection Auto-Refund (CPMI-IOSCO PFMI 8)
3. Multilateral Liquidity Saving Mechanism (LSM) Cycle-Detection Netting
4. RTGS Central Bank Trigger Callback & Desynchronization Rollback (PFMI 9)
5. Basel Committee BCBS SCO60 Capital Adequacy & Group 2 (1250%) Risk Weight Enforcement
"""

import sys
import time
import hmac
import hashlib
from dvp_engine import DvPEngine, SettlementStatus
from basel_capital_verifier import BaselBCBS60Verifier, AssetEvaluationInput


def test_dvp_model_1_atomic_settlement():
    print("  [TEST 1/5] DvP Model 1 Gross-Gross Atomic Settlement (2PC)...")
    engine = DvPEngine()
    engine.register_participant("BANK_A", initial_cash=0.0, initial_securities={"GOVT_BOND_2030": 100})
    engine.register_participant("BANK_B", initial_cash=10_000_000.0, initial_securities={"GOVT_BOND_2030": 0})

    inst = engine.submit_instruction(
        instruction_id="INST-001",
        seller="BANK_A",
        buyer="BANK_B",
        security_id="GOVT_BOND_2030",
        quantity=50,
        cash_amount=5_000_000.0
    )

    success = engine.execute_model_1_atomic_settlement("INST-001")
    assert success is True, "Atomic settlement should succeed"
    assert inst.status == SettlementStatus.SETTLED, "Status must be SETTLED"
    assert inst.settlement_hash is not None, "Settlement hash must be generated"
    assert engine.accounts["BANK_A"].securities["GOVT_BOND_2030"] == 50, "Bank A securities must be decremented"
    assert engine.accounts["BANK_A"].cash == 5_000_000.0, "Bank A cash must be credited"
    assert engine.accounts["BANK_B"].securities["GOVT_BOND_2030"] == 50, "Bank B securities must be credited"
    assert engine.accounts["BANK_B"].cash == 5_000_000.0, "Bank B cash must be debited"
    print("   -> PASSED: Model 1 atomic swap executed simultaneously without leg desync.")


def test_dvp_model_1_timeout_refund():
    print("  [TEST 2/5] DvP Timeout & Griefing Protection (CPMI-IOSCO PFMI 8)...")
    engine = DvPEngine()
    engine.register_participant("BANK_A", initial_cash=0.0, initial_securities={"CORP_BOND_2027": 10})
    engine.register_participant("MALICIOUS_COUNTERPARTY", initial_cash=100.0, initial_securities={})

    t0 = 1000.0
    inst = engine.submit_instruction(
        instruction_id="INST-002",
        seller="BANK_A",
        buyer="MALICIOUS_COUNTERPARTY",
        security_id="CORP_BOND_2027",
        quantity=10,
        cash_amount=1_000_000.0,
        timeout_seconds=60.0
    )
    inst.created_at = t0

    # Counterparty cannot fund; settlement fails
    success = engine.execute_model_1_atomic_settlement("INST-002", current_time=t0 + 10.0)
    assert success is False, "Settlement must fail due to insufficient counterparty funds"

    # Fast forward past timeout
    refunded = engine.process_timeout_refund("INST-002", current_time=t0 + 65.0)
    assert refunded is True, "Instruction must be refunded after timeout expiry"
    assert inst.status == SettlementStatus.REFUNDED, "Status must be REFUNDED"
    print("   -> PASSED: Timed-out escrow automatically clawed back; liquidity griefing thwarted.")


def test_liquidity_saving_mechanism_netting():
    print("  [TEST 3/5] Multilateral Liquidity Saving Mechanism (LSM) Cycle Netting...")
    engine = DvPEngine()
    # 3 Banks in circular debt:
    # Bank A buys from Bank B for 10M
    # Bank B buys from Bank C for 10M
    # Bank C buys from Bank A for 10M
    # None of them have 10M cash! Gross settlement would be totally gridlocked.
    engine.register_participant("BANK_A", initial_cash=500_000.0, initial_securities={"BOND_A": 100})
    engine.register_participant("BANK_B", initial_cash=500_000.0, initial_securities={"BOND_B": 100})
    engine.register_participant("BANK_C", initial_cash=500_000.0, initial_securities={"BOND_C": 100})

    # Bank A -> Bank B
    engine.submit_instruction("LSM-1", seller="BANK_B", buyer="BANK_A", security_id="BOND_B", quantity=10, cash_amount=10_000_000.0)
    # Bank B -> Bank C
    engine.submit_instruction("LSM-2", seller="BANK_C", buyer="BANK_B", security_id="BOND_C", quantity=10, cash_amount=10_000_000.0)
    # Bank C -> Bank A
    engine.submit_instruction("LSM-3", seller="BANK_A", buyer="BANK_C", security_id="BOND_A", quantity=10, cash_amount=10_000_000.0)

    settled_cycle = engine.solve_liquidity_gridlock_lsm()
    assert len(settled_cycle) == 3, f"Expected 3 instructions netted, got {len(settled_cycle)}"
    for c_id in ["LSM-1", "LSM-2", "LSM-3"]:
        assert engine.instructions[c_id].status == SettlementStatus.SETTLED, f"{c_id} must be SETTLED"

    # Check securities delivered gross
    assert engine.accounts["BANK_A"].securities["BOND_B"] == 10
    assert engine.accounts["BANK_B"].securities["BOND_C"] == 10
    assert engine.accounts["BANK_C"].securities["BOND_A"] == 10
    print("   -> PASSED: Circular interbank gridlock resolved via multilateral netting.")


def test_rtgs_central_bank_trigger_and_rollback():
    print("  [TEST 4/5] RTGS Central Bank Trigger Callback & Rollback (PFMI 9)...")
    secret = b"central-bank-rtgs-secret-2026"
    engine = DvPEngine(rtgs_secret_key=secret)
    engine.register_participant("COMMERCIAL_BANK", initial_cash=0.0, initial_securities={"TREASURY_BILL": 100})
    engine.register_participant("CENTRAL_DEPOSITORY", initial_cash=50_000_000.0, initial_securities={})

    inst_id = "RTGS-001"
    inst = engine.submit_instruction(
        instruction_id=inst_id,
        seller="COMMERCIAL_BANK",
        buyer="CENTRAL_DEPOSITORY",
        security_id="TREASURY_BILL",
        quantity=50,
        cash_amount=50_000_000.0
    )

    # 1. Test invalid / tampered signature -> fails closed
    tampered_sig = "deadbeef" * 8
    success = engine.verify_rtgs_central_bank_callback(inst_id, "TARGET2-TX-998811", tampered_sig)
    assert success is False, "Tampered Central Bank signature must be rejected"
    assert inst.status == SettlementStatus.REJECTED, "Status must be REJECTED on invalid callback"

    # 2. Test authentic Central Bank HMAC signature
    msg = f"{inst_id}:TARGET2-TX-998811:50000000.0:EUR".encode()
    valid_sig = hmac.new(secret, msg, hashlib.sha256).hexdigest()
    success_valid = engine.verify_rtgs_central_bank_callback(inst_id, "TARGET2-TX-998811", valid_sig)
    assert success_valid is True, "Valid Central Bank trigger must be accepted"
    assert inst.status == SettlementStatus.SETTLED, "Status must transition to SETTLED"
    print("   -> PASSED: Cryptographic RTGS callback authenticated; desync prevented.")


def test_basel_bcbs60_capital_adequacy():
    print("  [TEST 5/5] Basel BCBS SCO60 Prudential Capital Assessment & Group 2 Penalty...")
    verifier = BaselBCBS60Verifier(basis_risk_threshold_bps=20.0)

    # Asset A: Tokenized German Sovereign Bond with legal finality & custody segregation
    bond_input = AssetEvaluationInput(
        asset_name="BundToken-2030",
        asset_type="TOKENIZED_BOND",
        has_legal_settlement_finality=True,
        has_bankruptcy_remote_custody=True,
        underlying_traditional_risk_weight=0.20,  # 20%
        market_price=100.02,
        peg_reference_price=100.00,
        exposure_amount_eur=10_000_000.0
    )
    res_bond = verifier.evaluate_asset(bond_input)
    assert res_bond.classification == "GROUP_1A", "Qualified bond must be Group 1a"
    assert res_bond.risk_weight == 0.20, "Group 1a inherits 20% traditional risk weight"
    assert res_bond.minimum_capital_requirement_eur == 160_000.0  # 10M * 0.20 * 0.08

    # Asset B: Tokenized bond failing legal settlement finality (e.g. uncertain jurisdiction)
    failed_finality_bond = AssetEvaluationInput(
        asset_name="NonFinal-Bond",
        asset_type="TOKENIZED_BOND",
        has_legal_settlement_finality=False,  # FAILS
        has_bankruptcy_remote_custody=True,
        underlying_traditional_risk_weight=0.20,
        market_price=100.0,
        peg_reference_price=100.0,
        exposure_amount_eur=10_000_000.0
    )
    res_failed = verifier.evaluate_asset(failed_finality_bond)
    assert res_failed.classification == "GROUP_2", "Lacking legal finality must trigger Group 2"
    assert res_failed.risk_weight == 12.50, "Group 2 triggers punitive 1250% risk weight"
    assert res_failed.minimum_capital_requirement_eur == 10_000_000.0  # 10M * 12.5 * 0.08 = 10M (100% capital deduction)

    # Asset C: Institutional Stablecoin with basis risk <= 20 bps
    stablecoin_input = AssetEvaluationInput(
        asset_name="BankEuro-Stablecoin",
        asset_type="STABLECOIN",
        has_legal_settlement_finality=True,
        has_bankruptcy_remote_custody=True,
        underlying_traditional_risk_weight=0.20,
        market_price=1.0015,  # 15 bps basis risk
        peg_reference_price=1.0000,
        exposure_amount_eur=5_000_000.0
    )
    res_stable = verifier.evaluate_asset(stablecoin_input)
    assert res_stable.classification == "GROUP_1B", "Stablecoin with 15 bps must be Group 1b"
    assert res_stable.basis_risk_bps == 15.0
    print("   -> PASSED: Basel BCBS SCO60 criteria enforced; 1250% Group 2 penalty applied correctly.")


def main():
    print("================================================================================")
    print("LAB 0: DELIVERY VERSUS PAYMENT (DvP) SETTLEMENT & BASEL BCBS SCO60 VERIFICATION")
    print("================================================================================")
    test_dvp_model_1_atomic_settlement()
    test_dvp_model_1_timeout_refund()
    test_liquidity_saving_mechanism_netting()
    test_rtgs_central_bank_trigger_and_rollback()
    test_basel_bcbs60_capital_adequacy()
    print("================================================================================")
    print("ALL 5/5 LAB 0 VERIFICATION TESTS PASSED SUCCESSFULLY")
    print("================================================================================")


if __name__ == "__main__":
    main()
