"""
Institutional Cryptographic Policy Engine:
Enforces destination whitelists, rolling velocity caps, and intent signature verification.
"""

import time
from typing import Dict, List, Optional
from intent_binding import SettlementIntent, verify_intent_binding


class PolicyViolation(Exception):
    """Raised when an operation violates risk or compliance rules."""
    pass


class PolicyEngine:
    def __init__(self, hourly_velocity_limit: int = 10_000_000):
        self.hourly_velocity_limit = hourly_velocity_limit
        self.whitelist: Dict[str, float] = {}  # address -> active_since_timestamp
        self.operator_registry: Dict[str, any] = {}  # operator_id -> public_key
        self.recent_settlements: List[tuple] = []  # (timestamp, amount)

    def register_operator(self, operator_id: str, public_key):
        """Register an authorized human treasury officer."""
        self.operator_registry[operator_id] = public_key

    def add_whitelist_address(self, address: str, immediate_for_test: bool = False):
        """Add a counterparty address. Enforces 72h timelock in production."""
        delay = 0 if immediate_for_test else (72 * 3600)
        self.whitelist[address.lower()] = time.time() + delay

    def is_address_active(self, address: str) -> bool:
        """Check if destination address exists and passed the 72h timelock."""
        addr = address.lower()
        if addr not in self.whitelist:
            return False
        return time.time() >= self.whitelist[addr]

    def _check_velocity(self, new_amount: int):
        """Check rolling 60-minute velocity limit."""
        now = time.time()
        one_hour_ago = now - 3600
        # Prune older entries
        self.recent_settlements = [s for s in self.recent_settlements if s[0] >= one_hour_ago]
        total_last_hour = sum(s[1] for s in self.recent_settlements)
        if total_last_hour + new_amount > self.hourly_velocity_limit:
            raise PolicyViolation(
                f"Velocity limit exceeded: Current hour volume ({total_last_hour + new_amount}) "
                f"exceeds limit ({self.hourly_velocity_limit})"
            )

    def evaluate_settlement(self, intent: SettlementIntent, intent_signature: bytes) -> str:
        """
        Evaluate full transaction proposal.
        Returns cryptographic authorization ticket if approved, raises PolicyViolation if blocked.
        """
        # 1. Verify Operator Exists
        if intent.operator_id not in self.operator_registry:
            raise PolicyViolation(f"Unauthorized operator: {intent.operator_id} not registered.")
        
        officer_pubkey = self.operator_registry[intent.operator_id]

        # 2. Cryptographic Intent Verification
        if not verify_intent_binding(intent, intent_signature, officer_pubkey):
            raise PolicyViolation("CRITICAL: Intent signature mismatch! Payload was tampered or signature invalid.")

        # 3. Whitelist Verification
        if not self.is_address_active(intent.destination):
            raise PolicyViolation(f"Destination address {intent.destination} is not an active whitelisted address.")

        # 4. Velocity Check
        self._check_velocity(intent.amount)

        # Record successful evaluation in velocity history
        self.recent_settlements.append((time.time(), intent.amount))

        # Generate ticket for Tier 0 MPC cluster
        ticket = f"POLICY_APPROVED:INTENT_{intent.intent_hash().hex()[:16]}:NONCE_{intent.nonce}"
        return ticket
