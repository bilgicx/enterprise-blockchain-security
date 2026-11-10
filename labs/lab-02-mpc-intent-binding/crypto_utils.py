"""
Pure-Python cryptographic utilities for Lab 2:
Secp256k1 Curve arithmetic, Schnorr/ECDSA signing, and SHA-256 hashing.
Zero external pip dependencies required.
"""

import hashlib
import hmac
import secrets

# Secp256k1 Parameters
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
G = (Gx, Gy)


def inverse_mod(k: int, p: int = P) -> int:
    """Modular inverse using extended Euclidean algorithm."""
    if k == 0:
        raise ZeroDivisionError("Division by zero")
    if k < 0:
        return p - inverse_mod(-k, p)
    s, old_s = 0, 1
    t, old_t = 1, 0
    r, old_r = p, k
    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_s % p


def point_add(p1, p2):
    """Add two points on secp256k1."""
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2

    if x1 == x2 and y1 != y2:
        return None
    if x1 == x2:
        m = (3 * x1 * x1) * inverse_mod(2 * y1, P) % P
    else:
        m = (y1 - y2) * inverse_mod(x1 - x2, P) % P

    x3 = (m * m - x1 - x2) % P
    y3 = (m * (x1 - x3) - y1) % P
    return (x3, y3)


def point_mul(k: int, pt=G):
    """Scalar multiplication on secp256k1 using double-and-add."""
    if k % N == 0 or pt is None:
        return None
    res = None
    addend = pt
    while k:
        if k & 1:
            res = point_add(res, addend)
        addend = point_add(addend, addend)
        k >>= 1
    return res


def sha256_digest(data: bytes) -> bytes:
    """Standard SHA-256 helper."""
    return hashlib.sha256(data).digest()


def schnorr_sign(msg_hash: bytes, priv_key: int) -> bytes:
    """Schnorr signature on secp256k1: returns 64-byte signature (R_x || s)."""
    k = int.from_bytes(hashlib.sha256(priv_key.to_bytes(32, 'big') + msg_hash).digest(), 'big') % N
    if k == 0:
        k = 1
    R = point_mul(k, G)
    rx = R[0].to_bytes(32, 'big')
    e = int.from_bytes(hashlib.sha256(rx + msg_hash).digest(), 'big') % N
    s = (k + e * priv_key) % N
    return rx + s.to_bytes(32, 'big')


def schnorr_verify(msg_hash: bytes, pub_key, sig: bytes) -> bool:
    """Verify 64-byte Schnorr signature against public key point."""
    if len(sig) != 64 or pub_key is None:
        return False
    rx = sig[:32]
    s = int.from_bytes(sig[32:], 'big')
    if s >= N:
        return False
    e = int.from_bytes(hashlib.sha256(rx + msg_hash).digest(), 'big') % N
    
    # R = s*G - e*PubKey
    sG = point_mul(s, G)
    ePubKey = point_mul(e, pub_key)
    neg_ePubKey = (ePubKey[0], (-ePubKey[1]) % P) if ePubKey else None
    R = point_add(sG, neg_ePubKey)
    if R is None:
        return False
    return R[0].to_bytes(32, 'big') == rx
