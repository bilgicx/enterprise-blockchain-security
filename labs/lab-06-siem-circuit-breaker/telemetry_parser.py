#!/usr/bin/env python3
"""
Lab 6 Telemetry Normalization Engine
Parses and normalizes multi-layer blockchain telemetry:
- Layer 1: eBPF Host & Kernel Tracing
- Layer 2: P2P & Consensus Protocol Metrics
- Layer 3: FIPS 140-3 HSM & KMS Syslog
- Layer 4: On-Chain ABI Transaction & Event Streams
Converts raw inputs into Elastic Common Schema (ECS) format.
"""

import time
import json
from typing import Dict, Any, Optional

class TelemetryParser:
    @staticmethod
    def parse_ebpf_event(raw_event: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize Layer 1 Tetragon eBPF kernel event."""
        return {
            "timestamp": raw_event.get("timestamp", int(time.time())),
            "event.layer": 1,
            "event.category": "host_kernel",
            "host.name": raw_event.get("node_id", "validator-host-unknown"),
            "process.name": raw_event.get("process_name", "besu"),
            "process.pid": raw_event.get("pid", 1001),
            "network.transport": "tcp",
            "destination.ip": raw_event.get("dest_ip", "0.0.0.0"),
            "destination.port": raw_event.get("dest_port", 0),
            "event.action": raw_event.get("syscall", "sys_enter_connect"),
            "security.verdict": raw_event.get("verdict", "ALLOWED")
        }

    @staticmethod
    def parse_consensus_metric(raw_metric: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize Layer 2 QBFT/IBFT consensus telemetry."""
        return {
            "timestamp": raw_metric.get("timestamp", int(time.time())),
            "event.layer": 2,
            "event.category": "consensus_p2p",
            "consensus.protocol": "QBFT",
            "consensus.round": raw_metric.get("round", 0),
            "consensus.height": raw_metric.get("height", 1),
            "consensus.peers": raw_metric.get("peer_count", 4),
            "consensus.equivocation_detected": raw_metric.get("equivocation", False),
            "event.severity": "CRITICAL" if raw_metric.get("equivocation") else "INFO"
        }

    @staticmethod
    def parse_hsm_syslog(raw_syslog: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize Layer 3 HSM/KMS cryptographic audit event."""
        return {
            "timestamp": raw_syslog.get("timestamp", int(time.time())),
            "event.layer": 3,
            "event.category": "cryptographic_hsm",
            "hsm.serial": raw_syslog.get("hsm_serial", "LUNA-FIPS-001"),
            "key.alias": raw_syslog.get("key_alias", "validator-signer"),
            "hsm.operation": raw_syslog.get("operation", "C_Sign"),
            "hsm.policy_verdict": raw_syslog.get("status", "SUCCESS"),
            "hsm.rejection_reason": raw_syslog.get("rejection_reason", None)
        }

    @staticmethod
    def parse_onchain_event(raw_onchain: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize Layer 4 Smart Contract & Mempool event."""
        return {
            "timestamp": raw_onchain.get("timestamp", int(time.time())),
            "event.layer": 4,
            "event.category": "onchain_event",
            "contract.address": raw_onchain.get("contract", "0xVault").lower(),
            "transaction.hash": raw_onchain.get("tx_hash", "0x000"),
            "transaction.action": raw_onchain.get("action", "transfer"),
            "token.amount": raw_onchain.get("amount", 0),
            "token.symbol": raw_onchain.get("symbol", "EURT"),
            "sender.address": raw_onchain.get("from", "0x0").lower(),
            "recipient.address": raw_onchain.get("to", "0x0").lower()
        }
