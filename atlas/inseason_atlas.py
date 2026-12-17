#!/usr/bin/env python3
"""Zero-dependency CLI & read-only MCP stdio server for the @inSeas0n Research Constellation.

Requires Python 3.10+ stdlib only (zero third-party packages).
- Tier 1 (eager): loads `catalog.json` and `facts.json` from the parent `inSeas0n/` dir
  (or via `--data-dir` / `--remote` raw GitHub fetch fallback).
- Tier 2 (lazy): loads `theorems.json` ONLY when `theorems` / `atlas_search_theorems` is called.
- MCP stdio server (`mcp` subcommand): supports both Content-Length framed and
  newline-delimited JSON-RPC 2.0 messages for maximum client compatibility.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import ssl
import sys
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any, BinaryIO

__version__ = "1.0.0"

DEFAULT_REMOTE_BASE = "https://raw.githubusercontent.com/inSeas0n/inSeas0n/main"
MCP_DEFAULT_PROTOCOL = "2025-03-26"
MCP_MAX_RESPONSE_CHARS = 2200

_RE_CAMEL_SPLIT = re.compile(r"([a-z0-9])([A-Z])")
_RE_TOKEN = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    """Identifier-aware lowercase tokenizer splitting snake_case, kebab-case, and CamelCase."""
    if not text:
        return []
    expanded = _RE_CAMEL_SPLIT.sub(r"\1 \2", text)
    raw_lower = text.lower()
    tokens = _RE_TOKEN.findall(expanded.lower())
    # Preserve joined alphanumeric identifiers (e.g. "spherelut", "nr16", "p70") alongside split parts.
    joined = _RE_TOKEN.findall(raw_lower)
    seen_extra = set(tokens)
    for tok in joined:
        if tok not in seen_extra:
            tokens.append(tok)
            seen_extra.add(tok)
    return tokens


def _truncate(text: str, max_len: int) -> str:
    s = " ".join(text.split())
    if len(s) <= max_len:
        return s
    return s[: max(0, max_len - 1)].rstrip() + "…"


class AtlasStore:
    """Two-tier read-only research constellation store (Tier-1 eager, Tier-2 theorems lazy)."""

    def __init__(
        self,
        data_dir: Path | None = None,
        remote: bool = False,
        remote_base: str = DEFAULT_REMOTE_BASE,
    ) -> None:
        self.data_dir = (data_dir or Path(__file__).resolve().parent.parent).resolve()
        self.remote = remote
        self.remote_base = remote_base.rstrip("/")
        self._catalog: dict[str, Any] = {}
        self._facts: dict[str, Any] = {}
        self._theorems: dict[str, Any] | None = None
        self.theorems_loaded: bool = False

        # BM25 Tier-1 search state
        self._docs: list[dict[str, Any]] = []
        self._doc_tfs: list[Counter[str]] = []
        self._doc_lens: list[int] = []
        self._df: Counter[str] = Counter()
        self._avgdl: float = 1.0

        self._load_tier1()

    def _read_json_file(self, filename: str) -> dict[str, Any]:
        local_path = self.data_dir / filename
        if local_path.is_file():
            return json.loads(local_path.read_text(encoding="utf-8"))
        if not self.remote:
            raise FileNotFoundError(
                f"Required data file not found: {local_path} (pass --data-dir or --remote)"
            )
        url = f"{self.remote_base}/{filename}"
        cafile = os.environ.get("SSL_CERT_FILE") or None
        ctx = ssl.create_default_context(cafile=cafile)
        req = urllib.request.Request(url, headers={"User-Agent": f"inseason-atlas/{__version__}"})
        try:
            with urllib.request.urlopen(req, timeout=15, context=ctx) as resp:
                raw = resp.read().decode("utf-8")
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Failed to fetch {url}: {exc}") from exc
        return json.loads(raw)

    def _load_tier1(self) -> None:
        self._catalog = self._read_json_file("catalog.json")
        self._facts = self._read_json_file("facts.json")
        self._build_tier1_bm25()

    def _load_theorems(self) -> dict[str, Any]:
        if self._theorems is None:
            self._theorems = self._read_json_file("theorems.json")
            self.theorems_loaded = True
        return self._theorems

    def _build_tier1_bm25(self) -> None:
        docs: list[dict[str, Any]] = []
        preprints_by_slug = {p.get("slug", ""): p for p in self._facts.get("preprints", [])}

        for r in self._facts.get("repos", []):
            preprint = preprints_by_slug.get(r.get("preprint_slug") or "")
            claim_texts = []
            for c in r.get("claims", []):
                if c.get("text"):
                    claim_texts.append(c["text"])
                elif c.get("value") or c.get("label"):
                    claim_texts.append(f"{c.get('value', '')} {c.get('label', '')}")
            preprint_kw = " ".join(preprint.get("keywords", [])) if preprint else ""
            preprint_title = preprint.get("title", "") if preprint else ""
            # Weight high-signal fields by repeating concise identifiers/headlines.
            bag = " ".join(
                [
                    r["repo"],
                    r["repo"],
                    r.get("tagline", ""),
                    r.get("headline_metric", ""),
                    r.get("headline_metric", ""),
                    " ".join(r.get("topics", [])),
                    " ".join(r.get("epistemic_tiers", [])),
                    r.get("pillar", ""),
                    r.get("subtrack", ""),
                    r.get("summary", ""),
                    preprint_title,
                    preprint_kw,
                    " ".join(claim_texts),
                ]
            )
            docs.append(
                {
                    "kind": "repo",
                    "id": r["repo"],
                    "pillar": r.get("pillar", ""),
                    "epistemic_tiers": list(r.get("epistemic_tiers", [])),
                    "tier_label": r.get("tier", ""),
                    "record": r,
                    "search_text": bag,
                }
            )

        for k in self._facts.get("honest_kills", []):
            bag = " ".join(
                [
                    k.get("id", ""),
                    k.get("tag", ""),
                    k.get("title", ""),
                    k.get("title", ""),
                    k.get("verdict", ""),
                    k.get("kept_win", ""),
                    k.get("detail", ""),
                ]
            )
            docs.append(
                {
                    "kind": "honest_kill",
                    "id": k.get("id", ""),
                    "pillar": "notes",
                    "epistemic_tiers": ["HONEST_KILL"],
                    "tier_label": "LAB NOTE / KILL",
                    "record": k,
                    "search_text": bag,
                }
            )

        self._docs = docs
        self._doc_tfs = []
        self._doc_lens = []
        self._df = Counter()
        for d in docs:
            toks = tokenize(d["search_text"])
            tf = Counter(toks)
            self._doc_tfs.append(tf)
            self._doc_lens.append(len(toks))
            for term in tf:
                self._df[term] += 1
        self._avgdl = (sum(self._doc_lens) / len(self._doc_lens)) if self._doc_lens else 1.0

    @property
    def repos(self) -> list[dict[str, Any]]:
        return self._facts.get("repos", [])

    def search(
        self,
        query: str,
        pillar: str | None = None,
        tier: str | None = None,
        limit: int = 5,
    ) -> dict[str, Any]:
        limit = max(1, min(int(limit), 20))
        q_tokens = tokenize(query)
        q_low = query.strip().lower()
        pillar_low = pillar.strip().lower() if pillar else ""
        tier_low = tier.strip().lower() if tier else ""

        n_docs = len(self._docs)
        k1 = 1.5
        b = 0.75
        scored: list[tuple[float, dict[str, Any]]] = []

        for idx, doc in enumerate(self._docs):
            if pillar_low and doc["pillar"].lower() != pillar_low:
                continue
            if tier_low:
                all_tiers = [t.lower() for t in doc["epistemic_tiers"]] + [doc["tier_label"].lower()]
                if not any(tier_low == t or tier_low in t for t in all_tiers):
                    continue

            if not q_tokens:
                score = 1.0
            else:
                tf = self._doc_tfs[idx]
                dl = self._doc_lens[idx]
                score = 0.0
                for term in set(q_tokens):
                    f = tf.get(term, 0)
                    if f == 0:
                        continue
                    df = self._df.get(term, 0)
                    idf = math.log(1.0 + (n_docs - df + 0.5) / (df + 0.5))
                    score += idf * (f * (k1 + 1.0)) / (f + k1 * (1.0 - b + b * dl / self._avgdl))
                # Exact / substring identifier boost
                id_low = doc["id"].lower()
                if q_low and (q_low == id_low or id_low in q_low):
                    score += 8.0
                elif q_low and q_low in id_low:
                    score += 4.0
                if score <= 0.0:
                    continue
            scored.append((score, doc))

        scored.sort(key=lambda x: (-x[0], x[1]["id"].lower()))
        hits: list[dict[str, Any]] = []
        for score, doc in scored[:limit]:
            rec = doc["record"]
            if doc["kind"] == "repo":
                hits.append(
                    {
                        "kind": "repo",
                        "repo": rec["repo"],
                        "version": rec["version"],
                        "pillar": rec["pillar"],
                        "epistemic_tiers": rec["epistemic_tiers"],
                        "headline": rec["headline_metric"],
                        "version_doi": rec["version_doi"],
                        "verify_cmd": rec["verify_cmd"],
                        "homepage_url": rec["homepage_url"],
                        "score": round(score, 3),
                    }
                )
            else:
                hits.append(
                    {
                        "kind": "honest_kill",
                        "id": rec["id"],
                        "tag": rec.get("tag", ""),
                        "title": rec.get("title", ""),
                        "verdict": _truncate(rec.get("verdict", ""), 180),
                        "follow_up_url": rec.get("follow_up_url"),
                        "score": round(score, 3),
                    }
                )

        return {
            "query": query,
            "filters": {"pillar": pillar or None, "tier": tier or None},
            "total_matches": len(scored),
            "results": hits,
            "disclaimer": self._facts.get("affiliation_disclaimer", ""),
        }

    def search_theorems(
        self,
        query: str,
        repo: str | None = None,
        tier: str | None = None,
        limit: int = 10,
    ) -> dict[str, Any]:
        limit = max(1, min(int(limit), 25))
        data = self._load_theorems()
        files = data.get("files", [])
        theorems = data.get("theorems", [])

        q_raw = query.strip()
        q_low = q_raw.lower()
        q_tokens = tokenize(q_raw)
        repo_low = repo.strip().lower() if repo else ""
        tier_low = tier.strip().lower() if tier else ""

        scored: list[tuple[float, str, str, str, int, str, str]] = []
        for row in theorems:
            if len(row) < 3:
                continue
            name, fidx, line = str(row[0]), int(row[1]), int(row[2])
            if fidx < 0 or fidx >= len(files):
                continue
            frec = files[fidx]
            rname, rel_path, ftier, blob_url = str(frec[0]), str(frec[1]), str(frec[2]), str(frec[3])
            if repo_low and rname.lower() != repo_low:
                continue
            if tier_low and ftier.lower() != tier_low:
                continue

            name_low = name.lower()
            path_low = rel_path.lower()
            if not q_tokens:
                score = 1.0
            else:
                score = 0.0
                if q_low == name_low:
                    score += 100.0
                elif name_low.startswith(q_low):
                    score += 50.0
                elif q_low in name_low:
                    score += 30.0
                elif q_low in path_low:
                    score += 15.0

                name_toks = set(tokenize(name))
                path_toks = set(tokenize(rel_path))
                matched_name = sum(1 for t in q_tokens if t in name_toks or any(nt.startswith(t) for nt in name_toks))
                matched_path = sum(1 for t in q_tokens if t in path_toks)
                if matched_name == len(q_tokens):
                    score += 20.0
                score += matched_name * 5.0 + matched_path * 2.0
                if score <= 0.0:
                    continue

            permalink = f"{blob_url}#L{line}"
            scored.append((score, name, rname, rel_path, line, ftier, permalink))

        scored.sort(key=lambda x: (-x[0], x[2].lower(), x[3].lower(), x[4], x[1]))
        matches = [
            {
                "name": name,
                "repo": rname,
                "path": rel_path,
                "line": line,
                "tier": ftier,
                "permalink": permalink,
            }
            for _, name, rname, rel_path, line, ftier, permalink in scored[:limit]
        ]
        return {
            "query": query,
            "filters": {"repo": repo or None, "tier": tier or None},
            "total_indexed": int(data.get("total_theorems", len(theorems))),
            "total_matches": len(scored),
            "matches": matches,
        }

    def get_repo(self, repo_name: str) -> dict[str, Any]:
        needle = repo_name.strip().lower()
        cat_by_repo = {r["repo"].lower(): r for r in self._catalog.get("repos", [])}
        for r in self.repos:
            if r["repo"].lower() == needle or r.get("repo", "").lower().replace("-", "") == needle.replace("-", ""):
                cat = cat_by_repo.get(r["repo"].lower(), {})
                compact_claims = []
                for c in r.get("claims", [])[:6]:
                    if c.get("kind") == "kpi":
                        compact_claims.append(f"{c.get('value', '')} ({c.get('label', '')})")
                    elif c.get("text"):
                        compact_claims.append(f"[{c.get('kind', 'claim')}] {_truncate(c['text'], 160)}")
                return {
                    "repo": r["repo"],
                    "version": r["version"],
                    "date": r["date"],
                    "pillar": r["pillar"],
                    "tier": r["tier"],
                    "epistemic_tiers": r["epistemic_tiers"],
                    "tagline": r["tagline"],
                    "headline": r["headline_metric"],
                    "summary": _truncate(r.get("summary", ""), 320),
                    "version_doi": r["version_doi"],
                    "concept_doi": r["concept_doi"],
                    "licenses": r["licenses"],
                    "repo_url": r["repo_url"],
                    "homepage_url": r["homepage_url"],
                    "hf_url": r.get("hf_url"),
                    "preprint": cat.get("preprint"),
                    "verify_cmd": r["verify_cmd"],
                    "lean_cmd": r.get("lean_cmd"),
                    "lean_toolchain": r.get("lean_toolchain"),
                    "key_paths": r["key_paths"],
                    "related_repos": r["related_repos"],
                    "claims": compact_claims,
                }
        available = [r["repo"] for r in self.repos]
        raise KeyError(f"Unknown repository {repo_name!r}. Available: {', '.join(available)}")

    def get_lineage(self, repo_name: str | None = None) -> dict[str, Any]:
        edges = self._facts.get("lineage", [])
        if not repo_name:
            return {
                "repo": None,
                "pillars": [
                    {"id": p["id"], "num": p["num"], "label": p["label"]}
                    for p in self._facts.get("pillars", [])
                ],
                "edges": edges,
            }
        rec = self.get_repo(repo_name)
        canonical = rec["repo"]
        upstream = [e for e in edges if e["to"].lower() == canonical.lower()]
        downstream = [e for e in edges if e["from"].lower() == canonical.lower()]
        return {
            "repo": canonical,
            "pillar": rec["pillar"],
            "upstream": upstream,
            "downstream": downstream,
            "related_repos": rec["related_repos"],
        }

    def get_verify_cmd(self, repo_name: str) -> dict[str, Any]:
        rec = self.get_repo(repo_name)
        return {
            "repo": rec["repo"],
            "version": rec["version"],
            "verify_cmd": rec["verify_cmd"],
            "lean_cmd": rec.get("lean_cmd"),
            "lean_toolchain": rec.get("lean_toolchain"),
        }

    def run_self_test(self) -> dict[str, Any]:
        checks: list[str] = []
        cat_repos = self._catalog.get("repos", [])
        assert len(self.repos) >= 24, f"facts.json repo count unexpectedly low: {len(self.repos)}"
        assert len(self.repos) == len(cat_repos), f"catalog/facts mismatch: {len(cat_repos)} vs {len(self.repos)}"
        checks.append(f"tier1_repos={len(self.repos)}")
        assert not self.theorems_loaded, "theorems.json must remain lazy before theorem queries"
        checks.append("lazy_before_theorems=true")

        s_res = self.search("Lean 4", limit=3)
        assert s_res["total_matches"] >= 1 and len(s_res["results"]) >= 1
        assert not self.theorems_loaded, "tier1 search must not load theorems.json"
        checks.append(f"tier1_search_hits={s_res['total_matches']}")

        first_repo = self.repos[0]["repo"]
        r_res = self.get_repo(first_repo)
        assert r_res["repo"] == first_repo and r_res["verify_cmd"]
        checks.append(f"repo_card_ok={first_repo}")

        lin_res = self.get_lineage(first_repo)
        assert lin_res["repo"] == first_repo
        checks.append("lineage_ok=true")

        t_res = self.search_theorems("bound", limit=5)
        assert self.theorems_loaded, "theorems.json should load on theorem search"
        assert t_res["total_indexed"] >= 0
        for m in t_res["matches"]:
            assert m["permalink"].startswith("https://github.com/"), f"bad permalink: {m}"
            assert "#L" in m["permalink"], f"missing line anchor: {m}"
        checks.append(f"theorems_indexed={t_res['total_indexed']}")
        return {"ok": True, "version": __version__, "checks": checks}


# ---------------------------------------------------------------------------
# Strictly Read-Only JSON-RPC 2.0 Stdio MCP Server (Content-Length + NDJSON)
# ---------------------------------------------------------------------------

MCP_TOOLS: list[dict[str, Any]] = [
    {
        "name": "atlas_search",
        "description": "Search @inSeas0n's Zenodo-archived repos, typed claims, and honest kills (Tier-1 BM25, eager).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search keywords (e.g. 'GFNI Golay', 'CP^{d-1}', 'Kerdock')."},
                "pillar": {"type": "string", "enum": ["geometry", "silicon", "formal"], "description": "Optional pillar filter."},
                "tier": {"type": "string", "description": "Optional epistemic tier filter (e.g. 'LEAN_KERNEL', 'Z3_SMT')."},
                "limit": {"type": "integer", "minimum": 1, "maximum": 20, "default": 5},
            },
            "required": ["query"],
            "additionalProperties": False,
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
    {
        "name": "atlas_search_theorems",
        "description": "Search Lean 4 public theorem/lemma declarations across all repos (Tier-2 lazy index) with exact GitHub permalinks.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Theorem/lemma name or keyword."},
                "repo": {"type": "string", "description": "Optional repository name filter (e.g. 'SphereLUT')."},
                "tier": {"type": "string", "enum": ["Init", "Mathlib4"], "description": "Optional Lean tier filter."},
                "limit": {"type": "integer", "minimum": 1, "maximum": 25, "default": 10},
            },
            "required": ["query"],
            "additionalProperties": False,
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
    {
        "name": "atlas_get_repo",
        "description": "Get full metadata, Zenodo DOIs, epistemic tiers, verify commands, key paths, and typed claims for one repository.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "repo": {"type": "string", "description": "Repository name (e.g. 'complex-projective-frontier', 'SphereLUT')."},
            },
            "required": ["repo"],
            "additionalProperties": False,
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
    {
        "name": "atlas_lineage",
        "description": "Inspect cross-repository research lineage edges across Geometry, Silicon, and Formal Synthesis.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "repo": {"type": "string", "description": "Optional repository name; omit for full constellation lineage graph."},
            },
            "additionalProperties": False,
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
]


def _compact_mcp_json(obj: Any, max_chars: int = MCP_MAX_RESPONSE_CHARS) -> str:
    txt = json.dumps(obj, separators=(",", ":"), ensure_ascii=False)
    if len(txt) <= max_chars:
        return txt
    # Trim list fields cleanly before hard truncation so JSON remains valid!
    if isinstance(obj, dict):
        shrunk = dict(obj)
        for key in ("results", "matches", "claims", "edges"):
            if isinstance(shrunk.get(key), list) and len(shrunk[key]) > 1:
                items = list(shrunk[key])
                while len(items) > 1:
                    items.pop()
                    shrunk[key] = items
                    shrunk["truncated"] = True
                    cand = json.dumps(shrunk, separators=(",", ":"), ensure_ascii=False)
                    if len(cand) <= max_chars:
                        return cand
    return txt[: max_chars - 1] + "…"


def dispatch_mcp_request(store: AtlasStore, msg: dict[str, Any]) -> dict[str, Any] | None:
    req_id = msg.get("id")
    method = msg.get("method", "")
    params = msg.get("params") or {}

    # Notifications have no id -> no response emitted
    if req_id is None and method.startswith("notifications/"):
        return None

    if method == "initialize":
        proto = params.get("protocolVersion") or MCP_DEFAULT_PROTOCOL
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": proto,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "inseason-atlas", "version": __version__},
                "instructions": "Read-only @inSeas0n Research Constellation atlas (Tier-1 facts eager, Tier-2 Lean theorems lazy).",
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": MCP_TOOLS}}

    if method == "tools/call":
        tool_name = params.get("name", "")
        args = params.get("arguments") or {}
        try:
            if tool_name == "atlas_search":
                res = store.search(
                    query=str(args.get("query", "")),
                    pillar=args.get("pillar"),
                    tier=args.get("tier"),
                    limit=int(args.get("limit", 5)),
                )
            elif tool_name == "atlas_search_theorems":
                res = store.search_theorems(
                    query=str(args.get("query", "")),
                    repo=args.get("repo"),
                    tier=args.get("tier"),
                    limit=int(args.get("limit", 10)),
                )
            elif tool_name == "atlas_get_repo":
                res = store.get_repo(str(args.get("repo", "")))
            elif tool_name == "atlas_lineage":
                res = store.get_lineage(args.get("repo"))
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32602, "message": f"Unknown tool: {tool_name!r}"},
                }
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": _compact_mcp_json(res)}],
                    "isError": False,
                },
            }
        except (KeyError, ValueError, FileNotFoundError, RuntimeError) as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps({"error": str(exc)})}],
                    "isError": True,
                },
            }

    if req_id is None:
        return None
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method!r}"},
    }


def _read_mcp_message(stream: BinaryIO) -> tuple[dict[str, Any] | None, str]:
    """Read one JSON-RPC message in either NDJSON or Content-Length framing.

    Returns (parsed_message_or_None_on_EOF, framing_mode).
    """
    while True:
        line = stream.readline()
        if not line:
            return None, "ndjson"
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith(b"{"):
            return json.loads(stripped.decode("utf-8")), "ndjson"

        # Content-Length header block
        headers: dict[str, str] = {}
        cur = line
        while cur and cur.strip():
            decoded = cur.decode("ascii", errors="replace")
            if ":" in decoded:
                k, v = decoded.split(":", 1)
                headers[k.strip().lower()] = v.strip()
            cur = stream.readline()
        cl_raw = headers.get("content-length")
        if not cl_raw or not cl_raw.isdigit():
            raise ValueError(f"Missing/invalid Content-Length header: {headers!r}")
        length = int(cl_raw)
        body = stream.read(length)
        if len(body) < length:
            return None, "content-length"
        return json.loads(body.decode("utf-8")), "content-length"


def _write_mcp_message(stream: BinaryIO, payload: dict[str, Any], framing: str) -> None:
    raw = json.dumps(payload, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    if framing == "content-length":
        header = f"Content-Length: {len(raw)}\r\n\r\n".encode("ascii")
        stream.write(header + raw)
    else:
        stream.write(raw + b"\n")
    stream.flush()


def serve_mcp_stdio(
    store: AtlasStore,
    in_stream: BinaryIO | None = None,
    out_stream: BinaryIO | None = None,
) -> int:
    inp = in_stream or sys.stdin.buffer
    out = out_stream or sys.stdout.buffer
    while True:
        try:
            msg, framing = _read_mcp_message(inp)
        except (json.JSONDecodeError, ValueError) as exc:
            _write_mcp_message(
                out,
                {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {exc}"}},
                "ndjson",
            )
            continue
        if msg is None:
            return 0
        resp = dispatch_mcp_request(store, msg)
        if resp is not None:
            _write_mcp_message(out, resp, framing)


# ---------------------------------------------------------------------------
# CLI Entrypoint
# ---------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", dest="json_out", action="store_true", default=argparse.SUPPRESS, help="Emit JSON output")

    parser = argparse.ArgumentParser(
        prog="inseason-atlas",
        description="Zero-dep read-only CLI & MCP server for the @inSeas0n Research Constellation.",
    )
    parser.add_argument("--data-dir", type=Path, default=None, help="Directory containing catalog.json, facts.json, theorems.json")
    parser.add_argument("--remote", action="store_true", help="Fallback to raw GitHub fetches if local JSON files are absent")
    parser.add_argument("--remote-base", type=str, default=DEFAULT_REMOTE_BASE, help="Override raw GitHub base URL")
    parser.add_argument("--json", dest="json_out", action="store_true", default=False, help="Emit JSON output")

    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", parents=[common], help="BM25 search over repos, claims & honest kills (Tier 1)")
    p_search.add_argument("query", type=str)
    p_search.add_argument("--pillar", choices=("geometry", "silicon", "formal"), default=None)
    p_search.add_argument("--tier", type=str, default=None)
    p_search.add_argument("--limit", type=int, default=5)

    p_thms = sub.add_parser("theorems", parents=[common], help="Search Lean 4 theorem/lemma permalinks (Tier 2 lazy)")
    p_thms.add_argument("query", type=str)
    p_thms.add_argument("--repo", type=str, default=None)
    p_thms.add_argument("--tier", choices=("Init", "Mathlib4"), default=None)
    p_thms.add_argument("--limit", type=int, default=10)

    p_repo = sub.add_parser("repo", parents=[common], help="Inspect full metadata & claims for one repository")
    p_repo.add_argument("name", type=str)

    p_lin = sub.add_parser("lineage", parents=[common], help="Inspect cross-repo research lineage edges")
    p_lin.add_argument("repo", nargs="?", default=None)

    p_vcmd = sub.add_parser("verify-cmd", parents=[common], help="Print exact verification command for a repository")
    p_vcmd.add_argument("repo", type=str)

    sub.add_parser("self-test", parents=[common], help="Run built-in integrity and lazy-loading checks")
    sub.add_parser("mcp", help="Run strictly read-only JSON-RPC 2.0 stdio MCP server")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    as_json = bool(getattr(args, "json_out", False))
    store = AtlasStore(data_dir=args.data_dir, remote=args.remote, remote_base=args.remote_base)

    if args.command == "mcp":
        return serve_mcp_stdio(store)

    if args.command == "self-test":
        res = store.run_self_test()
        if as_json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
        else:
            print(f"inseason-atlas self-test PASS ({', '.join(res['checks'])})")
        return 0

    if args.command == "search":
        res = store.search(args.query, pillar=args.pillar, tier=args.tier, limit=args.limit)
        if as_json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
        else:
            print(f"Search {args.query!r}: {res['total_matches']} matches (showing {len(res['results'])})")
            for item in res["results"]:
                if item["kind"] == "repo":
                    print(f"  - {item['repo']} ({item['version']}, {item['pillar']}) [{', '.join(item['epistemic_tiers'])}] | {item['headline']} | doi:{item['version_doi']}")
                else:
                    print(f"  - [HONEST KILL] {item['title']} | {item['verdict']}")
        return 0

    if args.command == "theorems":
        res = store.search_theorems(args.query, repo=args.repo, tier=args.tier, limit=args.limit)
        if as_json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
        else:
            print(f"Theorems {args.query!r}: {res['total_matches']}/{res['total_indexed']} matches (showing {len(res['matches'])})")
            for m in res["matches"]:
                print(f"  - {m['name']} ({m['repo']}, {m['tier']}) -> {m['permalink']}")
        return 0

    if args.command == "repo":
        try:
            res = store.get_repo(args.name)
        except KeyError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 1
        if as_json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
        else:
            print(f"{res['repo']} ({res['version']} · {res['date']} · {res['pillar']})")
            print(f"  Headline:  {res['headline']}")
            print(f"  Tiers:     {', '.join(res['epistemic_tiers'])}")
            print(f"  DOI:       https://doi.org/{res['version_doi']} (Concept: https://doi.org/{res['concept_doi']})")
            print(f"  Verify:    {res['verify_cmd']}")
            if res.get("lean_cmd"):
                print(f"  Lean:      {res['lean_cmd']}")
            print(f"  Key Paths: {', '.join(res['key_paths'])}")
            print(f"  Related:   {', '.join(res['related_repos'])}")
        return 0

    if args.command == "lineage":
        try:
            res = store.get_lineage(args.repo)
        except KeyError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 1
        if as_json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
        else:
            if res["repo"] is None:
                print(f"Constellation Lineage ({len(res['edges'])} edges):")
                for e in res["edges"]:
                    print(f"  {e['from']} -> {e['to']}: {e['label']}")
            else:
                print(f"Lineage for {res['repo']} ({res['pillar']}):")
                for e in res["upstream"]:
                    print(f"  upstream:   {e['from']} -> {e['to']} ({e['label']})")
                for e in res["downstream"]:
                    print(f"  downstream: {e['from']} -> {e['to']} ({e['label']})")
                print(f"  related:    {', '.join(res['related_repos'])}")
        return 0

    if args.command == "verify-cmd":
        try:
            res = store.get_verify_cmd(args.repo)
        except KeyError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 1
        if as_json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
        else:
            print(res["verify_cmd"])
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
