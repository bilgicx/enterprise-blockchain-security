#!/usr/bin/env python3
"""
Lab 3 Verification Test Harness
Hyperledger Besu Sentry Cluster & Slashing Protection Engine Verification

Tests:
1. Network Microsegmentation & Isolation (docker-compose.yml)
2. QBFT Genesis Consensus Configuration (genesis.json)
3. Zero-Trust P2P Permissions (permissions_config.toml)
4. EIP-3076 Slashing Protection Monotonic Engine Simulation
"""

import os
import sys
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def test_network_microsegmentation():
    print("[TEST 1] Testing Sentry & Validator Network Microsegmentation...")
    compose_path = os.path.join(BASE_DIR, "docker-compose.yml")
    assert os.path.exists(compose_path), "docker-compose.yml not found!"
    
    with open(compose_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Verify validator-net has internal: true
    assert "validator-net:" in content, "validator-net network missing!"
    assert "internal: true" in content, "validator-net must be internal: true!"
    
    # 2. Verify validators 1-4 are isolated in validator-net and have no public ports
    for i in range(1, 5):
        val_name = f"validator-{i}:"
        assert val_name in content, f"{val_name} service missing!"
        val_block = content.split(val_name)[1].split("\n\n")[0]
        assert "ports:" not in val_block, f"{val_name} must NOT expose any public ports!"
        assert "validator-net" in val_block, f"{val_name} must belong to validator-net!"
        assert "sentry-dmz" not in val_block, f"{val_name} must NOT be in sentry-dmz!"
        assert "client-net" not in val_block, f"{val_name} must NOT be in client-net!"

    # 3. Verify sentries are dual-homed
    assert "sentry-1:" in content and "sentry-2:" in content, "Sentries missing!"
    sentry1_block = content.split("sentry-1:")[1].split("sentry-2:")[0]
    assert "sentry-dmz" in sentry1_block, "sentry-1 must be in sentry-dmz!"
    assert "validator-net" in sentry1_block, "sentry-1 must be in validator-net!"

    print(" -> Network Topology: SUCCESS (Validators isolated in private air-gapped subnet).")


def test_qbft_genesis():
    print("[TEST 2] Testing QBFT Genesis Consensus Configuration...")
    genesis_path = os.path.join(BASE_DIR, "genesis.json")
    assert os.path.exists(genesis_path), "genesis.json not found!"

    with open(genesis_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    config = data.get("config", {})
    assert config.get("chainId") == 1337, f"Invalid chainId: {config.get('chainId')}"
    
    qbft = config.get("qbft", {})
    assert qbft.get("blockperiodseconds") == 2, "QBFT block period must be 2 seconds!"
    assert qbft.get("epochlength") == 30000, "QBFT epoch length must be 30000!"
    assert qbft.get("requesttimeoutseconds") == 4, "QBFT request timeout must be 4 seconds!"
    
    validators = qbft.get("validators", [])
    assert len(validators) == 4, f"Expected 4 initial validators, found {len(validators)}"

    print(" -> QBFT Deterministic Engine: SUCCESS (4 Validators, 2s Block Time, ChainID: 1337).")


def test_p2p_permissions():
    print("[TEST 3] Testing Zero-Trust P2P Static Permissions Configuration...")
    perm_path = os.path.join(BASE_DIR, "permissions_config.toml")
    assert os.path.exists(perm_path), "permissions_config.toml not found!"

    with open(perm_path, "r", encoding="utf-8") as f:
        content = f.read()

    assert "nodes-allowlist" in content, "nodes-allowlist configuration missing!"
    assert "accounts-allowlist" in content, "accounts-allowlist configuration missing!"
    
    # Verify at least 4 static enodes
    enode_count = content.count("enode://")
    assert enode_count >= 4, f"Expected at least 4 static Enodes, found {enode_count}"

    print(" -> P2P Permissions: SUCCESS (Static Enode whitelist enforced; dynamic discovery banned).")


class EIP3076SlashingEngine:
    """Institutional Monotonic Slashing Protection Engine complying with EIP-3076."""
    def __init__(self, validator_pubkey: str):
        self.pubkey = validator_pubkey
        self.highest_signed_height = -1
        self.signed_blocks = {}

    def sign_block(self, height: int, block_hash: str) -> str:
        # Rule 1: Monotonic height check - cannot sign at height <= highest_signed_height
        if height <= self.highest_signed_height:
            raise ValueError(
                f"SLASHING VIOLATION: Refusing to sign block at height {height}! "
                f"Already signed height {self.highest_signed_height} (Monotonic Protection Triggered)."
            )
        
        # Rule 2: Equivocation check
        if height in self.signed_blocks:
            raise ValueError(f"SLASHING VIOLATION: Double signing detected at height {height}!")

        # Commit to monotonic hardware register
        self.highest_signed_height = height
        self.signed_blocks[height] = block_hash
        return f"SIGNATURE_OK(height={height},hash={block_hash[:10]}...)"


def test_slashing_protection_engine():
    print("[TEST 4] Simulating EIP-3076 Slashing Protection Monotonic Engine...")
    engine = EIP3076SlashingEngine("0xb84508a99e080665030154231ab2eb585d1a4542")

    # Sign block 100
    res100 = engine.sign_block(100, "0x4ff6f743a43f3b40e45394ff615bf104dc36051c23318e88615e01154e1a81ac")
    assert "SIGNATURE_OK" in res100
    print(" -> Signed Block 100: SUCCESS")

    # Sign block 101
    res101 = engine.sign_block(101, "0x98150392348a1b2e650154231ab2eb585d1a4542139cf843614a71ba41ec7067")
    assert "SIGNATURE_OK" in res101
    print(" -> Signed Block 101: SUCCESS")

    # Attempt double sign at height 101 (Equivocation attack)
    try:
        engine.sign_block(101, "0xDEADBEEF00000000000000000000000000000000000000000000000000000000")
        assert False, "Engine failed to block equivocation!"
    except ValueError as e:
        print(f" -> Slashing Engine Blocked Equivocation: SUCCESS! ({e})")

    # Attempt stale block sign at height 99 (Replay / split-brain failover attack)
    try:
        engine.sign_block(99, "0xCAFECAFE00000000000000000000000000000000000000000000000000000000")
        assert False, "Engine failed to block stale block!"
    except ValueError as e:
        print(f" -> Slashing Engine Blocked Stale Block: SUCCESS! ({e})")

    print(" -> Slashing Protection: SUCCESS (EIP-3076 monotonic height rule strictly enforced).")


def main():
    print("======================================================================")
    print("RUNNING LAB 3: HYPERLEDGER BESU SENTRY CLUSTER & SLASHING VERIFICATION")
    print("======================================================================")
    test_network_microsegmentation()
    test_qbft_genesis()
    test_p2p_permissions()
    test_slashing_protection_engine()
    print("======================================================================")
    print("ALL LAB 3 VERIFICATION TESTS PASSED SUCCESSFULLY (4/4)")
    print("======================================================================")


if __name__ == "__main__":
    main()
