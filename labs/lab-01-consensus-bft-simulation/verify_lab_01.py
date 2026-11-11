#!/usr/bin/env python3
"""
Verification Suite for Lab 1: BFT Consensus Simulation & Sentry Network Defense
Validates:
1. Benign BFT Consensus & Deterministic Finality Certificate (2f + 1 Quorum)
2. Byzantine Equivocation (Double-Signing) Detection & Automated Slashing
3. Zero-Trust Sentry Firewall vs. Sybil / Eclipse Mesh Attacks (mTLS & Allowlist)
4. Liveness Tolerance (f offline) vs. Fail-Closed Safety Halt (> f offline)
5. STRIDE-LM & MITRE ATT&CK DLT Security Alert Correlation
"""

import sys
from bft_consensus_node import BFTValidatorNode, BFTPhase, BFTMessage
from network_threat_simulator import (
    BFTConsensusClusterSimulator,
    SentryNodeFirewall,
    PeerIdentity,
    SecurityAlert
)


def test_benign_bft_consensus_round():
    print("  [TEST 1/5] Benign BFT Round & Finality Certificate Generation (N=4, f=1)...")
    validators = ["VAL_0", "VAL_1", "VAL_2", "VAL_3"]
    sim = BFTConsensusClusterSimulator(validators)

    success = sim.execute_benign_round(proposer_id="VAL_0", block_payload="Institutional Block #1 - Settlement Batch")
    assert success is True, "All honest nodes must reach finalized state"

    for v_id, node in sim.nodes.items():
        assert 1 in node.finalized_blocks, f"Node {v_id} must have finalized block 1"
        cert = node.finalized_blocks[1]
        assert cert.sequence == 1, "Certificate sequence must match"
        assert len(cert.commit_signatures) >= node.quorum_size, (
            f"Commit signatures ({len(cert.commit_signatures)}) must meet quorum ({node.quorum_size})"
        )
    print("   -> PASSED: Deterministic Finality Certificate produced across 2f+1 quorum.")


def test_byzantine_equivocation_slashing():
    print("  [TEST 2/5] Byzantine Equivocation (Double Signing) Detection & Slashing...")
    validators = ["VAL_0", "VAL_1", "VAL_2", "ADV_3"]
    sim = BFTConsensusClusterSimulator(validators)

    proof = sim.simulate_equivocation_attack(adversary_id="ADV_3", honest_nodes=["VAL_0", "VAL_1", "VAL_2"])
    assert proof is not None, "Equivocation proof must be generated"
    assert proof.validator_id == "ADV_3", "Identified adversary must match"
    assert proof.block_hash_1 != proof.block_hash_2, "Two distinct block hashes must be proven"

    # Verify that honest nodes slashed the adversary
    for h_id in ["VAL_0", "VAL_1", "VAL_2"]:
        assert "ADV_3" in sim.nodes[h_id].slashed_validators, f"Node {h_id} must blacklist ADV_3"

    print("   -> PASSED: Malicious double-signer cryptographically proven and slashed.")


def test_sentry_mtls_peer_defense():
    print("  [TEST 3/5] Zero-Trust Sentry Firewall vs. Sybil / Eclipse Attacks...")
    authorized_vals = {"VAL_0", "VAL_1", "VAL_2", "VAL_3"}
    authorized_sentries = {"SENTRY_A", "SENTRY_B"}
    firewall = SentryNodeFirewall(authorized_vals, authorized_sentries)

    # 1. Honest peer with valid mTLS and allowlisted identity
    honest_peer = PeerIdentity(
        node_id="VAL_1",
        ip_address="10.0.1.15",
        is_authenticated_mtls=True,
        is_in_consortium_allowlist=True
    )
    assert firewall.evaluate_peer_connection(honest_peer) is True, "Honest peer must be accepted"

    # 2. Sybil peer without valid mTLS certificate
    fake_mtls_peer = PeerIdentity(
        node_id="SPOOFED_VAL_2",
        ip_address="198.51.100.44",
        is_authenticated_mtls=False,
        is_in_consortium_allowlist=True
    )
    assert firewall.evaluate_peer_connection(fake_mtls_peer) is False, "Failed mTLS must be dropped"

    # 3. Eclipse attacker not on consortium static allowlist
    eclipse_attacker = PeerIdentity(
        node_id="ROGUE_NODE_X",
        ip_address="203.0.113.88",
        is_authenticated_mtls=True,
        is_in_consortium_allowlist=False
    )
    assert firewall.evaluate_peer_connection(eclipse_attacker) is False, "Untrusted node must be dropped"
    assert firewall.dropped_connections_count == 2
    assert len(firewall.security_alerts) == 2
    print("   -> PASSED: Sentry perimeter blocked rogue mTLS and Eclipse Sybil peers.")


def test_fault_tolerance_threshold_safety():
    print("  [TEST 4/5] 33% Fault Tolerance Boundary (f=1 Offline vs. >f Offline)...")
    validators = ["VAL_0", "VAL_1", "VAL_2", "VAL_3"]
    # Case A: 1 node offline (f = 1) -> 3 nodes active -> Quorum is 3 -> Still commits!
    active_3 = ["VAL_0", "VAL_1", "VAL_2"]
    sim_a = BFTConsensusClusterSimulator(active_3)
    # Propose on VAL_0 and commit among active 3
    proposer = sim_a.nodes["VAL_0"]
    preprep = proposer.propose_block("Batch with 1 node offline", "0x0000")
    for v_id in ["VAL_1", "VAL_2"]:
        prep = sim_a.nodes[v_id].handle_pre_prepare(preprep)
        if prep:
            for r_id in active_3:
                sim_a.nodes[r_id].handle_prepare(prep)

    # Commits
    for v_id in active_3:
        commit_msg = BFTMessage("COMMIT", 1, 0, preprep.block_hash, v_id, sim_a.nodes[v_id]._sign(f"COMMIT:1:0:{preprep.block_hash}"))
        for r_id in active_3:
            sim_a.nodes[r_id].handle_commit(commit_msg)

    assert 1 in sim_a.nodes["VAL_0"].finalized_blocks, "Network must reach finality with f=1 offline"

    # Case B: 2 nodes offline (> f = 1) -> only 2 nodes active -> Quorum 3 cannot be formed!
    active_2 = ["VAL_0", "VAL_1"]
    sim_b = BFTConsensusClusterSimulator(validators)
    # Only 2 nodes exchange commit
    c0 = BFTMessage("COMMIT", 1, 0, "0xHASH", "VAL_0", sim_b.nodes["VAL_0"]._sign("COMMIT:1:0:0xHASH"))
    c1 = BFTMessage("COMMIT", 1, 0, "0xHASH", "VAL_1", sim_b.nodes["VAL_1"]._sign("COMMIT:1:0:0xHASH"))
    sim_b.nodes["VAL_0"].handle_commit(c0)
    sim_b.nodes["VAL_0"].handle_commit(c1)

    assert 1 not in sim_b.nodes["VAL_0"].finalized_blocks, "Network must NOT finalize with only 2/4 nodes (Safety preservation)"
    print("   -> PASSED: Fault tolerance verified (liveness at f=1; fail-closed safety at >f).")


def test_stride_mitre_telemetry_alerts():
    print("  [TEST 5/5] STRIDE-LM & MITRE ATT&CK DLT Telemetry Verification...")
    authorized = {"VAL_0", "VAL_1"}
    firewall = SentryNodeFirewall(authorized, set())
    # Generate an eclipse drop
    firewall.evaluate_peer_connection(PeerIdentity("ATTACKER_99", "192.0.2.1", True, False))

    alert = firewall.security_alerts[0]
    assert alert.stride_category == "D", "Denial of Service category must match"
    assert "T1498" in alert.mitre_technique, "MITRE ATT&CK technique must match"
    assert alert.severity == "CRITICAL", "Eclipse attack must have CRITICAL severity"
    print("   -> PASSED: Structured security alerts ingested with STRIDE and MITRE tags.")


def main():
    print("================================================================================")
    print("LAB 1: BFT CONSENSUS SIMULATION & ZERO-TRUST SENTRY DEFENSE VERIFICATION")
    print("================================================================================")
    test_benign_bft_consensus_round()
    test_byzantine_equivocation_slashing()
    test_sentry_mtls_peer_defense()
    test_fault_tolerance_threshold_safety()
    test_stride_mitre_telemetry_alerts()
    print("================================================================================")
    print("ALL 5/5 LAB 1 VERIFICATION TESTS PASSED SUCCESSFULLY")
    print("================================================================================")


if __name__ == "__main__":
    main()
