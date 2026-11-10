#!/usr/bin/env python3
"""
Lab 6 Autonomous SIEM & Automated Circuit Breaker Engine
Correlates 4-layer telemetry, enforces granular asymmetric pausing,
manages two-tiered flash-freeze state transitions, and automates DORA Article 17 reporting.
"""

import time
import json
from typing import Dict, Any, List, Set, Optional

class BreakerTier:
    NORMAL = "NORMAL"
    TIER1_SOFT_FREEZE = "TIER1_SOFT_FREEZE"
    TIER2_HARD_PAUSE = "TIER2_HARD_PAUSE"

class CircuitBreakerEngine:
    def __init__(self, hourly_outflow_threshold: int = 10_000_000, soft_freeze_duration_sec: int = 1800):
        self.state = BreakerTier.NORMAL
        self.hourly_threshold = hourly_outflow_threshold
        self.soft_freeze_duration = soft_freeze_duration_sec
        self.freeze_timestamp: Optional[int] = None
        self.frozen_sentries: Set[str] = set()
        self.recent_outflows: List[Dict[str, Any]] = []
        self.cold_multisig_members: Set[str] = {
            "0xCISO_Key1", "0xTreasury_Key2", "0xRisk_Key3", "0xLegal_Key4", "0xSecOps_Key5"
        }
        self.active_incident: Optional[Dict[str, Any]] = None

    def ingest_event(self, event: Dict[str, Any], current_time: Optional[int] = None) -> Dict[str, Any]:
        """Ingests normalized ECS event and evaluates circuit breaker triggers."""
        if current_time is None:
            current_time = int(time.time())

        # Check self-dissolving auto-expiry if currently in Tier 1 soft freeze
        self._check_auto_expiry(current_time)

        category = event.get("event.category")

        # Layer 1 & 2: Consensus Equivocation Detection
        if category == "consensus_p2p" and event.get("consensus.equivocation_detected"):
            return self._trigger_equivocation_defense(event, current_time)

        # Layer 4: On-Chain Outflow Anomaly Detection
        if category == "onchain_event" and event.get("transaction.action") == "withdraw":
            amount = event.get("token.amount", 0)
            self.recent_outflows.append({"timestamp": current_time, "amount": amount})
            self._prune_outflow_window(current_time)

            rolling_total = sum(x["amount"] for x in self.recent_outflows)
            if rolling_total >= self.hourly_threshold and self.state == BreakerTier.NORMAL:
                return self._trigger_tier1_soft_freeze(rolling_total, current_time)

        return {"status": "INGESTED", "state": self.state}

    def _check_auto_expiry(self, current_time: int):
        if self.state == BreakerTier.TIER1_SOFT_FREEZE and self.freeze_timestamp:
            if current_time >= self.freeze_timestamp + self.soft_freeze_duration:
                self.state = BreakerTier.NORMAL
                self.freeze_timestamp = None
                self.frozen_sentries.clear()

    def _prune_outflow_window(self, current_time: int, window_sec: int = 3600):
        self.recent_outflows = [
            x for x in self.recent_outflows if current_time - x["timestamp"] <= window_sec
        ]

    def _trigger_equivocation_defense(self, event: Dict[str, Any], current_time: int) -> Dict[str, Any]:
        self.state = BreakerTier.TIER1_SOFT_FREEZE
        self.freeze_timestamp = current_time
        # Isolate Sentry 1
        self.frozen_sentries.add("sentry-1")
        self.active_incident = {
            "type": "CONSENSUS_EQUIVOCATION",
            "trigger_time": current_time,
            "details": f"Double sign detected at height {event.get('consensus.height')}"
        }
        return {
            "action": "EQUIVOCATION_DEFENSE_TRIGGERED",
            "state": self.state,
            "isolated_sentries": list(self.frozen_sentries),
            "freeze_duration": self.soft_freeze_duration
        }

    def _trigger_tier1_soft_freeze(self, cumulative_amount: int, current_time: int) -> Dict[str, Any]:
        self.state = BreakerTier.TIER1_SOFT_FREEZE
        self.freeze_timestamp = current_time
        self.active_incident = {
            "type": "RAPID_OUTFLOW_SPIKE",
            "trigger_time": current_time,
            "amount": cumulative_amount
        }
        return {
            "action": "TIER1_SOFT_FREEZE_ENGAGED",
            "state": self.state,
            "cumulative_outflow": cumulative_amount,
            "auto_expiry_sec": self.soft_freeze_duration
        }

    def can_execute(self, action_type: str, current_time: Optional[int] = None) -> bool:
        """Enforces Granular Asymmetric Pausing:
        During Tier 1: withdrawals locked; deposits and debt repayments allowed!
        During Tier 2: all transactions locked."""
        if current_time is None:
            current_time = int(time.time())
        self._check_auto_expiry(current_time)

        if self.state == BreakerTier.NORMAL:
            return True

        if self.state == BreakerTier.TIER1_SOFT_FREEZE:
            # Asymmetric Pausing Rule:
            if action_type in ["withdraw", "borrow", "crossChainDispatch"]:
                return False
            if action_type in ["deposit", "repayDebt", "liquidate"]:
                return True
            return False

        if self.state == BreakerTier.TIER2_HARD_PAUSE:
            return False

        return True

    def escalate_to_hard_pause(self, signatures: List[str]) -> bool:
        """Escalates Tier 1 soft freeze to Tier 2 hard lock; requires 3-of-5 cold multi-sig."""
        valid_sigs = [s for s in signatures if s in self.cold_multisig_members]
        if len(valid_sigs) >= 3:
            self.state = BreakerTier.TIER2_HARD_PAUSE
            self.freeze_timestamp = None # Permanent until code upgrade
            return True
        return False

    def generate_dora_article17_report(self, incident_id: str = "INC-2026-11-11-001") -> Dict[str, Any]:
        """Generates DORA Article 17 Initial Notification payload within 4-hour statutory SLA."""
        now = int(time.time())
        trigger_t = self.active_incident.get("trigger_time", now) if self.active_incident else now
        return {
            "dora_article_17_submission": {
                "incident_id": incident_id,
                "submission_stage": "INITIAL_NOTIFICATION",
                "statutory_sla": "4_HOURS",
                "time_to_sla_expiry_seconds": max(0, 14400 - (now - trigger_t)),
                "entity_name": "Euro Settlement Bank AG",
                "entity_lei": "529900T8BM49AURSDO55",
                "classification": "MAJOR_ICT_RELATED_INCIDENT",
                "incident_type": self.active_incident.get("type", "UNKNOWN") if self.active_incident else "SUSPECTED_BREACH",
                "impacted_services": ["Institutional DLT Settlement Engine", "DvP Collateral Vault"],
                "containment_action_taken": f"Autonomous Circuit Breaker flipped to {self.state}",
                "estimated_financial_impact_eur": self.active_incident.get("amount", 0) if self.active_incident else 0,
                "regulatory_authority": "European Central Bank / BaFin"
            }
        }
