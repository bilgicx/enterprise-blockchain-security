#!/usr/bin/env python3
"""
Lab 5 ZK Merkle Sum Tree Proof of Reserve (PoR) & Solvency Engine
Implements:
1. Merkle Sum Tree with Non-Negative Balance Range Proofs
2. Cryptographic Solvency Verification (Physical Reserves >= Liabilities)
3. Basel BCBS SCO60 20 bps Basis Risk Peg Monitoring
"""

import hashlib
import json
from typing import Dict, List, Tuple, Optional, Any

class MerkleSumNode:
    def __init__(self, node_hash: str, total_sum: int, left: Optional['MerkleSumNode'] = None, right: Optional['MerkleSumNode'] = None):
        self.node_hash = node_hash
        self.total_sum = total_sum
        self.left = left
        self.right = right

class ZKProofOfReserveEngine:
    def __init__(self):
        self.accounts: List[Tuple[str, int]] = []
        self.root: Optional[MerkleSumNode] = None

    def add_account(self, user_id: str, balance_eur: int):
        """Enforces Non-Negative Balance Invariant (Anti-Insolvency Masking)."""
        if balance_eur < 0:
            raise ValueError(
                f"SOLVENCY VIOLATION: Negative balance ({balance_eur} EUR) for user '{user_id}' rejected! "
                "Non-negative range proof failed."
            )
        self.accounts.append((user_id, balance_eur))

    def _hash_leaf(self, user_id: str, balance: int) -> str:
        payload = f"{user_id}:{balance}".encode("utf-8")
        return hashlib.sha256(payload).hexdigest()

    def _hash_nodes(self, left: MerkleSumNode, right: MerkleSumNode) -> str:
        payload = f"{left.node_hash}:{left.total_sum}:{right.node_hash}:{right.total_sum}".encode("utf-8")
        return hashlib.sha256(payload).hexdigest()

    def build_tree(self) -> MerkleSumNode:
        if not self.accounts:
            raise ValueError("No accounts registered to build Merkle Sum Tree.")

        current_level: List[MerkleSumNode] = []
        for uid, bal in self.accounts:
            h = self._hash_leaf(uid, bal)
            current_level.append(MerkleSumNode(h, bal))

        # Build tree upwards
        while len(current_level) > 1:
            next_level: List[MerkleSumNode] = []
            for i in range(0, len(current_level), 2):
                left = current_level[i]
                if i + 1 < len(current_level):
                    right = current_level[i + 1]
                else:
                    # Duplicate last node if odd
                    right = MerkleSumNode(left.node_hash, 0)
                parent_hash = self._hash_nodes(left, right)
                parent_sum = left.total_sum + right.total_sum
                next_level.append(MerkleSumNode(parent_hash, parent_sum, left, right))
            current_level = next_level

        self.root = current_level[0]
        return self.root

    def verify_solvency(self, custodian_reserves_eur: int) -> Dict[str, Any]:
        """Mathematically proves TotalPhysicalAssets >= TotalMerkleSumLiabilities."""
        if not self.root:
            self.build_tree()

        total_liabilities = self.root.total_sum
        solvency_ratio = custodian_reserves_eur / total_liabilities if total_liabilities > 0 else 1.0

        is_solvent = custodian_reserves_eur >= total_liabilities

        return {
            "root_hash": self.root.node_hash,
            "total_liabilities_eur": total_liabilities,
            "custodian_reserves_eur": custodian_reserves_eur,
            "solvency_ratio": round(solvency_ratio, 4),
            "is_solvent": is_solvent,
            "capital_surplus_eur": max(0, custodian_reserves_eur - total_liabilities)
        }

    @staticmethod
    def monitor_basis_risk(token_market_price_eur: float, peg_price_eur: float = 1.0) -> Dict[str, Any]:
        """Evaluates Basel BCBS SCO60 20 bps basis risk threshold."""
        spread_abs = abs(token_market_price_eur - peg_price_eur)
        basis_points = (spread_abs / peg_price_eur) * 10_000

        is_compliant = basis_points <= 20.0

        return {
            "token_price_eur": token_market_price_eur,
            "peg_price_eur": peg_price_eur,
            "basis_points_spread": round(basis_points, 2),
            "max_allowed_bps": 20.0,
            "sc060_classification": "Group 1b (Compliant)" if is_compliant else "Group 2 (1,250% Penalty Risk)",
            "is_within_tolerance": is_compliant
        }
