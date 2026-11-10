#!/usr/bin/env python3
"""
Institutional ERC-3643 (T-REX) Permissioned Token Architecture Model
Pure-Python implementation simulating decoupled smart contract layers:
- ONCHAINID (ERC-734 / ERC-735 Claims)
- Identity Registry
- Modular Compliance Engine
- ERC-3643 Token Core with Judicial Asset Recovery & Key Loss Reassignment
"""

import hashlib
import time
from typing import Dict, List, Set, Optional

class ClaimTopic:
    KYC_AML = 1
    ACCREDITED_INVESTOR = 2
    SANCTIONS_CLEARED = 3

class Claim:
    def __init__(self, topic: int, issuer: str, signature: str, valid_until: int):
        self.topic = topic
        self.issuer = issuer
        self.signature = signature
        self.valid_until = valid_until

    def is_valid(self, current_time: int) -> bool:
        return current_time <= self.valid_until

class OnchainIdentity:
    def __init__(self, owner: str, country_code: int):
        self.owner = owner
        self.country_code = country_code
        self.claims: Dict[int, Claim] = {}

    def add_claim(self, claim: Claim):
        self.claims[claim.topic] = claim

    def has_valid_claim(self, topic: int, trusted_issuer: str, current_time: int) -> bool:
        claim = self.claims.get(topic)
        if not claim:
            return False
        if claim.issuer != trusted_issuer:
            return False
        return claim.is_valid(current_time)

class IdentityRegistry:
    def __init__(self, trusted_claim_issuers: Set[str]):
        self.trusted_issuers = trusted_claim_issuers
        self.wallet_to_identity: Dict[str, OnchainIdentity] = {}

    def register_identity(self, wallet: str, identity: OnchainIdentity):
        self.wallet_to_identity[wallet.lower()] = identity

    def unbind_wallet(self, wallet: str):
        self.wallet_to_identity.pop(wallet.lower(), None)

    def is_verified(self, wallet: str, current_time: Optional[int] = None) -> bool:
        if current_time is None:
            current_time = int(time.time())
        identity = self.wallet_to_identity.get(wallet.lower())
        if not identity:
            return False
        for issuer in self.trusted_issuers:
            if identity.has_valid_claim(ClaimTopic.KYC_AML, issuer, current_time):
                return True
        return False

    def get_identity(self, wallet: str) -> Optional[OnchainIdentity]:
        return self.wallet_to_identity.get(wallet.lower())

class ModularComplianceEngine:
    def __init__(self, max_investors_per_country: int = 2000, velocity_cap_per_period: int = 1_000_000):
        self.max_investors_per_country = max_investors_per_country
        self.velocity_cap = velocity_cap_per_period
        self.country_investor_counts: Dict[int, Set[str]] = {}
        self.rolling_volume: Dict[str, int] = {}
        self.sanctioned_countries: Set[int] = {999} # 999 = Sanctioned jurisdiction code

    def can_transfer(self, from_id: OnchainIdentity, to_id: OnchainIdentity, amount: int) -> bool:
        # Check 1: Sanctioned Country Check
        if to_id.country_code in self.sanctioned_countries or from_id.country_code in self.sanctioned_countries:
            return False

        # Check 2: Max Investor Cap per Jurisdiction
        to_country = to_id.country_code
        holders_in_country = self.country_investor_counts.get(to_country, set())
        if to_id.owner not in holders_in_country and len(holders_in_country) >= self.max_investors_per_country:
            return False

        # Check 3: Rolling Velocity Cap
        current_vol = self.rolling_volume.get(from_id.owner, 0)
        if current_vol + amount > self.velocity_cap:
            return False

        return True

    def record_transfer(self, from_id: OnchainIdentity, to_id: OnchainIdentity, amount: int):
        self.country_investor_counts.setdefault(to_id.country_code, set()).add(to_id.owner)
        self.rolling_volume[from_id.owner] = self.rolling_volume.get(from_id.owner, 0) + amount

class ERC3643Token:
    def __init__(self, name: str, symbol: str, registry: IdentityRegistry, compliance: ModularComplianceEngine, agent: str):
        self.name = name
        self.symbol = symbol
        self.identity_registry = registry
        self.compliance = compliance
        self.agent = agent.lower()
        self.balances: Dict[str, int] = {}
        self.frozen_addresses: Set[str] = set()
        self.total_supply: int = 0
        self.is_paused: bool = False

    def mint(self, to: str, amount: int) -> bool:
        to_clean = to.lower()
        if not self.identity_registry.is_verified(to_clean):
            return False
        to_id = self.identity_registry.get_identity(to_clean)
        if not to_id:
            return False
        self.balances[to_clean] = self.balances.get(to_clean, 0) + amount
        self.total_supply += amount
        self.compliance.country_investor_counts.setdefault(to_id.country_code, set()).add(to_id.owner)
        return True

    def transfer(self, from_wallet: str, to_wallet: str, amount: int) -> bool:
        if self.is_paused:
            return False
        from_c = from_wallet.lower()
        to_c = to_wallet.lower()
        if from_c in self.frozen_addresses or to_c in self.frozen_addresses:
            return False
        if self.balances.get(from_c, 0) < amount:
            return False
        if not self.identity_registry.is_verified(from_c) or not self.identity_registry.is_verified(to_c):
            return False

        from_id = self.identity_registry.get_identity(from_c)
        to_id = self.identity_registry.get_identity(to_c)
        if not from_id or not to_id:
            return False

        if not self.compliance.can_transfer(from_id, to_id, amount):
            return False

        self.balances[from_c] -= amount
        self.balances[to_c] = self.balances.get(to_c, 0) + amount
        self.compliance.record_transfer(from_id, to_id, amount)
        return True

    def forced_transfer(self, caller: str, from_wallet: str, to_wallet: str, amount: int) -> bool:
        if caller.lower() != self.agent:
            return False
        from_c = from_wallet.lower()
        to_c = to_wallet.lower()
        if not self.identity_registry.is_verified(to_c):
            return False
        if self.balances.get(from_c, 0) < amount:
            return False

        self.balances[from_c] -= amount
        self.balances[to_c] = self.balances.get(to_c, 0) + amount
        return True

    def freeze(self, caller: str, target_wallet: str) -> bool:
        if caller.lower() != self.agent:
            return False
        self.frozen_addresses.add(target_wallet.lower())
        return True

    def recovery_address(self, caller: str, lost_wallet: str, new_wallet: str) -> bool:
        if caller.lower() != self.agent:
            return False
        lost_c = lost_wallet.lower()
        new_c = new_wallet.lower()
        identity = self.identity_registry.get_identity(lost_c)
        if not identity:
            return False
        balance = self.balances.get(lost_c, 0)
        self.identity_registry.unbind_wallet(lost_c)
        self.identity_registry.register_identity(new_c, identity)
        self.balances[lost_c] = 0
        self.balances[new_c] = self.balances.get(new_c, 0) + balance
        return True
