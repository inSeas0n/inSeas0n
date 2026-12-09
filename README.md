# Jordan D. Endres

**Independent Researcher & Systems Engineer** — Discrete geometry & packing records (Grassmannian packings, spherical codes, lattice quantizers), bare-metal SIMD vector search & quantization, and machine-checked formal verification & synthesis in Lean 4 / Z3.

**[jordanendres.com](https://jordanendres.com)** · **[Certified Records & Verifier](https://jordanendres.com/records)** · **[SIMD, Cone-RaBitQ & Synthesis](https://jordanendres.com/systems)** · **[Lab Notes & Honest Kills](https://jordanendres.com/notes)** · **[ORCID 0009-0007-1081-324X](https://orcid.org/0009-0007-1081-324X)** · **[jdendres93@gmail.com](mailto:jdendres93@gmail.com)**

---

### Research & Systems Focus

- **Discrete Geometry & Certified Packings** — Native CUDA Riemannian L-BFGS / Flash-LogSumExp and exact-simplicial Augmented Lagrangian minimax jamming, QR-gauge Sequential LP + over-constrained Newton–KKT polishing, universal Delsarte–Levenshtein LP upper bounds, and Conway–Sloane laminated dual lattice quantizers.
- **Vector Search, Lattice Quantization & Alien Silicon** — Exact-tail Spherical–Wilson distance error bounds, anisotropic & multi-cone embedding geometry, sub-1-bit `SphereScan` antipodal codebooks, exact-integer Nested Voronoi (`E₈`, `BW₁₆`, `Λ₂₄`) codecs, and Z3-verified `AVX-512` / `GFNI` / `lop3` / `CUDA sm_89` / `WASM SIMD128` kernels.
- **Machine-Checked Formal Verification & Synthesis** — Standalone kernel-checked proofs in **Lean 4.36.0** (`Init`/`Std`-only, zero `sorryAx`, zero `native_decide`, paired failing negative soundness gates), nonlinear real-arithmetic **Z3** (`QF_NRA` / bit-vector `unsat`) certificates, and autonomous Mathlib4 concept synthesis.
- **Cross-Language Systems Parity** — Header-only **C++20** primitives with bit-exact **Python** (`nanobind`) and **JS/WASM** parity.

---

### Publications, Public-Domain Datasets & Open-Source Releases

#### 1. [Real Grassmannian Line & Subspace Packing Records](https://github.com/inSeas0n/grassmannian-records) (`v3.0.0` · Dec 9, 2026)
[![v3.0.0 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25024246.svg)](https://doi.org/10.5281/zenodo.25024246) [![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24975413.svg)](https://doi.org/10.5281/zenodo.24975413) [![Verify Packings & Lean 4.36.0 Proofs](https://github.com/inSeas0n/grassmannian-records/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/grassmannian-records/actions/workflows/verify.yml)

**[Interactive Showcase & Proofs](https://jordanendres.com/grassmannian-records)** · **[Records Hub & Subspace Table](https://jordanendres.com/records#grassmannian)** · **[v3.0.0 Release (`CC0-1.0` / `MIT`)](https://github.com/inSeas0n/grassmannian-records/releases/tag/v3.0.0)** · **`v3.0.0` DOI:** [`10.5281/zenodo.25024246`](https://doi.org/10.5281/zenodo.25024246) *(Concept: [`10.5281/zenodo.24975413`](https://doi.org/10.5281/zenodo.24975413))*

Archival public-domain (**CC0-1.0**) dataset and **MIT**-licensed exact verifier spanning **144 records** and **272 standalone `Init`-only Lean 4.36.0 kernel proofs** (`0 sorryAx`, `0 native_decide`, `0 Classical.choice` on all 134 witness certificates):

- **121 `Gr(1, m)` Line Packings (`m = 6..12, 15, 16`)**: 100% KKT-optimal (108/121 full Maxwell rank), zero monotonicity inversions, **merged into Henry Cohn's MIT table ([cohn.mit.edu/grassmannian/](https://cohn.mit.edu/grassmannian/)) as reference `[21]`**, certified by 242 Lean 4.36.0 proofs + 4 universal Delsarte–Levenshtein & spherical theory proofs.
- **13 `Gr(n ≥ 2, m)` Subspace Packings (New in `v3.0.0`)**: 26 pure-`Nat` shifted-projector Lean 4.36.0 proofs (13 positive + 13 1-ULP tight negative gates), including **3 active live Dec 9 MIT-table improvements** (`Gr(4,8) N=34`, `Gr(4,8) N=73`, `Gr(4,11) N=56`), 1 exact `31/15` tie (`Gr(4,8) N=31`), and 9 archival KKT witnesses.
- **10 MinMax Arena `P64` `Gr(2, d)` Records (`d = 5, 6; N = 15..20`)**: 10/10 live leaderboard acceptances verified in 100%-integer $10^{18}$ arithmetic.

| Dimension $m$ (`Gr(1, m)`) | Records | Range | Max Gain $\Delta d^2$ | Standout Record |
| :---: | :---: | :---: | :---: | :--- |
| **`6`** | **6** | `N = 58..76` | **`+0.000393`** | `(6, 1, 76)`: `0.574792 → 0.575185` (`366/365` full Maxwell rank) |
| **`7`** | **9** | `N = 46..82` | **`+0.000607`** | `(7, 1, 71)`: `0.693853 → 0.694460` |
| **`8`** | **20** | `N = 55..76` | **`+0.001606`** | `(8, 1, 69)`: `0.751068 → 0.752674` |
| **`9`** | **18** | `N = 55..76` | **`+0.001389`** | `(9, 1, 56)`: `0.831141 → 0.832530` |
| **`10`** | **25** | `N = 55..83` | **`+0.009672`** | `(10, 1, 66)`: `0.851840 → 0.861512` (`567/549` hyperstatic) |
| **`11`** | **14** | `N = 51..79` | **`+0.001431`** | `(11, 1, 57)`: `0.891298 → 0.892729` |
| **`12`** | **27** | `N = 51..77` | **`+0.005004`** | `(12, 1, 64)`: `0.896141 → 0.901146` (`664/638`; 27 consecutive) |
| **`15`** | **1** | `N = 48` | **`+0.000645`** | `(15, 1, 48)`: `0.939711 → 0.940356` (beats Cohn 2025) |
| **`16`** | **1** | `N = 48` | **`+0.000019`** | `(16, 1, 48)`: `0.946189 → 0.946208` |

#### 2. [Improved Spherical Codes](https://github.com/inSeas0n/spherical-codes-records) (`v1.0.1` · Dec 9, 2026)
[![v1.0.1 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025972.svg)](https://doi.org/10.5281/zenodo.25025972) [![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025971.svg)](https://doi.org/10.5281/zenodo.25025971) [![Verify Spherical Codes & Lean 4.36.0 Proofs](https://github.com/inSeas0n/spherical-codes-records/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/spherical-codes-records/actions/workflows/verify.yml) [![Data License: CC0-1.0](https://img.shields.io/badge/Data%20%26%20Proofs-CC0--1.0-lightgrey.svg)](https://github.com/inSeas0n/spherical-codes-records/blob/main/LICENSE-DATA-CC0)

**[Spherical Codes Showcase](https://jordanendres.com/records#spherical-codes)** · **[v1.0.1 Release (`CC0-1.0` / `MIT`)](https://github.com/inSeas0n/spherical-codes-records/releases/tag/v1.0.1)** · **Target Table:** [spherical-codes.org](https://spherical-codes.org/)

**81 KKT-optimal (`kkt_res <= 7.66e-8`), strictly non-redundant spherical codes** across **9 dimensions** (`D = 8, 12, 16, 17, 18, 21, 24, 25, 31`) strictly improving the maximal pairwise inner product (`ceil12`) over the pinned December 9, 2026 `spherical-codes.org` table, plus **63 additional non-redundant tier-2 archival codes** (`144` total). Backed by a zero-dependency exact rational Python verifier (`SHA256SUMS.txt`, 319 files) and **162 standalone `Init`-only Pure-`Nat` Lean 4.36.0 kernel proofs** (81 positive witness certificates + 81 companion 1-ULP tight negative soundness gates).

#### 3. [Lattice Quantizer Records (`n = 17..23`)](https://github.com/inSeas0n/lattice-quantizer-records) (`v1.0.1` · Dec 9, 2026)
[![v1.0.1 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025976.svg)](https://doi.org/10.5281/zenodo.25025976) [![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025975.svg)](https://doi.org/10.5281/zenodo.25025975) [![Verify Lattice Quantizer Records](https://github.com/inSeas0n/lattice-quantizer-records/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/lattice-quantizer-records/actions/workflows/verify.yml) [![Data License: CC0-1.0](https://img.shields.io/badge/Matrices-CC0--1.0-lightgrey.svg)](https://github.com/inSeas0n/lattice-quantizer-records/blob/main/LICENSE-DATA-CC0)

**[Lattice Quantizers Showcase](https://jordanendres.com/records#lattice-quantizers)** · **[v1.0.1 Release (`CC0-1.0` / `MIT`)](https://github.com/inSeas0n/lattice-quantizer-records/releases/tag/v1.0.1)**

Seven improved lattice vector quantizers across dimensions `n = 17..23` — **Parametric `Λ₁₇*(s* = 1.067834931)`** (`G = 0.06811925 ± 2.98e-6 (2σ)`, `+8.38σ` over rigid `Λ₁₇*`) and the exact algebraic dual Leech cross-sections **Rigid `Λ₁₈*` through `Λ₂₃*`** (`Λ₂₃*`: `0.06622678 ± 4.33e-6 (2σ)`, `+13.00σ` over primal `Λ₂₃`) — strictly beating both 2022–2023 published tables (Lyu–Ling / Agrell–Allen) and 2025 gradient-fusion baselines (Zhang et al., `arXiv:2502.06887`) in 7/7 dimensions using `8.39M–33.55M` exact FP64 Schnorr–Euchner CVP samples, with exact SPLAG Table 6.1 Gram determinant & Smith Normal Form verification, bit-exact paired CPU/GPU parity, and `CC0-1.0` matrices (`.npy`, `.csv`, `.txt`).

#### 4. [Cone-RaBitQ & SphereScan](https://github.com/inSeas0n/Cone-RaBitQ) (`v2.0.0` · Dec 9, 2026)
[![v2.0.0 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025078.svg)](https://doi.org/10.5281/zenodo.25025078) [![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24975817.svg)](https://doi.org/10.5281/zenodo.24975817) [![Cone-RaBitQ CI](https://github.com/inSeas0n/Cone-RaBitQ/actions/workflows/ci.yml/badge.svg)](https://github.com/inSeas0n/Cone-RaBitQ/actions/workflows/ci.yml)

**[Interactive Theorem Explorer](https://jordanendres.com/cone-rabitq)** · **[Systems & Sandbox Hub](https://jordanendres.com/systems#cone-rabitq)** · **[v2.0.0 Release (`MIT` / `CC0-1.0` / `CC-BY-4.0`)](https://github.com/inSeas0n/Cone-RaBitQ/releases/tag/v2.0.0)** · **`v2.0.0` DOI:** [`10.5281/zenodo.25025078`](https://doi.org/10.5281/zenodo.25025078) *(Concept: [`10.5281/zenodo.24975817`](https://doi.org/10.5281/zenodo.24975817); `v1.0.0`: [`10.5281/zenodo.24975818`](https://doi.org/10.5281/zenodo.24975818))*

Header-only **C++20** (`AVX-512` / `AVX2`) vector quantization library with `0.0f` 3-way parity (`C++20` / `Python nanobind` / `JS WASM SIMD128`), native `RaBitQ-Library` and Meta `Faiss` adapters (`5.06×–5.43×` fewer reranks on GIST-1M at higher R@10), sub-1-bit **`SphereScan-16D-NR16-0.5b`** (exact Kerdock $K(4)$ / Nordstrom–Robinson $N_{16}$ 8-coset zero-multiply FWHT16 cutting OpenAI-1536d IVF-64 RAM `1.92×` while raising QPS `+37.2%` to `7,382 QPS` at `97.96%` R@10 and `16,987 QPS` on HNSW `NbrBlk`), zero-padding Kronecker–Hadamard rotators (`H12`, `C10`, `H20`), and **46 standalone `Init`/`Std`-only Lean 4.36.0 kernel theorems** (+ 2 failing negative soundness gates) and factored Z3 `QF_NRA` certificates.

#### 5. [lattice-simd](https://github.com/inSeas0n/lattice-simd) (`v1.0.1` · Dec 9, 2026)
[![v1.0.1 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025978.svg)](https://doi.org/10.5281/zenodo.25025978) [![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025977.svg)](https://doi.org/10.5281/zenodo.25025977) [![Verify lattice-simd](https://github.com/inSeas0n/lattice-simd/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/lattice-simd/actions/workflows/verify.yml) [![License: MIT OR Apache-2.0](https://img.shields.io/badge/Code-MIT%20OR%20Apache--2.0-blue.svg)](https://github.com/inSeas0n/lattice-simd/blob/main/LICENSE-MIT)

**[Systems & Pareto Hub](https://jordanendres.com/systems#lattice-simd)** · **[Honest LLM PTQ Kill Audit](https://jordanendres.com/notes#lattice-llm)** · **[v1.0.1 Release](https://github.com/inSeas0n/lattice-simd/releases/tag/v1.0.1)**

Bare-metal lattice quantization & silicon algebra on **Zen 5 AVX-512+GFNI+VBMI** and **NVIDIA `sm_89` CUDA**, backed by **56 standalone `Init`-only Lean 4.36.0 theorems**, **4 failing negative soundness gates**, **Z3 `unsat` SMT circuit equivalence proofs**, and an arXiv-ready LaTeX manuscript:
- **Exact-Integer `NV`/`HNV` (`E₈`, `BW₁₆`, `Λ₂₄`)**: Unified norm-2 similarity $S_d$ and saturating `uint16` tropical MOG Hexacode CVP within `0.84–1.14 dB` of Shannon.
- **Alien-Silicon `GFNI`/`lop3`/`vpternlogd` Superoptimization**: Z3-verified circuits (`30.2×` Golay BDD with `0` mismatches over $2^{24}$ words, `23.7×` Leech packing), **`GFNI-2xGolay 1.00b` 7-for-7 Pareto dominance** over `E8Q-FS`, and **`14.03 Bv/s`** `sm_89` CUDA FastScan (`33.5×` vs FP16).
- **Stage 4 `SphereLUT` & Honest Stage 2 PTQ Audit**: `0 ULP` AVX-512 parity, `17.83 eq-TFLOPS` L3-resident 1B 0.5-bit scan, `21.9×` 152K-vocab `lm_head` pruner — paired transparently with the full 91-run Stage 2 PTQ falsification scorecard (`GO=0, PIVOT=9, KILL=82`).

#### 6. [MathAbstract](https://github.com/inSeas0n/MathAbstract) (`v1.0.1` · Dec 9, 2026)
[![v1.0.1 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025982.svg)](https://doi.org/10.5281/zenodo.25025982) [![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025981.svg)](https://doi.org/10.5281/zenodo.25025981) [![MathAbstract CI](https://github.com/inSeas0n/MathAbstract/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/MathAbstract/actions/workflows/verify.yml) [![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](https://github.com/inSeas0n/MathAbstract/blob/main/LICENSE)

**[Formal Synthesis Hub](https://jordanendres.com/systems#math-abstract)** · **[Phase-1 HARD_KILL Note](https://jordanendres.com/notes#mathabstract-phase1)** · **[v1.0.1 Release (`Apache-2.0` / `CC0-1.0`)](https://github.com/inSeas0n/MathAbstract/releases/tag/v1.0.1)**

Autonomous Dual-Track Mathematical Abstraction Invention Engine for **Lean 4.36.0** & **Mathlib4** combining a Rust Dependent-Telescope Slotted E-Graph Anti-Unification (`DTS-EGAU`) engine, Formal Concept Analysis (Duquenne–Guigues basis), and HiGHS MILP selection. Autonomously discovered `SetLike.DirectedSupClosed` unifying **14 Mathlib4 `v4.36.0` subobject families** (65 verified 1-line replacements + **45 missing Mathlib4 theorems** + a Mathlib4 PR-ready minimal module `mathlib4_pr/DirectedSupClosed.lean` passing `#norm_imports` and 15/15 Batteries linters), paired with an honest Phase-1 `HARD_KILL` on `Mathlib.Order.Heyting.Hom`.

---

### Open-Source Tools

#### 7. [Engram](https://github.com/inSeas0n/Engram) (`v1.0.1` · Dec 9, 2026)
[![v1.0.1 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025933.svg)](https://doi.org/10.5281/zenodo.25025933) [![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25025932.svg)](https://doi.org/10.5281/zenodo.25025932) [![Engram CI](https://github.com/inSeas0n/Engram/actions/workflows/ci.yml/badge.svg)](https://github.com/inSeas0n/Engram/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://github.com/inSeas0n/Engram/blob/main/LICENSE)

**[Tools Showcase](https://jordanendres.com/systems#tools)** · **[v1.0.1 Release (`MIT`)](https://github.com/inSeas0n/Engram/releases/tag/v1.0.1)**

Standalone local-first working-memory Markdown rail & quiet margin-whispers companion built with **Tauri v2 (Rust + WebView2)**, **TipTap Live Markdown**, **SQLite WAL + FTS5**, and a native Rust **MCP stdio server** with strict opt-in `Live` privacy gating (Wall-5 fail-closed matrix) and non-destructive margin proposals.

---

### Core Stack

`C++20` · `AVX-512 / GFNI / AVX2` · `CUDA` · `Rust` · `Python (nanobind)` · `WebAssembly SIMD128` · `Lean 4` · `Z3` · `SciPy / HiGHS` · `Faiss` · `Tauri v2 / TypeScript`

*Research tooling and formalization scripts are developed with AI assistance (**Gemini 4 Neon xHigh**); all mathematical results, Lean 4 / Z3 proofs, and empirical benchmarks are independently machine-verified and human-reviewed.*
