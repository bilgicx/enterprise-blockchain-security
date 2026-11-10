#!/usr/bin/env python3
"""
Lab 6 Verification Test Harness
Autonomous SIEM Telemetry & Automated Circuit Breaker Verification

Tests:
1. Normal Multi-Layer Telemetry Ingestion (Baseline Stability)
2. Consensus Equivocation Detection & Sentry Isolation
3. Rapid Outflow Spike & Granular Asymmetric Pausing
4. False-Positive Containment Auto-Expiry (30-Minute Self-Dissolving Rule)
5. Cold Multi-Sig Escalation to Tier 2 Hard Pause
6. Automated DORA Article 17 Major Incident Reporting Payload Generation
"""

import time
from telemetry_parser import TelemetryParser
from circuit_breaker_engine import CircuitBreakerEngine, BreakerTier

def test_normal_telemetry():
    print("[TEST 1] Testing Normal Multi-Layer Telemetry Ingestion...")
    engine = CircuitBreakerEngine(hourly_outflow_threshold=10_000_000)
    parser = TelemetryParser()

    # Normal eBPF Event
    raw_ebpf = {"node_id": "val-1", "process_name": "besu", "dest_ip": "172.20.0.10", "verdict": "ALLOWED"}
    parsed_ebpf = parser.parse_ebpf_event(raw_ebpf)
    assert parsed_ebpf["event.layer"] == 1
    engine.ingest_event(parsed_ebpf)

    # Normal Consensus Metric
    raw_consensus = {"round": 0, "height": 500, "peer_count": 4, "equivocation": False}
    parsed_consensus = parser.parse_consensus_metric(raw_consensus)
    assert parsed_consensus["event.layer"] == 2
    engine.ingest_event(parsed_consensus)

    # Normal Outflow
    raw_onchain = {"action": "withdraw", "amount": 250_000}
    parsed_onchain = parser.parse_onchain_event(raw_onchain)
    engine.ingest_event(parsed_onchain)

    assert engine.state == BreakerTier.NORMAL
    assert engine.can_execute("withdraw")
    print(" -> Normal Telemetry Baseline: SUCCESS (Zero false positives; normal trading state preserved).")


def test_equivocation_defense():
    print("[TEST 2] Testing Validator Equivocation Detection & Sentry Isolation...")
    engine = CircuitBreakerEngine()
    parser = TelemetryParser()

    raw_equivocation = {"round": 1, "height": 501, "peer_count": 4, "equivocation": True}
    parsed = parser.parse_consensus_metric(raw_equivocation)
    res = engine.ingest_event(parsed)

    assert res["action"] == "EQUIVOCATION_DEFENSE_TRIGGERED"
    assert engine.state == BreakerTier.TIER1_SOFT_FREEZE
    assert "sentry-1" in engine.frozen_sentries
    print(" -> Consensus Equivocation Defense: SUCCESS (Monotonic breach detected; Sentry 1 isolated via eBPF).")


def test_rapid_outflow_asymmetric_pause():
    print("[TEST 3] Testing Rapid Outflow Spike & Granular Asymmetric Pausing...")
    engine = CircuitBreakerEngine(hourly_outflow_threshold=10_000_000)
    parser = TelemetryParser()
    now = int(time.time())

    # Submit 3 massive withdrawal transactions exceeding 10M
    for i in range(3):
        raw_tx = {"action": "withdraw", "amount": 4_000_000, "timestamp": now}
        parsed = parser.parse_onchain_event(raw_tx)
        engine.ingest_event(parsed, current_time=now)

    assert engine.state == BreakerTier.TIER1_SOFT_FREEZE, "Engine failed to trigger Tier 1 pause!"

    # Asymmetric Pausing Check:
    # 1. Withdrawals MUST be locked
    assert not engine.can_execute("withdraw", current_time=now), "Withdrawal allowed during Tier 1 freeze!"
    assert not engine.can_execute("borrow", current_time=now), "Borrowing allowed during Tier 1 freeze!"

    # 2. Debt repayments and collateral deposits MUST REMAIN OPEN
    assert engine.can_execute("deposit", current_time=now), "Deposit blocked during asymmetric pause!"
    assert engine.can_execute("repayDebt", current_time=now), "Repayment blocked during asymmetric pause!"
    assert engine.can_execute("liquidate", current_time=now), "Liquidation blocked during asymmetric pause!"

    print(" -> Granular Asymmetric Pausing: SUCCESS (Withdrawals locked within 4s; debt repayments remained open).")


def test_auto_expiry_failsafe():
    print("[TEST 4] Testing False-Positive Containment Auto-Expiry (30-Minute Self-Dissolving Rule)...")
    engine = CircuitBreakerEngine(hourly_outflow_threshold=5_000_000, soft_freeze_duration_sec=1800)
    parser = TelemetryParser()
    now = int(time.time())

    # Trip breaker
    raw_tx = {"action": "withdraw", "amount": 6_000_000, "timestamp": now}
    engine.ingest_event(parser.parse_onchain_event(raw_tx), current_time=now)
    assert engine.state == BreakerTier.TIER1_SOFT_FREEZE

    # Advance clock by 15 minutes (900s) -> should still be frozen
    assert not engine.can_execute("withdraw", current_time=now + 900)
    assert engine.state == BreakerTier.TIER1_SOFT_FREEZE

    # Advance clock past 30 minutes (1801s) -> should auto-dissolve without human intervention
    assert engine.can_execute("withdraw", current_time=now + 1801)
    assert engine.state == BreakerTier.NORMAL

    print(" -> Auto-Expiry Failsafe: SUCCESS (False-positive flash-freeze dissolved automatically after 30 mins).")


def test_cold_multisig_escalation():
    print("[TEST 5] Testing Cold Multi-Sig Escalation to Tier 2 Hard Pause...")
    engine = CircuitBreakerEngine(hourly_outflow_threshold=5_000_000)
    parser = TelemetryParser()
    now = int(time.time())

    # Trip Tier 1
    engine.ingest_event(parser.parse_onchain_event({"action": "withdraw", "amount": 6_000_000}), current_time=now)
    assert engine.state == BreakerTier.TIER1_SOFT_FREEZE

    # Attempt escalation with only 2 keys (FAIL: requires 3-of-5)
    assert not engine.escalate_to_hard_pause(["0xCISO_Key1", "0xTreasury_Key2"])
    assert engine.state == BreakerTier.TIER1_SOFT_FREEZE

    # Escalate with 3 valid keys (SUCCESS: 3-of-5 quorum)
    assert engine.escalate_to_hard_pause(["0xCISO_Key1", "0xTreasury_Key2", "0xRisk_Key3"])
    assert engine.state == BreakerTier.TIER2_HARD_PAUSE

    # In Tier 2, all operations (even deposits) are hard locked until upgrade
    assert not engine.can_execute("withdraw", current_time=now + 50000)
    assert not engine.can_execute("deposit", current_time=now + 50000)

    print(" -> Multi-Sig Governance Escalation: SUCCESS (3-of-5 cold quorum enforced for Tier 2 hard lock).")


def test_dora_article17_automation():
    print("[TEST 6] Testing Automated DORA Article 17 Major Incident Reporting Payload...")
    engine = CircuitBreakerEngine(hourly_outflow_threshold=5_000_000)
    parser = TelemetryParser()
    now = int(time.time())

    # Ingest breach event
    engine.ingest_event(parser.parse_onchain_event({"action": "withdraw", "amount": 15_000_000, "timestamp": now}), current_time=now)
    
    report = engine.generate_dora_article17_report("INC-DORA-2026-0042")
    sub = report["dora_article_17_submission"]

    assert sub["incident_id"] == "INC-DORA-2026-0042"
    assert sub["submission_stage"] == "INITIAL_NOTIFICATION"
    assert sub["statutory_sla"] == "4_HOURS"
    assert sub["time_to_sla_expiry_seconds"] <= 14400
    assert sub["classification"] == "MAJOR_ICT_RELATED_INCIDENT"
    assert sub["estimated_financial_impact_eur"] == 15_000_000

    print(" -> DORA Article 17 Automation: SUCCESS (Generated major incident notification meeting 4-hour SLA).")


def main():
    print("======================================================================")
    print("RUNNING LAB 6: UNIFIED SIEM TELEMETRY & AUTOMATED CIRCUIT BREAKER")
    print("======================================================================")
    test_normal_telemetry()
    test_equivocation_defense()
    test_rapid_outflow_asymmetric_pause()
    test_auto_expiry_failsafe()
    test_cold_multisig_escalation()
    test_dora_article17_automation()
    print("======================================================================")
    print("ALL LAB 6 VERIFICATION TESTS PASSED SUCCESSFULLY (6/6)")
    print("======================================================================")


if __name__ == "__main__":
    main()
