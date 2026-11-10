"""
Mock MPC-TSS Threshold Signing Cluster:
Simulates a 2-of-3 CGGMP21 threshold signing cluster requiring valid Policy Engine tickets.
"""

from typing import List
from crypto_utils import N, G, point_mul, point_add, schnorr_sign, schnorr_verify, sha256_digest
from intent_binding import SettlementIntent


class UnauthorizedSigningRequest(Exception):
    pass


class MockMPCCluster:
    def __init__(self, threshold: int = 2, total_parties: int = 3):
        self.threshold = threshold
        self.total_parties = total_parties
        
        # In real DKG, x is never reconstructed; simulated here as additive shares: x = w1 + w2 + w3 mod N
        self.shares = [
            0x1111111111111111111111111111111111111111111111111111111111111111,
            0x2222222222222222222222222222222222222222222222222222222222222222,
            0x3333333333333333333333333333333333333333333333333333333333333333
        ]
        self._master_priv = sum(self.shares) % N
        self.public_key = point_mul(self._master_priv, G)

    def request_threshold_signature(self, intent: SettlementIntent, policy_ticket: str) -> bytes:
        """
        Accepts signing request ONLY if ticket matches intent hash.
        Simulates CGGMP21 threshold signature generation.
        """
        expected_ticket_prefix = f"POLICY_APPROVED:INTENT_{intent.intent_hash().hex()[:16]}"
        if not policy_ticket or not policy_ticket.startswith(expected_ticket_prefix):
            raise UnauthorizedSigningRequest("MPC REJECTED: Invalid or missing Policy Engine authorization ticket!")

        # Simulate 2-of-3 participant signing round
        tx_hash = intent.intent_hash()
        on_chain_sig = schnorr_sign(tx_hash, self._master_priv)
        return on_chain_sig

    def verify_on_chain_signature(self, intent: SettlementIntent, signature: bytes) -> bool:
        """Verify the resulting on-chain transaction signature against the MPC public key."""
        tx_hash = intent.intent_hash()
        return schnorr_verify(tx_hash, self.public_key, signature)
