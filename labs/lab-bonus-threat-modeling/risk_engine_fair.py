#!/usr/bin/env python3
"""
Bonus Lab: FAIR-CAM & Calibrated DREAD Risk Engine
Executes Monte Carlo simulations (10,000 iterations) to compute
Annualized Loss Expectancy (ALE) and 99% Value-at-Risk (VaR99) under Basel BCBS SCO60,
and models adversarial economic payoff matrices.
"""

import math
import random
from typing import Dict, Any, Tuple

class DREADScorer:
    @staticmethod
    def calculate_score(
        damage: float,
        reproducibility: float,
        exploitability: float,
        affected_users: float,
        discoverability: float,
        capital_multiplier: float = 1.0
    ) -> Dict[str, Any]:
        """Calculates calibrated DREAD score with institutional financial loss weighting."""
        raw_score = (damage * capital_multiplier + reproducibility + exploitability + affected_users + discoverability) / (4.0 + capital_multiplier)
        
        if raw_score >= 8.5:
            severity = "CRITICAL"
        elif raw_score >= 6.5:
            severity = "HIGH"
        elif raw_score >= 4.0:
            severity = "MEDIUM"
        else:
            severity = "LOW"

        return {
            "score": round(raw_score, 2),
            "severity": severity,
            "metrics": {
                "damage": damage,
                "reproducibility": reproducibility,
                "exploitability": exploitability,
                "affected_users": affected_users,
                "discoverability": discoverability,
                "capital_multiplier": capital_multiplier
            }
        }

class FAIRCAMSimulator:
    def __init__(self, seed: int = 42):
        self.seed = seed

    def run_monte_carlo(
        self,
        lef_min: float = 0.1,
        lef_mode: float = 0.5,
        lef_max: float = 2.0,
        lm_min_eur: float = 1_000_000,
        lm_mode_eur: float = 10_000_000,
        lm_max_eur: float = 100_000_000,
        iterations: int = 10_000
    ) -> Dict[str, Any]:
        """Runs 10,000 Monte Carlo iterations using BetaPert LEF and Lognormal LM distributions."""
        random.seed(self.seed)
        annual_losses = []

        # Pert distribution parameters for Loss Event Frequency
        alpha = 1 + 4 * (lef_mode - lef_min) / (lef_max - lef_min)
        beta = 1 + 4 * (lef_max - lef_mode) / (lef_max - lef_min)

        # Lognormal parameters for Loss Magnitude
        log_mode = math.log(lm_mode_eur)
        log_sigma = (math.log(lm_max_eur) - math.log(lm_min_eur)) / 6.0

        for _ in range(iterations):
            # Sample LEF from Beta distribution
            lef_sample = lef_min + random.betavariate(alpha, beta) * (lef_max - lef_min)
            events = int(math.ceil(lef_sample)) if random.random() < (lef_sample % 1.0) else int(math.floor(lef_sample))

            year_loss = 0.0
            for _ in range(events):
                # Sample Loss Magnitude from Lognormal
                loss_sample = math.exp(random.gauss(log_mode, log_sigma))
                year_loss += loss_sample

            annual_losses.append(year_loss)

        annual_losses.sort()
        ale = sum(annual_losses) / len(annual_losses)
        var_99_idx = int(0.99 * len(annual_losses))
        var_99 = annual_losses[var_99_idx]

        return {
            "iterations": iterations,
            "ale_eur": round(ale, 2),
            "var_99_eur": round(var_99, 2),
            "basel_sc060_reserve_mandate_eur": round(var_99, 2)
        }

class AdversarialPayoffEngine:
    @staticmethod
    def evaluate_economic_viability(
        target_yield_eur: float,
        success_probability: float,
        base_exploit_cost_eur: float,
        mempool_gas_surcharge_eur: float = 0.0,
        slippage_fee_eur: float = 0.0
    ) -> Dict[str, Any]:
        """Models attacker expected payoff: E[Profit] = P(Success)*Yield - TotalCost."""
        total_attack_cost = base_exploit_cost_eur + mempool_gas_surcharge_eur + slippage_fee_eur
        expected_profit = (success_probability * target_yield_eur) - total_attack_cost

        return {
            "target_yield_eur": target_yield_eur,
            "total_attack_cost_eur": total_attack_cost,
            "expected_profit_eur": round(expected_profit, 2),
            "is_economically_viable": expected_profit > 0
        }
