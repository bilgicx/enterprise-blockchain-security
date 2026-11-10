"""
Cryptographic Intent Binding Module:
Defines canonical structured intent (EIP-712 style) and FIDO2/WebAuthn hardware signing.
"""

import json
import time
from dataclasses import dataclass, asdict
from crypto_utils import sha256_digest, schnorr_sign, schnorr_verify, point_mul, G, N


@dataclass
class SettlementIntent:
    operator_id: str
    destination: str
    amount: int
    asset_id: str
    nonce: int
    expiration_timestamp: int
    chain_id: int

    def canonical_bytes(self) -> bytes:
        """Serialize into deterministic canonical JSON bytes."""
        ordered_dict = {
            "operator_id": self.operator_id,
            "destination": self.destination.lower(),
            "amount": self.amount,
            "asset_id": self.asset_id,
            "nonce": self.nonce,
            "expiration_timestamp": self.expiration_timestamp,
            "chain_id": self.chain_id
        }
        return json.dumps(ordered_dict, sort_keys=True, separators=(',', ':')).encode('utf-8')

    def intent_hash(self) -> bytes:
        """Compute 32-byte cryptographic digest of canonical intent."""
        return sha256_digest(self.canonical_bytes())


class FIDO2HardwareToken:
    """Emulates a physical FIDO2 / WebAuthn hardware token (e.g., YubiKey)."""

    def __init__(self, operator_id: str):
        self.operator_id = operator_id
        # Private key sealed inside hardware token
        self._private_key = int.from_bytes(sha256_digest(f"FIDO2_SECRET_{operator_id}".encode()), 'big') % N
        self.public_key = point_mul(self._private_key, G)

    def sign_intent(self, intent: SettlementIntent) -> bytes:
        """Physically prompt operator touch and return 64-byte signature."""
        digest = intent.intent_hash()
        return schnorr_sign(digest, self._private_key)


def verify_intent_binding(intent: SettlementIntent, signature: bytes, public_key) -> bool:
    """Verify that the hardware token signed the exact parameters of the intent."""
    if time.time() > intent.expiration_timestamp:
        return False  # Expired intent
    digest = intent.intent_hash()
    return schnorr_verify(digest, public_key, signature)
