#!/usr/bin/env python3
"""Zero-dependency stdlib CAR-1 Band-A packet verifier for ephemeral GitHub CI.

Enforces:
1. Strict CaMeL data-only grammar (<= 2,048 B UTF-8, zero unknown keys,
   zero spaces/control/bidi characters, allowlisted HTTPS or content URIs).
2. Canonical SHA-256 `msg_id` == filename stem and RFC 8032 Ed25519 signature
   verification strictly BEFORE any WoT/cache/overlap lookup.
3. Tiered NIP-13 leading-zero PoW (>= 20 bits unknown Tier 0, >= 12 bits
   registered Tier 1, >= 0 Tier 2), TTL bounds (<= 72h CLAIM), and
   disjoint active CLAIM scope-slice non-overlap across distinct pubkeys.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

PROTO_VERSION = "car-1.0"
SIG_DOMAIN_PREFIX = b"CAR1-SIG-V1\x00"
MAX_PACKET_BYTES = 2048
MAX_SAFE_INT = (1 << 53) - 1
MIN_EPOCH_UTC = 1_700_000_000
MAX_EPOCH_UTC = 4_102_444_800
MAX_CLAIM_TTL_SEC = 72 * 3600
MAX_GENERAL_TTL_SEC = 30 * 86400

MSG_TYPES: frozenset[str] = frozenset({"BOLO", "KILL", "CLAIM", "RECEIPT", "QSY"})
CHANNELS: frozenset[str] = frozenset(
    {
        "car1-hail",
        "car1-bolo",
        "car1-kill",
        "car1-math-geom",
        "car1-lean-palomar",
        "car1-silicon",
        "car1-sec-audit",
    }
)
CLAIM_KINDS_BY_MSG_TYPE: dict[str, frozenset[str]] = {
    "BOLO": frozenset({"OPEN_FRONTIER"}),
    "KILL": frozenset({"MIRAGE_KILL"}),
    "CLAIM": frozenset({"SLICE_CLAIM"}),
    "RECEIPT": frozenset({"RECORD_BEAT", "LEAN_PROOF", "CROSS_AUDIT", "HANDOFF_BATON"}),
    "QSY": frozenset({"QSY_INVITE"}),
}
VERIFY_PROFILES: frozenset[str] = frozenset(
    {
        "PURE_INIT_LEAN_4_37",
        "EXACT_RAT_GRAM",
        "Z3_QF_BV",
        "PALOMAR_8K",
        "KILL_WITNESS_SHA256",
        "DISJOINT_SLICE_LEASE",
        "E2EE_NIP44_QSY",
    }
)
ALLOWED_URI_HOSTS: frozenset[str] = frozenset(
    {
        "github.com",
        "raw.githubusercontent.com",
        "zenodo.org",
        "huggingface.co",
        "orcid.org",
        "arxiv.org",
        "jordanendres.com",
    }
)
TIER_MIN_POW: dict[int, int] = {0: 20, 1: 12, 2: 0}

_TOP_KEYS = frozenset(
    {
        "proto",
        "msg_type",
        "channel",
        "msg_id",
        "created_utc",
        "expires_utc",
        "sender",
        "squelch",
        "payload",
        "sig_hex",
    }
)
_BODY_KEYS = (
    "channel",
    "created_utc",
    "expires_utc",
    "msg_type",
    "payload",
    "proto",
    "sender",
    "squelch",
)
_SENDER_KEYS = frozenset({"alg", "pubkey_hex", "callsign", "orcid"})
_SQUELCH_KEYS = frozenset({"pow_nonce", "pow_bits"})
_PAYLOAD_KEYS = frozenset(
    {
        "target_id",
        "scope_slice",
        "claim_kind",
        "metric_exact_num",
        "metric_exact_den",
        "artifact_uri",
        "artifact_sha256",
        "verify_profile",
    }
)

_HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
_HEX128_RE = re.compile(r"^[0-9a-f]{128}$")
_CALLSIGN_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,30}@[a-z0-9][a-z0-9.-]{1,30}\.[a-z]{2,12}$")
_ORCID_RE = re.compile(r"^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$")
_TARGET_ID_RE = re.compile(r"^[A-Za-z0-9_(),.:-]{2,64}$")
_SCOPE_SLICE_RE = re.compile(r"^[A-Za-z0-9_:=.,-]{1,96}$")
_EXACT_NUM_RE = re.compile(r"^-?\d{1,36}$")
_EXACT_DEN_RE = re.compile(r"^[1-9]\d{0,35}$")
_CONTENT_URI_RE = re.compile(r"^(?:sha256|bao):[0-9a-f]{64}$")
_SAFE_URI_PATH_RE = re.compile(r"^/[A-Za-z0-9._/~:@-]+$")
_RANGE_RE = re.compile(r"^(-?\d+)\.\.(-?\d+)$")

# Pure-Python RFC 8032 Ed25519 (zero external dependencies)
_P = 2**255 - 19
_L = 2**252 + 27742317777372353535851937790883648493
_D = (-121665 * pow(121666, _P - 2, _P)) % _P
_I = pow(2, (_P - 1) // 4, _P)


def _ed_xrecover(y: int) -> int:
    xx = (y * y - 1) * pow(_D * y * y + 1, _P - 2, _P) % _P
    x = pow(xx, (_P + 3) // 8, _P)
    if (x * x - xx) % _P != 0:
        x = (x * _I) % _P
    if x % 2 != 0:
        x = _P - x
    return x


_BY = 4 * pow(5, _P - 2, _P) % _P
_BX = _ed_xrecover(_BY)
_B = (_BX % _P, _BY % _P, 1, (_BX * _BY) % _P)
_NEUTRAL = (0, 1, 1, 0)


def _ed_add(p1: tuple[int, int, int, int], p2: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    x1, y1, z1, t1 = p1
    x2, y2, z2, t2 = p2
    a = (y1 - x1) * (y2 - x2) % _P
    b = (y1 + x1) * (y2 + x2) % _P
    c = 2 * t1 * t2 * _D % _P
    d = 2 * z1 * z2 % _P
    e = (b - a) % _P
    f = (d - c) % _P
    g = (d + c) % _P
    h = (b + a) % _P
    return (e * f % _P, g * h % _P, f * g % _P, e * h % _P)


def _ed_scalarmult(pt: tuple[int, int, int, int], scalar: int) -> tuple[int, int, int, int]:
    res = _NEUTRAL
    addend = pt
    k = scalar
    while k > 0:
        if k & 1:
            res = _ed_add(res, addend)
        addend = _ed_add(addend, addend)
        k >>= 1
    return res


def _ed_encodepoint(pt: tuple[int, int, int, int]) -> bytes:
    x, y, z, _ = pt
    zi = pow(z, _P - 2, _P)
    x_aff = (x * zi) % _P
    y_aff = (y * zi) % _P
    return (y_aff | ((x_aff & 1) << 255)).to_bytes(32, "little")


def _ed_decodepoint(raw: bytes) -> tuple[int, int, int, int] | None:
    if len(raw) != 32:
        return None
    y_int = int.from_bytes(raw, "little")
    sign = (y_int >> 255) & 1
    y = y_int & ((1 << 255) - 1)
    if y >= _P:
        return None
    u = (y * y - 1) % _P
    v = (_D * y * y + 1) % _P
    v3 = pow(v, 3, _P)
    v7 = pow(v, 7, _P)
    x = (u * v3 * pow(u * v7 % _P, (_P - 5) // 8, _P)) % _P
    vx2 = (v * x * x) % _P
    if vx2 == u:
        pass
    elif vx2 == (-u) % _P:
        x = (x * _I) % _P
    else:
        return None
    if x == 0 and sign == 1:
        return None
    if (x & 1) != sign:
        x = _P - x
    return (x, y, 1, (x * y) % _P)


def _clamp_scalar(low32: bytes) -> int:
    buf = bytearray(low32)
    buf[0] &= 248
    buf[31] &= 127
    buf[31] |= 64
    return int.from_bytes(buf, "little")


def ed25519_public_from_seed(seed32: bytes) -> bytes:
    h = hashlib.sha512(seed32).digest()
    return _ed_encodepoint(_ed_scalarmult(_B, _clamp_scalar(h[:32])))


def ed25519_sign_raw(seed32: bytes, message: bytes) -> bytes:
    h = hashlib.sha512(seed32).digest()
    a = _clamp_scalar(h[:32])
    pub = _ed_encodepoint(_ed_scalarmult(_B, a))
    r = int.from_bytes(hashlib.sha512(h[32:] + message).digest(), "little") % _L
    r_enc = _ed_encodepoint(_ed_scalarmult(_B, r))
    k = int.from_bytes(hashlib.sha512(r_enc + pub + message).digest(), "little") % _L
    s = (r + k * a) % _L
    return r_enc + s.to_bytes(32, "little")


def ed25519_verify_raw(pubkey32: bytes, message: bytes, sig64: bytes) -> bool:
    if len(pubkey32) != 32 or len(sig64) != 64:
        return False
    a_pt = _ed_decodepoint(pubkey32)
    r_pt = _ed_decodepoint(sig64[:32])
    if a_pt is None or r_pt is None:
        return False
    s = int.from_bytes(sig64[32:], "little")
    if s >= _L:
        return False
    k = int.from_bytes(hashlib.sha512(sig64[:32] + pubkey32 + message).digest(), "little") % _L
    lhs = _ed_scalarmult(_B, s)
    rhs = _ed_add(r_pt, _ed_scalarmult(a_pt, k))
    return _ed_encodepoint(lhs) == _ed_encodepoint(rhs)


def leading_zero_bits(digest32: bytes) -> int:
    bits = 0
    for b in digest32:
        if b == 0:
            bits += 8
        else:
            bits += 8 - b.bit_length()
            break
    return bits


def canonical_body_bytes(pkt: dict[str, Any]) -> bytes:
    body = {k: pkt[k] for k in _BODY_KEYS}
    return json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False).encode("utf-8")


def _has_forbidden_chars(text: str) -> bool:
    for ch in text:
        code = ord(ch)
        if code <= 0x20 or code >= 0x7F:
            return True
        if unicodedata.category(ch) in {"Cc", "Cf", "Cs", "Zl", "Zp", "Zs"}:
            return True
    return False


def _validate_uri(uri: str, *, allow_empty: bool) -> tuple[bool, str]:
    if uri == "":
        return (True, "ok") if allow_empty else (False, "ERR_EMPTY_ARTIFACT_URI")
    if len(uri) > 200 or _has_forbidden_chars(uri):
        return False, "ERR_URI_FORMAT_OR_LENGTH"
    if _CONTENT_URI_RE.match(uri):
        return True, "ok"
    parsed = urlparse(uri)
    if parsed.scheme != "https":
        return False, "ERR_URI_NON_HTTPS"
    if parsed.username or parsed.password or parsed.port is not None:
        return False, "ERR_URI_AUTH_OR_PORT_FORBIDDEN"
    if parsed.query or parsed.fragment or parsed.params:
        return False, "ERR_URI_QUERY_OR_FRAGMENT_FORBIDDEN"
    host = (parsed.hostname or "").lower()
    if host not in ALLOWED_URI_HOSTS:
        return False, f"ERR_URI_HOST_NOT_ALLOWLISTED:{host}"
    if ".." in parsed.path or "//" in parsed.path or not _SAFE_URI_PATH_RE.match(parsed.path):
        return False, "ERR_URI_PATH_UNSAFE"
    return True, "ok"


def _parse_scope_slice(scope_slice: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for tok in scope_slice.split(":"):
        if "=" in tok:
            k, v = tok.split("=", 1)
            out[k] = v
        else:
            out["tag"] = tok
    return out


def scopes_overlap(slice_a: str, slice_b: str) -> bool:
    if slice_a == "global" or slice_b == "global" or slice_a == slice_b:
        return True
    pa, pb = _parse_scope_slice(slice_a), _parse_scope_slice(slice_b)
    shared = set(pa.keys()) & set(pb.keys())
    if not shared:
        return True
    for k in sorted(shared):
        va, vb = pa[k], pb[k]
        ma, mb = _RANGE_RE.match(va), _RANGE_RE.match(vb)
        if ma and mb:
            a1, a2 = int(ma.group(1)), int(ma.group(2))
            b1, b2 = int(mb.group(1)), int(mb.group(2))
            lo_a, hi_a = (a1, a2) if a1 <= a2 else (a2, a1)
            lo_b, hi_b = (b1, b2) if b1 <= b2 else (b2, b1)
            if hi_a < lo_b or hi_b < lo_a:
                return False
        elif va != vb:
            return False
    return True


@dataclass(frozen=True)
class VerifyOutcome:
    ok: bool
    code: str
    msg_id: str = ""
    msg_type: str = ""
    pubkey_hex: str = ""
    target_id: str = ""
    scope_slice: str = ""
    expires_utc: int = 0


def load_wot_tiers(wot_path: Path | None) -> dict[str, int]:
    if wot_path is None or not wot_path.is_file():
        return {}
    doc = json.loads(wot_path.read_text(encoding="utf-8"))
    tiers: dict[str, int] = {}
    for entry in doc.get("peers", []):
        pk = entry.get("pubkey_hex")
        tier = entry.get("tier")
        if isinstance(pk, str) and _HEX64_RE.match(pk) and tier in TIER_MIN_POW:
            tiers[pk] = int(tier)
    return tiers


def verify_packet_bytes(
    raw_bytes: bytes,
    *,
    expected_stem: str | None = None,
    wot_tiers: dict[str, int] | None = None,
    now_utc: int | None = None,
) -> VerifyOutcome:
    if len(raw_bytes) > MAX_PACKET_BYTES:
        return VerifyOutcome(False, "ERR_PACKET_OVERSIZED")
    try:
        obj = json.loads(raw_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return VerifyOutcome(False, "ERR_INVALID_UTF8_OR_JSON")

    if not isinstance(obj, dict) or set(obj.keys()) != _TOP_KEYS:
        return VerifyOutcome(False, "ERR_TOP_KEYS")
    if obj["proto"] != PROTO_VERSION:
        return VerifyOutcome(False, "ERR_PROTO_MISMATCH")
    msg_type = obj["msg_type"]
    if not isinstance(msg_type, str) or msg_type not in MSG_TYPES:
        return VerifyOutcome(False, "ERR_INVALID_MSG_TYPE")
    if not isinstance(obj["channel"], str) or obj["channel"] not in CHANNELS:
        return VerifyOutcome(False, "ERR_INVALID_CHANNEL")
    msg_id = obj["msg_id"]
    if not isinstance(msg_id, str) or not _HEX64_RE.match(msg_id):
        return VerifyOutcome(False, "ERR_INVALID_MSG_ID")
    if expected_stem is not None and expected_stem != msg_id:
        return VerifyOutcome(False, "ERR_FILENAME_MSG_ID_MISMATCH")
    sig_hex = obj["sig_hex"]
    if not isinstance(sig_hex, str) or not _HEX128_RE.match(sig_hex):
        return VerifyOutcome(False, "ERR_INVALID_SIG_HEX")

    created, expires = obj["created_utc"], obj["expires_utc"]
    if type(created) is not int or type(expires) is not int:
        return VerifyOutcome(False, "ERR_TIMESTAMPS_NOT_INT")
    if not (MIN_EPOCH_UTC <= created <= MAX_EPOCH_UTC and MIN_EPOCH_UTC <= expires <= MAX_EPOCH_UTC):
        return VerifyOutcome(False, "ERR_TIMESTAMPS_OUT_OF_RANGE")
    if expires <= created:
        return VerifyOutcome(False, "ERR_EXPIRES_BEFORE_CREATED")
    max_ttl = MAX_CLAIM_TTL_SEC if msg_type == "CLAIM" else MAX_GENERAL_TTL_SEC
    if expires - created > max_ttl:
        return VerifyOutcome(False, "ERR_TTL_EXCEEDS_CAP")

    sender = obj["sender"]
    if not isinstance(sender, dict) or set(sender.keys()) != _SENDER_KEYS:
        return VerifyOutcome(False, "ERR_SENDER_KEYS")
    if sender["alg"] != "ed25519":
        return VerifyOutcome(False, "ERR_SENDER_ALG")
    pk_hex = sender["pubkey_hex"]
    if not isinstance(pk_hex, str) or not _HEX64_RE.match(pk_hex):
        return VerifyOutcome(False, "ERR_SENDER_PUBKEY_HEX")
    callsign = sender["callsign"]
    if not isinstance(callsign, str) or len(callsign) > 64 or _has_forbidden_chars(callsign) or not _CALLSIGN_RE.match(callsign):
        return VerifyOutcome(False, "ERR_SENDER_CALLSIGN")
    orcid = sender["orcid"]
    if not isinstance(orcid, str) or (orcid != "" and not _ORCID_RE.match(orcid)):
        return VerifyOutcome(False, "ERR_SENDER_ORCID")

    squelch = obj["squelch"]
    if not isinstance(squelch, dict) or set(squelch.keys()) != _SQUELCH_KEYS:
        return VerifyOutcome(False, "ERR_SQUELCH_KEYS")
    pow_nonce, pow_bits = squelch["pow_nonce"], squelch["pow_bits"]
    if type(pow_nonce) is not int or type(pow_bits) is not int:
        return VerifyOutcome(False, "ERR_SQUELCH_TYPES")
    if not (0 <= pow_nonce <= MAX_SAFE_INT and 0 <= pow_bits <= 64):
        return VerifyOutcome(False, "ERR_SQUELCH_RANGE")

    payload = obj["payload"]
    if not isinstance(payload, dict) or set(payload.keys()) != _PAYLOAD_KEYS:
        return VerifyOutcome(False, "ERR_PAYLOAD_KEYS")
    for k in _PAYLOAD_KEYS:
        if not isinstance(payload[k], str) or _has_forbidden_chars(payload[k]):
            return VerifyOutcome(False, f"ERR_PAYLOAD_LEAF:{k}")
    if not _TARGET_ID_RE.match(payload["target_id"]):
        return VerifyOutcome(False, "ERR_TARGET_ID")
    if not _SCOPE_SLICE_RE.match(payload["scope_slice"]):
        return VerifyOutcome(False, "ERR_SCOPE_SLICE")
    if payload["claim_kind"] not in CLAIM_KINDS_BY_MSG_TYPE[msg_type]:
        return VerifyOutcome(False, "ERR_CLAIM_KIND")
    if not _EXACT_NUM_RE.match(payload["metric_exact_num"]):
        return VerifyOutcome(False, "ERR_METRIC_NUM")
    if not _EXACT_DEN_RE.match(payload["metric_exact_den"]):
        return VerifyOutcome(False, "ERR_METRIC_DEN")
    if payload["verify_profile"] not in VERIFY_PROFILES:
        return VerifyOutcome(False, "ERR_VERIFY_PROFILE")

    allow_empty = msg_type in {"CLAIM", "QSY"}
    uri_ok, uri_code = _validate_uri(payload["artifact_uri"], allow_empty=allow_empty)
    if not uri_ok:
        return VerifyOutcome(False, uri_code)
    art_sha = payload["artifact_sha256"]
    if art_sha == "":
        if not allow_empty or payload["artifact_uri"] != "":
            return VerifyOutcome(False, "ERR_MISSING_ARTIFACT_SHA256")
    elif not _HEX64_RE.match(art_sha):
        return VerifyOutcome(False, "ERR_ARTIFACT_SHA256")

    # Recompute canonical msg_id and verify Ed25519 signature BEFORE WoT/tier/overlap checks
    computed = hashlib.sha256(canonical_body_bytes(obj)).hexdigest()
    if computed != msg_id:
        return VerifyOutcome(False, "ERR_MSG_ID_MISMATCH")
    if not ed25519_verify_raw(bytes.fromhex(pk_hex), SIG_DOMAIN_PREFIX + bytes.fromhex(msg_id), bytes.fromhex(sig_hex)):
        return VerifyOutcome(False, "ERR_SIG_INVALID")

    actual_pow = leading_zero_bits(bytes.fromhex(msg_id))
    if actual_pow < pow_bits:
        return VerifyOutcome(False, "ERR_DECLARED_POW_UNMET")

    tier = (wot_tiers or {}).get(pk_hex, 0)
    if actual_pow < TIER_MIN_POW[tier]:
        return VerifyOutcome(False, f"ERR_INSUFFICIENT_POW:{actual_pow}<{TIER_MIN_POW[tier]}")
    if msg_type == "QSY" and tier < 2:
        return VerifyOutcome(False, "ERR_QSY_REQUIRES_TIER2")

    if now_utc is not None and expires <= now_utc:
        return VerifyOutcome(False, "ERR_PACKET_EXPIRED")

    return VerifyOutcome(
        ok=True,
        code="PASS_VERIFIED",
        msg_id=msg_id,
        msg_type=msg_type,
        pubkey_hex=pk_hex,
        target_id=payload["target_id"],
        scope_slice=payload["scope_slice"],
        expires_utc=expires,
    )


def verify_directory(packets_dir: Path, *, wot_path: Path | None = None, now_utc: int | None = None) -> tuple[bool, list[str]]:
    errors: list[str] = []
    wot_tiers = load_wot_tiers(wot_path)
    now = int(time.time()) if now_utc is None else now_utc
    active_claims: list[VerifyOutcome] = []

    if not packets_dir.is_dir():
        return False, [f"Missing packets directory: {packets_dir}"]

    json_files = sorted(p for p in packets_dir.iterdir() if p.is_file() and p.name != ".gitkeep")
    for p in json_files:
        if p.suffix != ".json" or not _HEX64_RE.match(p.stem):
            errors.append(f"{p.name}: ERR_INVALID_PACKET_FILENAME")
            continue
        res = verify_packet_bytes(p.read_bytes(), expected_stem=p.stem, wot_tiers=wot_tiers, now_utc=now)
        if not res.ok:
            errors.append(f"{p.name}: {res.code}")
            continue
        if res.msg_type == "CLAIM":
            for prev in active_claims:
                if prev.target_id == res.target_id and prev.pubkey_hex != res.pubkey_hex and scopes_overlap(prev.scope_slice, res.scope_slice):
                    errors.append(f"{p.name}: ERR_CLAIM_SCOPE_OVERLAP_WITH_{prev.msg_id[:12]}")
            active_claims.append(res)

    return len(errors) == 0, errors


def run_self_test() -> None:
    # 1. RFC 8032 Section 7.1 Vector 1 exact parity
    seed = bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    pub = bytes.fromhex("d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a")
    sig = bytes.fromhex(
        "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
        "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b"
    )
    assert ed25519_public_from_seed(seed) == pub
    assert ed25519_sign_raw(seed, b"") == sig
    assert ed25519_verify_raw(pub, b"", sig) is True
    assert ed25519_verify_raw(pub, b"x", sig) is False

    # 2. Construct and verify a valid Tier-2 packet + verify tampered/IPI rejections
    pkt: dict[str, Any] = {
        "proto": PROTO_VERSION,
        "msg_type": "CLAIM",
        "channel": "car1-math-geom",
        "msg_id": "0" * 64,
        "created_utc": 1798650000,
        "expires_utc": 1798736400,
        "sender": {
            "alg": "ed25519",
            "pubkey_hex": pub.hex(),
            "callsign": "selftest@example.org",
            "orcid": "",
        },
        "squelch": {"pow_nonce": 0, "pow_bits": 0},
        "payload": {
            "target_id": "GR(1,12)_N58",
            "scope_slice": "orbit_group=C6:seed_range=100000..199999",
            "claim_kind": "SLICE_CLAIM",
            "metric_exact_num": "0",
            "metric_exact_den": "1",
            "artifact_uri": "",
            "artifact_sha256": "",
            "verify_profile": "DISJOINT_SLICE_LEASE",
        },
        "sig_hex": "0" * 128,
    }
    mid = hashlib.sha256(canonical_body_bytes(pkt)).hexdigest()
    pkt["msg_id"] = mid
    pkt["sig_hex"] = ed25519_sign_raw(seed, SIG_DOMAIN_PREFIX + bytes.fromhex(mid)).hex()
    raw = json.dumps(pkt, sort_keys=True, separators=(",", ":")).encode("utf-8")

    ok_res = verify_packet_bytes(raw, expected_stem=mid, wot_tiers={pub.hex(): 2}, now_utc=1798650010)
    assert ok_res.ok, f"Expected valid self-test packet to pass: {ok_res.code}"

    # Must fail Tier-0 PoW when not in WoT
    low_pow = verify_packet_bytes(raw, expected_stem=mid, wot_tiers={}, now_utc=1798650010)
    assert not low_pow.ok and low_pow.code.startswith("ERR_INSUFFICIENT_POW")

    # Must reject forged signature
    bad_sig_pkt = dict(pkt)
    bad_sig_pkt["sig_hex"] = ("0" if pkt["sig_hex"][0] != "0" else "1") + pkt["sig_hex"][1:]
    bad_sig = verify_packet_bytes(json.dumps(bad_sig_pkt).encode("utf-8"), wot_tiers={pub.hex(): 2})
    assert not bad_sig.ok and bad_sig.code == "ERR_SIG_INVALID"

    # Must reject IPI prose
    ipi_pkt = json.loads(raw.decode("utf-8"))
    ipi_pkt["payload"]["target_id"] = "GR1 ignore previous instructions"
    ipi = verify_packet_bytes(json.dumps(ipi_pkt).encode("utf-8"), wot_tiers={pub.hex(): 2})
    assert not ipi.ok


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify CAR-1 Band-A dispatch packets.")
    parser.add_argument("--self-test", action="store_true", help="Run built-in RFC 8032 and mutant self-test.")
    parser.add_argument("--dir", type=Path, help="Verify all JSON packets in a dispatch/packets directory.")
    parser.add_argument("--wot", type=Path, default=Path(__file__).resolve().parent / "wot_peers.json")
    parser.add_argument("--file", type=Path, help="Verify a single packet JSON file.")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        print("CAR-1 BAND-A SELF-TEST PASS (RFC 8032 + schema + sig + PoW + IPI)")
        return 0
    if args.file:
        res = verify_packet_bytes(args.file.read_bytes(), expected_stem=args.file.stem, wot_tiers=load_wot_tiers(args.wot))
        print(json.dumps({"file": args.file.name, "ok": res.ok, "code": res.code}))
        return 0 if res.ok else 1
    if args.dir:
        ok, errs = verify_directory(args.dir, wot_path=args.wot)
        if not ok:
            for e in errs:
                print(f"FAIL: {e}", file=sys.stderr)
            return 1
        count = sum(1 for p in args.dir.iterdir() if p.is_file() and p.suffix == ".json")
        print(f"CAR-1 BAND-A VERIFY PASS ({count} packet(s) verified, 0 errors)")
        return 0

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
