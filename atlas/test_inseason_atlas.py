#!/usr/bin/env python3
"""Stdlib-only test suite for inseason_atlas.py (CLI, BM25 ranking, lazy theorems, MCP stdio)."""
from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path
from typing import Any

ATLAS_DIR = Path(__file__).resolve().parent
REPO_ROOT = ATLAS_DIR.parent
if str(ATLAS_DIR) not in sys.path:
    sys.path.insert(0, str(ATLAS_DIR))

import inseason_atlas as atlas


def _frame_content_length(msg: dict[str, Any]) -> bytes:
    body = json.dumps(msg, separators=(",", ":")).encode("utf-8")
    return f"Content-Length: {len(body)}\r\n\r\n".encode("ascii") + body


def _read_all_content_length(raw: bytes) -> list[dict[str, Any]]:
    stream = io.BytesIO(raw)
    out: list[dict[str, Any]] = []
    while True:
        msg, _ = atlas._read_mcp_message(stream)
        if msg is None:
            break
        out.append(msg)
    return out


class TestInseasonAtlas(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.data_dir = REPO_ROOT

    def test_tier1_eager_and_tier2_strictly_lazy(self) -> None:
        store = atlas.AtlasStore(data_dir=self.data_dir)
        cat = json.loads((self.data_dir / "catalog.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(store.repos), 26)
        self.assertEqual(len(store.repos), len(cat["repos"]))
        self.assertFalse(store.theorems_loaded)

        # Tier-1 operations must NEVER load theorems.json
        s = store.search("GFNI Golay Leech", limit=5)
        self.assertGreaterEqual(s["total_matches"], 2)
        top_repos = [r["repo"] for r in s["results"] if r["kind"] == "repo"]
        self.assertIn("Cone-RaBitQ", top_repos[:2])
        self.assertFalse(store.theorems_loaded)

        rep = store.get_repo("SphereLUT")
        self.assertEqual(rep["repo"], "SphereLUT")
        self.assertEqual(rep["pillar"], "silicon")
        self.assertTrue(rep["version_doi"].startswith("10.5281/zenodo."))
        self.assertFalse(store.theorems_loaded)

        lin = store.get_lineage("lattice-simd")
        self.assertEqual(lin["repo"], "lattice-simd")
        self.assertTrue(any(e["from"] == "lattice-quantizer-records" for e in lin["upstream"]))
        self.assertTrue(any(e["to"] == "SphereLUT" for e in lin["downstream"]))
        self.assertFalse(store.theorems_loaded)

        vcmd = store.get_verify_cmd("dred-egglog")
        self.assertIn("go test", vcmd["verify_cmd"])
        self.assertFalse(store.theorems_loaded)

        # Theorem lookup triggers lazy Tier-2 load
        thms = store.search_theorems("Kerdock", repo="SphereLUT", limit=10)
        self.assertTrue(store.theorems_loaded)
        self.assertGreater(thms["total_indexed"], 1000)
        self.assertGreaterEqual(len(thms["matches"]), 1)
        for m in thms["matches"]:
            self.assertEqual(m["repo"], "SphereLUT")
            self.assertEqual(m["tier"], "Init")
            self.assertTrue(m["permalink"].startswith("https://github.com/inSeas0n/SphereLUT/blob/main/"))
            self.assertRegex(m["permalink"], r"#L\d+$")

    def test_bm25_filters_and_honest_kills(self) -> None:
        store = atlas.AtlasStore(data_dir=self.data_dir)
        res_geo = store.search("Delsarte packing", pillar="geometry", limit=5)
        self.assertTrue(res_geo["results"])
        self.assertTrue(all(r["pillar"] == "geometry" for r in res_geo["results"]))

        res_z3 = store.search("egglog", tier="Z3_SMT", limit=5)
        self.assertTrue(res_z3["results"])
        self.assertEqual(res_z3["results"][0]["repo"], "dred-egglog")

        res_kill = store.search("HARD_KILL Heyting", limit=5)
        self.assertTrue(any(r["kind"] == "honest_kill" for r in res_kill["results"]))

    def test_theorems_mathlib4_and_no_negative_controls(self) -> None:
        store = atlas.AtlasStore(data_dir=self.data_dir)
        res = store.search_theorems("Directed", tier="Mathlib4", limit=10)
        self.assertGreaterEqual(len(res["matches"]), 1)
        for m in res["matches"]:
            self.assertEqual(m["tier"], "Mathlib4")
            self.assertNotIn("/neg/", m["path"].lower())
            self.assertNotIn("Neg.lean", m["path"])

    def test_cli_subcommands(self) -> None:
        def run_cli(*argv: str) -> tuple[int, str]:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = atlas.main(["--data-dir", str(self.data_dir), *argv])
            return rc, buf.getvalue()

        rc, out = run_cli("self-test", "--json")
        self.assertEqual(rc, 0)
        self.assertTrue(json.loads(out)["ok"])

        rc, out = run_cli("search", "MIMO radar QPSK", "--pillar", "geometry", "--limit", "3", "--json")
        self.assertEqual(rc, 0)
        data = json.loads(out)
        self.assertEqual(data["results"][0]["repo"], "probe-codebook-frontier")

        rc, out = run_cli("theorems", "parseval", "--repo", "probe-codebook-frontier", "--limit", "5", "--json")
        self.assertEqual(rc, 0)
        tdata = json.loads(out)
        self.assertGreaterEqual(len(tdata["matches"]), 1)
        self.assertIn("#L", tdata["matches"][0]["permalink"])

        rc, out = run_cli("repo", "complex-projective-frontier", "--json")
        self.assertEqual(rc, 0)
        rdata = json.loads(out)
        self.assertEqual(rdata["repo"], "complex-projective-frontier")

        rc, out = run_cli("lineage", "--json")
        self.assertEqual(rc, 0)
        self.assertGreaterEqual(len(json.loads(out)["edges"]), 17)

        rc, out = run_cli("verify-cmd", "Cone-RaBitQ")
        self.assertEqual(rc, 0)
        self.assertIn("pytest", out)

    def test_llms_full_and_catalog_cross_invariants(self) -> None:
        store = atlas.AtlasStore(data_dir=self.data_dir)
        cat_md = (self.data_dir / "docs" / "CATALOG.md").read_text(encoding="utf-8")
        llms_full = self.data_dir / "llms-full.txt"
        llms_full_txt = llms_full.read_text(encoding="utf-8") if llms_full.is_file() else ""
        for r in store.repos:
            self.assertIn(r["repo"], cat_md)
            if llms_full_txt:
                self.assertIn(r["repo"], llms_full_txt)

    def test_mcp_stdio_ndjson_roundtrip_live_subprocess(self) -> None:
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "unittest", "version": "1.0"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "atlas_search", "arguments": {"query": "SphereLUT K(4)", "limit": 3}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "atlas_get_repo", "arguments": {"repo": "Cone-RaBitQ"}}},
            {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "atlas_lineage", "arguments": {"repo": "SphereLUT"}}},
            {"jsonrpc": "2.0", "id": 6, "method": "tools/call", "params": {"name": "atlas_search_theorems", "arguments": {"query": "dual", "repo": "SphereLUT", "limit": 5}}},
        ]
        wire = "".join(json.dumps(m) + "\n" for m in requests).encode("utf-8")
        proc = subprocess.run(
            [sys.executable, str(ATLAS_DIR / "inseason_atlas.py"), "--data-dir", str(self.data_dir), "mcp"],
            input=wire,
            capture_output=True,
            timeout=15,
            check=True,
        )
        lines = [ln for ln in proc.stdout.decode("utf-8").splitlines() if ln.strip()]
        self.assertEqual(len(lines), 6)  # notification emits no response
        resps = {json.loads(ln)["id"]: json.loads(ln) for ln in lines}

        self.assertEqual(resps[1]["result"]["serverInfo"]["name"], "inseason-atlas")
        tools = resps[2]["result"]["tools"]
        tool_names = [t["name"] for t in tools]
        self.assertEqual(tool_names, ["atlas_search", "atlas_search_theorems", "atlas_get_repo", "atlas_lineage"])
        self.assertTrue(all(t["annotations"]["readOnlyHint"] is True for t in tools))

        for call_id in (3, 4, 5, 6):
            r = resps[call_id]["result"]
            self.assertFalse(r["isError"])
            txt = r["content"][0]["text"]
            self.assertLessEqual(len(txt), atlas.MCP_MAX_RESPONSE_CHARS)
            parsed = json.loads(txt)
            self.assertIsInstance(parsed, dict)

        search_payload = json.loads(resps[3]["result"]["content"][0]["text"])
        self.assertEqual(search_payload["results"][0]["repo"], "SphereLUT")
        thm_payload = json.loads(resps[6]["result"]["content"][0]["text"])
        self.assertGreaterEqual(len(thm_payload["matches"]), 1)
        self.assertIn("https://github.com/inSeas0n/SphereLUT/blob/main/", thm_payload["matches"][0]["permalink"])

    def test_mcp_stdio_content_length_framing(self) -> None:
        store = atlas.AtlasStore(data_dir=self.data_dir)
        wire = b"".join(
            [
                _frame_content_length({"jsonrpc": "2.0", "id": 10, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}}),
                _frame_content_length({"jsonrpc": "2.0", "id": 11, "method": "ping"}),
                _frame_content_length({"jsonrpc": "2.0", "id": 12, "method": "tools/call", "params": {"name": "atlas_search_theorems", "arguments": {"query": "gauss", "repo": "complex-projective-frontier", "limit": 3}}}),
                _frame_content_length({"jsonrpc": "2.0", "id": 13, "method": "unknown/method"}),
            ]
        )
        out = io.BytesIO()
        rc = atlas.serve_mcp_stdio(store, io.BytesIO(wire), out)
        self.assertEqual(rc, 0)
        raw_out = out.getvalue()
        self.assertTrue(raw_out.startswith(b"Content-Length:"))
        msgs = _read_all_content_length(raw_out)
        self.assertEqual([m["id"] for m in msgs], [10, 11, 12, 13])
        self.assertEqual(msgs[0]["result"]["protocolVersion"], "2024-11-05")
        self.assertEqual(msgs[1]["result"], {})
        self.assertFalse(msgs[2]["result"]["isError"])
        self.assertEqual(msgs[3]["error"]["code"], -32601)


if __name__ == "__main__":
    unittest.main()
