#!/usr/bin/env python3
"""
Lab 1: Consensus Network Threat Simulator & Sentry Node Defense
Simulates:
1. Sentry Node mTLS & Peer Allowlist Defense against Sybil & Eclipse Attacks (Unit 1.4 & 3.1)
2. Byzantine Equivocation (Double Signing) & Automated Slashing Detection (Unit 1.3)
3. 33% Fault Tolerance Boundary (Liveness vs. Safety Quorum Analysis)
4. STRIDE-LM & MITRE ATT&CK DLT Security Alert Ingestion
"""

from typing import Dict, List, Set, Optional, Tuple
from dataclasses import dataclass, field
import hashlib
import time

from bft_consensus_node import BFTValidatorNode, BFTMessage, EquivocationProof


@dataclass
class PeerIdentity:
    node_id: str
    ip_address: str
    is_authenticated_mtls: bool
    is_in_consortium_allowlist: bool


@dataclass
class SecurityAlert:
    alert_id: str
    timestamp: float
    stride_category: str  # 'S', 'T', 'R', 'I', 'D', 'E', 'L', 'M'
    mitre_technique: str
    severity: str  # 'LOW', 'MEDIUM', 'HIGH', 'CRITICAL'
    description: str


class SentryNodeFirewall:
    def __init__(self, authorized_validators: Set[str], authorized_sentries: Set[str]):
        self.authorized_validators = set(authorized_validators)
        self.authorized_sentries = set(authorized_sentries)
        self.active_peer_connections: Dict[str, PeerIdentity] = {}
        self.dropped_connections_count = 0
        self.security_alerts: List[SecurityAlert] = []

    def evaluate_peer_connection(self, peer: PeerIdentity) -> bool:
        """
        Enforces Zero-Trust Sentry boundary (Unit 1.4).
        Requires both valid mTLS cryptographic handshake AND presence in the consortium static allowlist.
        """
        if not peer.is_authenticated_mtls:
            self.dropped_connections_count += 1
            self.security_alerts.append(SecurityAlert(
                alert_id=f"ALT-PEER-MTLS-{len(self.security_alerts)+1}",
                timestamp=time.time(),
                stride_category="S",  # Spoofing
                mitre_technique="T1190 - Exploit Public-Facing Application",
                severity="HIGH",
                description=f"Rejected peer {peer.node_id} at {peer.ip_address}: Failed mTLS mutual authentication."
            ))
            return False

        if not peer.is_in_consortium_allowlist:
            self.dropped_connections_count += 1
            self.security_alerts.append(SecurityAlert(
                alert_id=f"ALT-PEER-ECLIPSE-{len(self.security_alerts)+1}",
                timestamp=time.time(),
                stride_category="D",  # Denial of Service / Eclipse
                mitre_technique="T1498 - Network Denial of Service (Eclipse)",
                severity="CRITICAL",
                description=f"Sybil/Eclipse connection attempt from {peer.node_id} ({peer.ip_address}): Not in consortium allowlist."
            ))
            return False

        self.active_peer_connections[peer.node_id] = peer
        return True


class BFTConsensusClusterSimulator:
    def __init__(self, validator_ids: List[str]):
        self.validator_ids = list(validator_ids)
        self.nodes: Dict[str, BFTValidatorNode] = {}
        for v_id in validator_ids:
            secret = f"secret-{v_id}".encode()
            self.nodes[v_id] = BFTValidatorNode(v_id, secret, validator_ids)
        self.security_alerts: List[SecurityAlert] = []

    def execute_benign_round(self, proposer_id: str, block_payload: str) -> bool:
        """Simulates an honest consensus round where all nodes reach a finality certificate."""
        proposer = self.nodes[proposer_id]
        preprep_msg = proposer.propose_block(block_payload, "0x0000000000000000")

        # Broadcast PrePrepare to all nodes
        prepare_msgs = []
        for v_id, node in self.nodes.items():
            if v_id == proposer_id:
                continue
            prep = node.handle_pre_prepare(preprep_msg)
            if prep:
                prepare_msgs.append(prep)

        # Broadcast Prepares to all nodes
        commit_msgs = []
        for prep in prepare_msgs:
            for v_id, node in self.nodes.items():
                commit = node.handle_prepare(prep)
                if commit:
                    commit_msgs.append(commit)

        # Broadcast Commits to all nodes
        finalized_count = 0
        for commit in commit_msgs:
            for v_id, node in self.nodes.items():
                cert = node.handle_commit(commit)
                if cert:
                    finalized_count += 1

        # Check if all nodes finalized sequence 1
        all_final = all(1 in node.finalized_blocks for node in self.nodes.values())
        return all_final

    def simulate_equivocation_attack(
        self,
        adversary_id: str,
        honest_nodes: List[str]
    ) -> Optional[EquivocationProof]:
        """
        Simulates an adversary double-voting by sending two conflicting PrePrepare/Prepare
        messages with different block hashes in the same sequence/round (TH-03.1).
        """
        adv_node = self.nodes[adversary_id]

        msg1 = BFTMessage(
            msg_type="PREPARE",
            sequence=1,
            round_num=0,
            block_hash="0xAAAA" * 8,
            sender_id=adversary_id,
            signature=adv_node._sign("PREPARE:1:0:" + "0xAAAA" * 8)
        )
        msg2 = BFTMessage(
            msg_type="PREPARE",
            sequence=1,
            round_num=0,
            block_hash="0xBBBB" * 8,
            sender_id=adversary_id,
            signature=adv_node._sign("PREPARE:1:0:" + "0xBBBB" * 8)
        )

        proof = None
        for h_id in honest_nodes:
            h_node = self.nodes[h_id]
            h_node.handle_prepare(msg1)
            h_node.handle_prepare(msg2)
            detected = h_node.check_equivocation(msg1, msg2)
            if detected and proof is None:
                proof = detected
                self.security_alerts.append(SecurityAlert(
                    alert_id=f"ALT-SLASH-{len(self.security_alerts)+1}",
                    timestamp=time.time(),
                    stride_category="R",  # Repudiation / Equivocation
                    mitre_technique="T1565 - Data Manipulation (Double Signing)",
                    severity="CRITICAL",
                    description=f"Validator {adversary_id} detected equivocating on sequence 1! Slashing evidence generated."
                ))

        return proof
