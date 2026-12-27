---
name: inseason-constellation
description: >-
  Query, cite, and verify Jordan D. Endres's (@inSeas0n) 111 Zenodo-archived
  research repositories, certified discrete geometry records, SIMD/CUDA systems,
  and Lean 4 theorem permalinks via the zero-dep inseason-atlas CLI or MCP server.
  Don't use for editing repositories, local RAG indexes, or general math proofs
  (math-verification).
---
<!-- governance: audience=agent authority=normative lifecycle=current mutation=human-approved -->

# @inSeas0n Research Constellation (`inseason-atlas`)

Read-only zero-dependency interface to **111 Zenodo-archived repositories**, **47 open-access preprints**, and **109/109 Palomar multi-kernel Lean suites** (108×5/5 kernels, 4,392 `Challenge.lean` axiom pins) spanning Discrete Geometry, Bare-Metal SIMD/CUDA & LLM Runtimes, and Formal Synthesis (`0 sorryAx`, `0 native_decide`).

## Decision Tree

1. **Orient across the 111 repos (L0 router):** Fetch `llms.txt` (`<= 8 KB` Tier-0 router) or `llms-full.txt` (full N/N card), or run `search` / `atlas_search` (loads Tier-1 `catalog.json` + `facts.json` eagerly, `< 50 ms`).
2. **Inspect a specific repo, DOI, Palomar multi-kernel receipt, epistemic tiers, or key paths:** Run `repo <name>` / `atlas_get_repo` or `verify-cmd <name>`.
3. **Trace cross-repo lineage (Geometry -> Silicon -> Formal):** Run `lineage [repo]` / `atlas_lineage`.
4. **Look up exact Lean 4 `theorem`/`lemma` GitHub permalinks:** Run `theorems <query>` / `atlas_search_theorems` (loads Tier-2 `theorems.json` **lazily** only on theorem queries; excludes negative control files).
5. **Cite abstracts or BibTeX (L2 offload):** Read `docs/CATALOG.md` or browse `https://jordanendres.com/constellation`.

## CLI & MCP Usage (`atlas/inseason_atlas.py`)

Zero third-party dependencies (Python 3.10+ stdlib only). Pass `--data-dir <path>` for a custom checkout or `--remote` to fetch raw GitHub JSON on demand.

```bash
# Tier-1 ranked search (optional --pillar geometry|silicon|formal, --tier LEAN_KERNEL)
python3 atlas/inseason_atlas.py search "GFNI Golay Leech" --limit 5

# Tier-2 lazy Lean 4 theorem/lemma permalink lookup
python3 atlas/inseason_atlas.py theorems "Kerdock" --repo SphereLUT --limit 10

# Single-repo metadata card, lineage graph, and exact verification command
python3 atlas/inseason_atlas.py repo complex-projective-frontier
python3 atlas/inseason_atlas.py lineage lattice-simd
python3 atlas/inseason_atlas.py verify-cmd probe-codebook-frontier

# Launch read-only JSON-RPC 2.0 stdio MCP server (Content-Length & NDJSON compatible)
python3 atlas/inseason_atlas.py mcp
```

### MCP Tools (Strictly Read-Only)

- `atlas_search(query, pillar?, tier?, limit?)` — BM25-ranked Tier-1 search over repos, typed claims, preprints, and honest kills.
- `atlas_search_theorems(query, repo?, tier?, limit?)` — Lazy Tier-2 Lean 4 symbol lookup returning exact `https://github.com/inSeas0n/<repo>/blob/main/<path>#L<line>` permalinks (`Init` vs `Mathlib4`).
- `atlas_get_repo(repo)` — Full repo record: version/concept Zenodo DOIs, licenses, epistemic tiers, verify commands, key paths, and claims.
- `atlas_lineage(repo?)` — Upstream/downstream research lineage edges across the 3 pillars.

## Epistemic & Attribution Guardrails

- **Keep epistemic tiers separate:** Never merge `FP64_MC_FRONTIER` or `EMPIRICAL_BENCH` claims into `LEAN_KERNEL` / `EXACT_*` totals.
- **Never fabricate DOIs or permalinks:** Always cite exact Version/Concept Zenodo DOIs from `facts.json` and line-anchored permalinks from `theorems.json`.
- **Non-affiliation:** Independent research by Jordan D. Endres; not affiliated with or endorsed by Google LLC, Google DeepMind, or Springer Nature / Nature Portfolio.

## Verification

```bash
python3 atlas/inseason_atlas.py self-test
python3 -m unittest discover -s atlas -p "test_*.py" -v
python3 -m unittest discover -s tests -p "test_*.py" -v
```
