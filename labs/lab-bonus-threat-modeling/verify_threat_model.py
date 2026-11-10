#!/usr/bin/env python3
"""
Bonus Lab Verification Test Harness
Executes 7-stage verification suite for Threat Modeling as Code (TMaC),
FAIR-CAM quantitative risk simulation, and DORA Article 8 dossier generation.
"""

from threat_model_dlt import DLTThreatModel
from risk_engine_fair import DREADScorer, FAIRCAMSimulator, AdversarialPayoffEngine

def test_dfd_graph_construction():
    print("[TEST 1] Testing Programmatic DFD Graph Construction & Boundary Crossings...")
    tm = DLTThreatModel("Institutional DLT Settlement Network")

    # 4 Trust Boundaries
    b_wan = tm.add_boundary("Untrusted Internet WAN", 0)
    b_dmz = tm.add_boundary("DMZ Perimeter", 2)
    b_internal = tm.add_boundary("Air-Gapped Validator VPC", 4)
    b_silicon = tm.add_boundary("Hardware Silicon Enclave", 5)

    # 6 Components
    tm.add_component("Consortium Peer", "Untrusted Internet WAN")
    tm.add_component("Sentry Proxy 1", "DMZ Perimeter")
    tm.add_component("Sentry Proxy 2", "DMZ Perimeter")
    tm.add_component("Besu Validator", "Air-Gapped Validator VPC")
    tm.add_component("Web3Signer", "Air-Gapped Validator VPC", is_hardened=True)
    tm.add_component("FIPS 140-3 HSM", "Hardware Silicon Enclave", is_hardened=True)

    # 5 Flows
    # Flow 1: WAN -> DMZ (Crosses boundary 1)
    tm.add_dataflow("P2P Gossip", "Consortium Peer", "Sentry Proxy 1", "mTLS 1.3")
    # Flow 2: Sentry 1 -> Sentry 2 (Intra-DMZ: does NOT cross boundary)
    tm.add_dataflow("DMZ Sync", "Sentry Proxy 1", "Sentry Proxy 2", "mTLS 1.3")
    # Flow 3: Validator -> Sentry 1 (Crosses boundary 2: internal -> DMZ)
    tm.add_dataflow("Outbound Sentry Tunnel", "Besu Validator", "Sentry Proxy 1", "WireGuard / mTLS", is_outbound_only=True)
    # Flow 4: Validator -> Web3Signer (Intra-Internal: does NOT cross boundary)
    tm.add_dataflow("Local Signing Bus", "Besu Validator", "Web3Signer", "mTLS gRPC")
    # Flow 5: Web3Signer -> HSM (Crosses boundary 3: internal -> silicon)
    tm.add_dataflow("Hardware Signature Bus", "Web3Signer", "FIPS 140-3 HSM", "PKCS#11 / Vsock")

    assert len(tm.components) == 6
    assert len(tm.boundaries) == 4
    assert len(tm.flows) == 5

    crossing_flows = [f for f in tm.flows if f.crosses_boundary]
    # Exactly 3 flows cross trust boundaries (P2P Gossip, Outbound Sentry Tunnel, Hardware Signature Bus)
    assert len(crossing_flows) == 3, f"Expected 3 crossing flows, found {len(crossing_flows)}"

    print(" -> DFD Graph Engine: SUCCESS (Mapped 6 components across 4 trust boundaries with 3 boundary crossings).")


def test_stride_lm_evaluation_non_compliant():
    print("[TEST 2] Testing Automated STRIDE-LM Threat Evaluation on Non-Compliant Config...")
    tm = DLTThreatModel("Flawed DLT Deployment")

    tm.add_boundary("Untrusted Internet WAN", 0)
    tm.add_boundary("DMZ Perimeter", 2)
    tm.add_boundary("Air-Gapped Validator VPC", 4)
    tm.add_boundary("Hardware Silicon Enclave", 5)

    tm.add_component("Rogue Peer", "Untrusted Internet WAN")
    tm.add_component("Unprotected Sentry", "DMZ Perimeter")
    tm.add_component("Exposed Validator", "Air-Gapped Validator VPC")
    tm.add_component("Unhardened Signer", "Air-Gapped Validator VPC", is_hardened=False)

    # Insecure Flow: Cleartext HTTP across boundary
    tm.add_dataflow("Insecure Peer Flow", "Rogue Peer", "Unprotected Sentry", "HTTP", is_encrypted=False)
    # Insecure Flow: Inbound traffic into air-gapped subnet
    tm.add_dataflow("Direct WAN to Validator", "Rogue Peer", "Exposed Validator", "TCP", is_outbound_only=False)

    findings = tm.evaluate_stride_lm()
    assert len(findings) >= 3, f"Expected at least 3 critical vulnerabilities, detected {len(findings)}"
    print(f" -> STRIDE-LM Rule Engine: SUCCESS (Detected {len(findings)} critical/high architectural vulnerabilities).")


def test_cicd_architecture_assertion_gate():
    print("[TEST 3] Testing CI/CD Architecture Assertion Gate on Compliant Configuration...")
    tm = DLTThreatModel("Compliant Production DLT")

    tm.add_boundary("Untrusted Internet WAN", 0)
    tm.add_boundary("DMZ Perimeter", 2)
    tm.add_boundary("Air-Gapped Validator VPC", 4)
    tm.add_boundary("Hardware Silicon Enclave", 5)

    tm.add_component("Consortium Peer", "Untrusted Internet WAN")
    tm.add_component("Sentry Proxy", "DMZ Perimeter")
    tm.add_component("Besu Validator", "Air-Gapped Validator VPC")
    tm.add_component("Web3Signer", "Air-Gapped Validator VPC", is_hardened=True)
    tm.add_component("FIPS HSM", "Hardware Silicon Enclave", is_hardened=True)

    tm.add_dataflow("mTLS P2P", "Consortium Peer", "Sentry Proxy", "mTLS 1.3")
    tm.add_dataflow("Outbound Tunnel", "Besu Validator", "Sentry Proxy", "WireGuard / mTLS", is_outbound_only=True)
    tm.add_dataflow("mTLS gRPC", "Besu Validator", "Web3Signer", "mTLS gRPC")
    tm.add_dataflow("Hardware Bus", "Web3Signer", "FIPS HSM", "PKCS#11 / Vsock")

    findings = tm.evaluate_stride_lm()
    assert len(findings) == 0, f"Compliant architecture raised unexpected findings: {findings}"
    print(" -> CI/CD Gate: SUCCESS (Compliant architecture passed all automated boundary assertions).")


def test_calibrated_dread_scoring():
    print("[TEST 4] Testing DREAD Risk Scoring with Capital Loss Multipliers...")
    # Smart Contract Reentrancy Threat in Settlement Vault
    # Damage: 10 (>€50M), Reproducibility: 10 (100% deterministic), Exploitability: 8, Affected: 10, Discoverability: 10
    # Capital Loss Multiplier = 2.0 (weighted heavily for capital adequacy)
    res = DREADScorer.calculate_score(
        damage=10.0,
        reproducibility=10.0,
        exploitability=8.0,
        affected_users=10.0,
        discoverability=10.0,
        capital_multiplier=2.0
    )

    assert res["score"] == 9.67 or res["score"] == 9.6, f"Calculated score: {res['score']}"
    assert res["severity"] == "CRITICAL"
    print(f" -> DREAD Calibrated Scorer: SUCCESS (Correctly scored reentrancy threat at {res['score']}/10 {res['severity']}).")


def test_fair_cam_monte_carlo():
    print("[TEST 5] Testing FAIR-CAM Monte Carlo Simulation (10,000 Iterations)...")
    sim = FAIRCAMSimulator(seed=42)
    res = sim.run_monte_carlo(
        lef_min=0.1,
        lef_mode=0.5,
        lef_max=2.0,
        lm_min_eur=1_000_000,
        lm_mode_eur=10_000_000,
        lm_max_eur=100_000_000,
        iterations=10_000
    )

    assert res["iterations"] == 10_000
    assert res["ale_eur"] > 1_000_000, f"ALE too low: {res['ale_eur']}"
    assert res["var_99_eur"] > 20_000_000, f"VaR99 too low: {res['var_99_eur']}"

    print(f" -> FAIR-CAM Engine: SUCCESS (Computed ALE: €{res['ale_eur']:,.2f} | VaR 99%: €{res['var_99_eur']:,.2f}).")


def test_adversarial_payoff_matrix():
    print("[TEST 6] Testing Adversarial Payoff Matrix & Economic Inversion (E[Profit] < 0)...")
    # Attacker targets €50M vault
    # Without defense: P(success)=0.8, cost=€100k -> Profit = €39.9M (Viable!)
    unmitigated = AdversarialPayoffEngine.evaluate_economic_viability(
        target_yield_eur=50_000_000,
        success_probability=0.8,
        base_exploit_cost_eur=100_000
    )
    assert unmitigated["is_economically_viable"] is True

    # With Defense: ERC-7265 rate limiting restricts yield to €500k,
    # Priority gas auction mempool defense drives gas surcharge to €1M, P(success) drops to 0.1
    mitigated = AdversarialPayoffEngine.evaluate_economic_viability(
        target_yield_eur=500_000,
        success_probability=0.1,
        base_exploit_cost_eur=100_000,
        mempool_gas_surcharge_eur=1_000_000
    )
    assert mitigated["is_economically_viable"] is False
    assert mitigated["expected_profit_eur"] < 0

    print(" -> Economic Game Theory: SUCCESS (ERC-7265 & hardware locks inverted expected profit to negative).")


def test_dora_dossier_compilation():
    print("[TEST 7] Testing Automated DORA Article 8 Risk Dossier Compilation...")
    tm = DLTThreatModel("Euroclear Settlement Network")
    tm.add_boundary("Air-Gapped Validator VPC", 4)
    tm.add_component("Besu Proposer", "Air-Gapped Validator VPC")

    dossier = tm.export_dora_dossier(commit_sha="a1b2c3d4e5f6")
    sub = dossier["dora_article_8_dossier"]

    assert sub["system_name"] == "Euroclear Settlement Network"
    assert sub["commit_lineage_sha"] == "a1b2c3d4e5f6"
    assert sub["compliance_status"] == "COMPLIANT"
    assert "timestamp" in sub

    print(" -> DORA Article 8 Dossier: SUCCESS (Generated compliant ICT risk and asset inventory report).")


def main():
    print("======================================================================")
    print("RUNNING BONUS LAB: ENTERPRISE DLT THREAT MODELING & RISK ENGINE")
    print("======================================================================")
    test_dfd_graph_construction()
    test_stride_lm_evaluation_non_compliant()
    test_cicd_architecture_assertion_gate()
    test_calibrated_dread_scoring()
    test_fair_cam_monte_carlo()
    test_adversarial_payoff_matrix()
    test_dora_dossier_compilation()
    print("======================================================================")
    print("ALL BONUS LAB VERIFICATION TESTS PASSED SUCCESSFULLY (7/7)")
    print("======================================================================")


if __name__ == "__main__":
    main()
