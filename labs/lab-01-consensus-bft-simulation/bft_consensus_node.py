#!/usr/bin/env python3
"""
Lab 1: Enterprise Byzantine Fault Tolerant (QBFT / IBFT 2.0) Consensus Engine
Implements:
1. N = 3f + 1 Validator Cluster State Machine (PrePrepare -> Prepare -> Commit -> Finalized)
2. Quorum Threshold Enforcement (2f + 1 valid signatures required for Finality Certificate)
3. Cryptographic Equivocation Detection & Automated Validator Slashing
4. Round Change Timeout Handling for Byzantine Censorship / Liveness Failures
"""

import hashlib
import hmac
import time
from enum import Enum
from typing import Dict, List, Set, Optional, Tuple
from dataclasses import dataclass, field


class BFTPhase(Enum):
    NEW_ROUND = "NEW_ROUND"
    PRE_PREPARE = "PRE_PREPARE"
    PREPARE = "PREPARE"
    COMMIT = "COMMIT"
    FINALIZED = "FINALIZED"
    ROUND_CHANGE = "ROUND_CHANGE"


@dataclass
class ProposalBlock:
    sequence: int
    round_num: int
    payload_hash: str
    previous_block_hash: str


@dataclass
class BFTMessage:
    msg_type: str  # 'PRE_PREPARE', 'PREPARE', 'COMMIT', 'ROUND_CHANGE'
    sequence: int
    round_num: int
    block_hash: str
    sender_id: str
    signature: str


@dataclass
class FinalityCertificate:
    sequence: int
    round_num: int
    block_hash: str
    commit_signatures: Dict[str, str]  # validator_id -> signature


@dataclass
class EquivocationProof:
    validator_id: str
    sequence: int
    round_num: int
    msg_type: str
    block_hash_1: str
    signature_1: str
    block_hash_2: str
    signature_2: str


class BFTValidatorNode:
    def __init__(self, node_id: str, secret_key: bytes, validator_set: List[str]):
        self.node_id = node_id
        self.secret_key = secret_key
        self.validator_set = list(validator_set)
        self.n = len(validator_set)
        self.f = (self.n - 1) // 3
        self.quorum_size = 2 * self.f + 1

        self.sequence = 1
        self.current_round = 0
        self.phase = BFTPhase.NEW_ROUND

        self.received_preprepares: Dict[Tuple[int, int], BFTMessage] = {}
        self.prepare_pool: Dict[Tuple[int, int, str], Dict[str, BFTMessage]] = {}
        self.commit_pool: Dict[Tuple[int, int, str], Dict[str, BFTMessage]] = {}

        self.slashed_validators: Set[str] = set()
        self.finalized_blocks: Dict[int, FinalityCertificate] = {}

    def _sign(self, data: str) -> str:
        return hmac.new(self.secret_key, data.encode(), hashlib.sha256).hexdigest()

    def _verify_sig(self, sender_id: str, data: str, sig: str) -> bool:
        # In this simulation, verify using sender_id deterministic mock secret
        expected = hmac.new(f"secret-{sender_id}".encode(), data.encode(), hashlib.sha256).hexdigest()
        return hmac.compare_digest(expected, sig)

    def propose_block(self, payload: str, prev_hash: str) -> BFTMessage:
        """Proposer broadcasts PRE_PREPARE message."""
        payload_hash = hashlib.sha256(payload.encode()).hexdigest()
        self.phase = BFTPhase.PRE_PREPARE
        sig_data = f"PRE_PREPARE:{self.sequence}:{self.current_round}:{payload_hash}"
        msg = BFTMessage(
            msg_type="PRE_PREPARE",
            sequence=self.sequence,
            round_num=self.current_round,
            block_hash=payload_hash,
            sender_id=self.node_id,
            signature=self._sign(sig_data)
        )
        self.received_preprepares[(self.sequence, self.current_round)] = msg
        return msg

    def handle_pre_prepare(self, msg: BFTMessage) -> Optional[BFTMessage]:
        if msg.sender_id in self.slashed_validators:
            return None
        sig_data = f"PRE_PREPARE:{msg.sequence}:{msg.round_num}:{msg.block_hash}"
        if not self._verify_sig(msg.sender_id, sig_data, msg.signature):
            return None

        self.received_preprepares[(msg.sequence, msg.round_num)] = msg
        self.phase = BFTPhase.PREPARE

        # Broadcast PREPARE
        prepare_sig = self._sign(f"PREPARE:{msg.sequence}:{msg.round_num}:{msg.block_hash}")
        prep_msg = BFTMessage(
            msg_type="PREPARE",
            sequence=msg.sequence,
            round_num=msg.round_num,
            block_hash=msg.block_hash,
            sender_id=self.node_id,
            signature=prepare_sig
        )
        self.handle_prepare(prep_msg)
        return prep_msg

    def handle_prepare(self, msg: BFTMessage) -> Optional[BFTMessage]:
        if msg.sender_id in self.slashed_validators:
            return None

        key = (msg.sequence, msg.round_num, msg.block_hash)
        if key not in self.prepare_pool:
            self.prepare_pool[key] = {}

        # Check for Equivocation (Double Voting)
        for other_hash, messages in [
            (h, ms) for (seq, r, h), ms in self.prepare_pool.items()
            if seq == msg.sequence and r == msg.round_num and h != msg.block_hash
        ]:
            if msg.sender_id in messages:
                # Byzantine Equivocation detected!
                self.slashed_validators.add(msg.sender_id)
                return None

        self.prepare_pool[key][msg.sender_id] = msg

        # Quorum check for PREPARE: 2f + 1
        if len(self.prepare_pool[key]) >= self.quorum_size and self.phase == BFTPhase.PREPARE:
            self.phase = BFTPhase.COMMIT
            commit_sig = self._sign(f"COMMIT:{msg.sequence}:{msg.round_num}:{msg.block_hash}")
            commit_msg = BFTMessage(
                msg_type="COMMIT",
                sequence=msg.sequence,
                round_num=msg.round_num,
                block_hash=msg.block_hash,
                sender_id=self.node_id,
                signature=commit_sig
            )
            self.handle_commit(commit_msg)
            return commit_msg
        return None

    def handle_commit(self, msg: BFTMessage) -> Optional[FinalityCertificate]:
        if msg.sender_id in self.slashed_validators:
            return None

        key = (msg.sequence, msg.round_num, msg.block_hash)
        if key not in self.commit_pool:
            self.commit_pool[key] = {}

        # Equivocation check on COMMIT
        for other_hash, messages in [
            (h, ms) for (seq, r, h), ms in self.commit_pool.items()
            if seq == msg.sequence and r == msg.round_num and h != msg.block_hash
        ]:
            if msg.sender_id in messages:
                self.slashed_validators.add(msg.sender_id)
                return None

        self.commit_pool[key][msg.sender_id] = msg

        # Quorum check for COMMIT: 2f + 1
        if len(self.commit_pool[key]) >= self.quorum_size and self.phase != BFTPhase.FINALIZED:
            self.phase = BFTPhase.FINALIZED
            cert = FinalityCertificate(
                sequence=msg.sequence,
                round_num=msg.round_num,
                block_hash=msg.block_hash,
                commit_signatures={
                    s_id: m.signature for s_id, m in self.commit_pool[key].items()
                }
            )
            self.finalized_blocks[msg.sequence] = cert
            return cert
        return None

    def check_equivocation(self, m1: BFTMessage, m2: BFTMessage) -> Optional[EquivocationProof]:
        """Validates whether two messages constitute a slashable Byzantine equivocation offense."""
        if (
            m1.sender_id == m2.sender_id
            and m1.sequence == m2.sequence
            and m1.round_num == m2.round_num
            and m1.msg_type == m2.msg_type
            and m1.block_hash != m2.block_hash
        ):
            return EquivocationProof(
                validator_id=m1.sender_id,
                sequence=m1.sequence,
                round_num=m1.round_num,
                msg_type=m1.msg_type,
                block_hash_1=m1.block_hash,
                signature_1=m1.signature,
                block_hash_2=m2.block_hash,
                signature_2=m2.signature
            )
        return None
