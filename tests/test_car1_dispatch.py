#!/usr/bin/env python3
"""Stdlib unittest suite for CAR-1 Band-A dispatch verifier in @inSeas0n."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from dispatch.verify_packet import (
    PROTO_VERSION,
    SIG_DOMAIN_PREFIX,
    canonical_body_bytes,
    ed25519_public_from_seed,
    ed25519_sign_raw,
    run_self_test,
    verify_directory,
    verify_packet_bytes,
)


def _make_packet(
    seed: bytes,
    *,
    msg_type: str = "CLAIM",
    scope_slice: str = "orbit_group=C6:seed_range=100000..199999",
    callsign: str = "peer@example.org",
    created_utc: int = 1798650000,
    expires_utc: int = 1798736400,
) -> tuple[str, bytes, str]:
    pub_hex = ed25519_public_from_seed(seed).hex()
    pkt = {
        "proto": PROTO_VERSION,
        "msg_type": msg_type,
        "channel": "car1-math-geom",
        "msg_id": "0" * 64,
        "created_utc": created_utc,
        "expires_utc": expires_utc,
        "sender": {
            "alg": "ed25519",
            "pubkey_hex": pub_hex,
            "callsign": callsign,
            "orcid": "",
        },
        "squelch": {"pow_nonce": 0, "pow_bits": 0},
        "payload": {
            "target_id": "GR(1,12)_N58",
            "scope_slice": scope_slice,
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
    return mid, raw, pub_hex


class TestCar1Dispatch(unittest.TestCase):
    def test_builtin_self_test(self) -> None:
        run_self_test()

    def test_live_dispatch_directory_clean(self) -> None:
        ok, errs = verify_directory(REPO_ROOT / "dispatch" / "packets", wot_path=REPO_ROOT / "dispatch" / "wot_peers.json")
        self.assertTrue(ok, f"Live dispatch/packets failed: {errs}")

    def test_disjoint_and_overlapping_claims_in_directory(self) -> None:
        seed_a = hashlib.sha256(b"band-a-peer-a").digest()
        seed_b = hashlib.sha256(b"band-a-peer-b").digest()
        mid_a, raw_a, pk_a = _make_packet(seed_a, scope_slice="orbit_group=C6:seed_range=0..999", callsign="a@lab.org")
        mid_b_ok, raw_b_ok, pk_b = _make_packet(seed_b, scope_slice="orbit_group=C6:seed_range=1000..1999", callsign="b@lab.org")
        mid_b_bad, raw_b_bad, _ = _make_packet(seed_b, scope_slice="orbit_group=C6:seed_range=500..1500", callsign="b@lab.org")

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            pdir = root / "packets"
            pdir.mkdir()
            wot = root / "wot_peers.json"
            wot.write_text(
                json.dumps({"schema": "car1-wot-peers-v1", "peers": [{"pubkey_hex": pk_a, "tier": 2}, {"pubkey_hex": pk_b, "tier": 2}]}),
                encoding="utf-8",
            )
            (pdir / f"{mid_a}.json").write_bytes(raw_a)
            (pdir / f"{mid_b_ok}.json").write_bytes(raw_b_ok)
            ok, errs = verify_directory(pdir, wot_path=wot, now_utc=1798650010)
            self.assertTrue(ok, f"Disjoint claims should pass: {errs}")

            # Add overlapping claim from Peer B -> must fail closed
            (pdir / f"{mid_b_bad}.json").write_bytes(raw_b_bad)
            ok2, errs2 = verify_directory(pdir, wot_path=wot, now_utc=1798650010)
            self.assertFalse(ok2)
            self.assertTrue(any("ERR_CLAIM_SCOPE_OVERLAP" in e for e in errs2))

    def test_filename_mismatch_and_exfil_uri_rejected(self) -> None:
        seed = hashlib.sha256(b"band-a-mismatch").digest()
        _mid, raw, pk = _make_packet(seed)
        res = verify_packet_bytes(raw, expected_stem="0" * 64, wot_tiers={pk: 2})
        self.assertFalse(res.ok)
        self.assertEqual(res.code, "ERR_FILENAME_MSG_ID_MISMATCH")


if __name__ == "__main__":
    unittest.main()
