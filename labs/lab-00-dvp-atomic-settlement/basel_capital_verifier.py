#!/usr/bin/env python3
"""
Basel Committee on Banking Supervision (BCBS SCO60) Prudential Capital Verifier
Computes regulatory capital risk weights and minimum capital requirements:
- Group 1a: Tokenized Traditional Assets meeting legal finality (PRIMA) & custody segregation.
- Group 1b: Stablecoins with verifiable reserve backing and <= 20 bps basis risk.
- Group 2: Crypto-assets or tokenized assets failing legal finality or exceeding 20 bps basis risk (1250% risk weight).
"""

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class AssetEvaluationInput:
    asset_name: str
    asset_type: str  # 'TOKENIZED_BOND', 'STABLECOIN', 'UNBACKED_CRYPTO'
    has_legal_settlement_finality: bool
    has_bankruptcy_remote_custody: bool
    underlying_traditional_risk_weight: float  # e.g. 0.20 for 20%
    market_price: float
    peg_reference_price: float
    exposure_amount_eur: float


@dataclass
class CapitalEvaluationResult:
    asset_name: str
    classification: str  # 'GROUP_1A', 'GROUP_1B', 'GROUP_2'
    risk_weight: float
    risk_weighted_assets_eur: float
    minimum_capital_requirement_eur: float  # 8% Pillar 1 requirement
    basis_risk_bps: float
    passed_supervisory_criteria: bool
    reason: str


class BaselBCBS60Verifier:
    def __init__(self, basis_risk_threshold_bps: float = 20.0, pillar_1_ratio: float = 0.08):
        self.basis_risk_threshold_bps = basis_risk_threshold_bps
        self.pillar_1_ratio = pillar_1_ratio

    def evaluate_asset(self, inp: AssetEvaluationInput) -> CapitalEvaluationResult:
        # Compute basis risk in basis points (1 bp = 0.01% = 0.0001)
        if inp.peg_reference_price > 0:
            basis_risk_ratio = abs(inp.market_price - inp.peg_reference_price) / inp.peg_reference_price
            basis_risk_bps = round(basis_risk_ratio * 10000.0, 2)
        else:
            basis_risk_bps = 9999.0

        # Criterion 1: Legal Finality & Custody Segregation
        if not inp.has_legal_settlement_finality:
            rw = 12.50  # 1250% risk weight
            rwa = inp.exposure_amount_eur * rw
            min_cap = rwa * self.pillar_1_ratio
            return CapitalEvaluationResult(
                asset_name=inp.asset_name,
                classification="GROUP_2",
                risk_weight=rw,
                risk_weighted_assets_eur=rwa,
                minimum_capital_requirement_eur=min_cap,
                basis_risk_bps=basis_risk_bps,
                passed_supervisory_criteria=False,
                reason="Fails legal settlement finality (BCBS SCO60.3); classified as Group 2 (1250% risk weight)."
            )

        if not inp.has_bankruptcy_remote_custody:
            rw = 12.50
            rwa = inp.exposure_amount_eur * rw
            min_cap = rwa * self.pillar_1_ratio
            return CapitalEvaluationResult(
                asset_name=inp.asset_name,
                classification="GROUP_2",
                risk_weight=rw,
                risk_weighted_assets_eur=rwa,
                minimum_capital_requirement_eur=min_cap,
                basis_risk_bps=basis_risk_bps,
                passed_supervisory_criteria=False,
                reason="Lacks bankruptcy-remote institutional custody segregation; classified as Group 2."
            )

        # Criterion 2: Basis Risk Check
        if basis_risk_bps > self.basis_risk_threshold_bps:
            rw = 12.50
            rwa = inp.exposure_amount_eur * rw
            min_cap = rwa * self.pillar_1_ratio
            return CapitalEvaluationResult(
                asset_name=inp.asset_name,
                classification="GROUP_2",
                risk_weight=rw,
                risk_weighted_assets_eur=rwa,
                minimum_capital_requirement_eur=min_cap,
                basis_risk_bps=basis_risk_bps,
                passed_supervisory_criteria=False,
                reason=f"Basis risk {basis_risk_bps} bps exceeds supervisory tolerance of {self.basis_risk_threshold_bps} bps; classified as Group 2."
            )

        # Classification based on asset type
        if inp.asset_type == "TOKENIZED_BOND":
            rw = inp.underlying_traditional_risk_weight
            rwa = inp.exposure_amount_eur * rw
            min_cap = rwa * self.pillar_1_ratio
            return CapitalEvaluationResult(
                asset_name=inp.asset_name,
                classification="GROUP_1A",
                risk_weight=rw,
                risk_weighted_assets_eur=rwa,
                minimum_capital_requirement_eur=min_cap,
                basis_risk_bps=basis_risk_bps,
                passed_supervisory_criteria=True,
                reason="Meets all Group 1a criteria; inherits underlying traditional asset risk weight."
            )
        elif inp.asset_type == "STABLECOIN":
            rw = inp.underlying_traditional_risk_weight
            rwa = inp.exposure_amount_eur * rw
            min_cap = rwa * self.pillar_1_ratio
            return CapitalEvaluationResult(
                asset_name=inp.asset_name,
                classification="GROUP_1B",
                risk_weight=rw,
                risk_weighted_assets_eur=rwa,
                minimum_capital_requirement_eur=min_cap,
                basis_risk_bps=basis_risk_bps,
                passed_supervisory_criteria=True,
                reason="Meets all Group 1b criteria with acceptable basis risk; classified as Group 1b."
            )
        else:
            rw = 12.50
            rwa = inp.exposure_amount_eur * rw
            min_cap = rwa * self.pillar_1_ratio
            return CapitalEvaluationResult(
                asset_name=inp.asset_name,
                classification="GROUP_2",
                risk_weight=rw,
                risk_weighted_assets_eur=rwa,
                minimum_capital_requirement_eur=min_cap,
                basis_risk_bps=basis_risk_bps,
                passed_supervisory_criteria=False,
                reason="Unbacked crypto-asset; subject to 1250% Group 2 capital treatment."
            )
