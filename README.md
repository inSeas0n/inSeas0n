<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
<img alt="Jordan D. Endres (@inSeas0n) — 67 Repos" src="assets/hero-light.svg" width="100%">
</picture>
</p>

<p align="center">
<a href="https://jordanendres.com"><img src="https://img.shields.io/badge/Website-jordanendres.com-1a73e8?style=flat-square" alt="Website"></a>
<a href="https://jordanendres.com/papers"><img src="https://img.shields.io/badge/Preprints-47_Open_PDFs-0f9d58?style=flat-square" alt="Preprints"></a>
<a href="https://huggingface.co/jdendres93"><img src="https://img.shields.io/badge/HuggingFace-%40jdendres93-ffd21e?style=flat-square" alt="HuggingFace"></a>
<a href="https://orcid.org/0009-0007-1081-324X"><img src="https://img.shields.io/badge/ORCID-0009--0007--1081--324X-a6ce39?style=flat-square" alt="ORCID"></a>
<a href="https://jordanendres.com/notes"><img src="https://img.shields.io/badge/Lab_Notes-Honest_Kills-fc413f?style=flat-square" alt="Lab Notes"></a>
<a href="llms.txt"><img src="https://img.shields.io/badge/Agents-llms.txt-7472fe?style=flat-square" alt="Agent Index"></a>
</p>

**Independent Researcher & Systems Engineer** (`Madison, WI`) — Certified discrete geometry, AVX-512/`sm_89` CUDA codecs & LLMs, and Pure-`Init` Lean 4/Z3 verification (**67 Zenodo repos**, `0 sorryAx`).

> **Explorer & Full Index:** [Constellation (67 Repos)](https://jordanendres.com/constellation) · [Full Catalog](docs/CATALOG.md) · [SKILL.md](SKILL.md) · [inseason_atlas.py](atlas/inseason_atlas.py) · [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt) · [catalog.json](catalog.json) · [facts.json](facts.json) · [theorems.json](theorems.json)

> **Palomar Multi-Kernel Audit:** **20/65** Lean repos · **19 × 5/5** kernels (`lean`, `leanchecker`, `nanoda`, `con-leche`, `con-ron`) · **632** axiom-pinned `Challenge.lean` theorems (`424` zero-choice).

<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/research-map-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/research-map-light.svg">
<img alt="Research Lineage Map (67 Repos)" src="assets/research-map-light.svg" width="100%">
</picture>
</p>

## Flagship Showcase (19 Flagships · 67/67 Zenodo DOIs · 8 Sub-Tracks)

Browse all **67** repositories, DOIs, verification commands, and BibTeX in [docs/CATALOG.md](docs/CATALOG.md), [llms-full.txt](llms-full.txt), or the interactive [Constellation Explorer](https://jordanendres.com/constellation).

### Pillar I — [Discrete Geometry & Algebraic Frontiers](https://jordanendres.com/records) (12 Repos · 2 Sub-Tracks)

**Sub-Tracks:** `Packing & Codes` (7) · `Coverings & Quantizers` (5) — [All 12 in CATALOG](docs/CATALOG.md)

| Flagship Repo | Verified Result |
|---|---|
| [grassmannian-records](https://github.com/inSeas0n/grassmannian-records) [v3.1.0](https://doi.org/10.5281/zenodo.25559176) | 124 MIT [22] + 10 P64 · Gr(4,11) N=56 WR · 272 Lean + 46 Palomar |
| [spherical-codes-records](https://github.com/inSeas0n/spherical-codes-records) [v1.2.0](https://doi.org/10.5281/zenodo.25193555) | 105 KKT codes (17 dims) · 210 Lean proofs |
| [lattice-covering-records](https://github.com/inSeas0n/lattice-covering-records) [v1.0.0](https://doi.org/10.5281/zenodo.25109001) | 8 open Θ/γ records · 168 Init + 47 Mathlib4 |
| [lattice-quantizer-records](https://github.com/inSeas0n/lattice-quantizer-records) [v1.3.0](https://doi.org/10.5281/zenodo.25025975) | 17 quantizer SOTA (MC) + 0-MC NR16 & D7+ proofs |
| [complex-projective-frontier](https://github.com/inSeas0n/complex-projective-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25240563) | 186 Lean proofs · 43 GoS beats · 45 deg-8 LBs |
| [flagspeccert-frontier](https://github.com/inSeas0n/flagspeccert-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25338354) | 188 Lean 4.37 (0 Choice) · 6.7× Exact-ℚ LDLᵀ · 46/46 3-way parity · 40/40 Z3 |

### Pillar II — [Bare-Metal SIMD/CUDA, LLM Runtime & Neural Packing](https://jordanendres.com/systems) (14 Repos · 3 Sub-Tracks)

**Sub-Tracks:** `SIMD, CUDA & Search` (5) · `LLM Runtime & Inference` (4) · `Neural & Tensor Compilers` (5) — [All 14 in CATALOG](docs/CATALOG.md)

| Flagship Repo | Verified Result |
|---|---|
| [Cone-RaBitQ](https://github.com/inSeas0n/Cone-RaBitQ) [v3.0.0](https://doi.org/10.5281/zenodo.25184750) | 1,887 QPS GIST-1M · 8.49 Bv/s · 61 Lean |
| [SphereLUT](https://github.com/inSeas0n/SphereLUT) [v2.2.0](https://doi.org/10.5281/zenodo.25451108) · [HF](https://huggingface.co/jdendres93/SphereLUT-Qwen3) | 14B: 231.6 Tools (4.30x) · 75% MATH-500 · 7B: 384.7 Tools · 32 Lean |
| [relu-cone-packing](https://github.com/inSeas0n/relu-cone-packing) [v1.0.0](https://doi.org/10.5281/zenodo.25262447) | 36 Lean 4.37 · 4.79x AVX-512 · 16x SAE stab |
| [ez-lattice](https://github.com/inSeas0n/ez-lattice) [v2.0.0](https://doi.org/10.5281/zenodo.25325788) | 3,081 QPS · 8.00× sm_89 KV · 43 Lean 4.37 |
| [grassmann-lora](https://github.com/inSeas0n/grassmann-lora) [v1.0.0](https://doi.org/10.5281/zenodo.25275842) | 112 Lean 4.37 (0 choice) · -68.7%..-87.1% LoRA interf · 2.000 bpd SafeKV (+36.1 dB) |

### Pillar III — [Formal Verification, Synthesis & Tooling](https://jordanendres.com/systems#math-abstract) (41 Repos · 3 Sub-Tracks)

**Sub-Tracks:** `Systems & Hardware Verifiers` (22) · `Math, Crypto & Numeric` (8) · `E-Graphs, Data, Prob & Tools` (11) — [All 41 in CATALOG](docs/CATALOG.md)

| Flagship Repo | Verified Result |
|---|---|
| [MathAbstract](https://github.com/inSeas0n/MathAbstract) [v2.0.0](https://doi.org/10.5281/zenodo.25062816) | 423 Lean thms · 34 Mathlib4 families · +30 CG |
| [dred-egglog](https://github.com/inSeas0n/dred-egglog) [v1.2.0](https://doi.org/10.5281/zenodo.25502075) | 5,251x leaf speedup · 11 0-axiom Lean + Z3 |
| [kernelguard-frontier](https://github.com/inSeas0n/kernelguard-frontier) [v1.1.0](https://doi.org/10.5281/zenodo.25316898) | 32 Lean + 42 0-axiom certs · 32.8x DRed-HB · 0 FN |
| [bpfcert-frontier](https://github.com/inSeas0n/bpfcert-frontier) [v1.1.0](https://doi.org/10.5281/zenodo.25316889) | 46 Lean · 8/8 CVEs cured · 30.43x AVX-512 |
| [ckks-slot-compiler](https://github.com/inSeas0n/ckks-slot-compiler) [v1.1.0](https://doi.org/10.5281/zenodo.25316901) | 51 Lean 4.37 + 7 neg · DRed-CC v2 + HiGHS==CP-SAT · 21 sm_89 |
| [libcrux-codecert](https://github.com/inSeas0n/libcrux-codecert) [v1.0.0](https://doi.org/10.5281/zenodo.25445364) | 60 Lean 4.37 (36 Palomar, 5/5 kernels) · 9/9 BugInjection · 3.42% TCB |
| [wasmtime-codecert](https://github.com/inSeas0n/wasmtime-codecert) [v1.0.0](https://doi.org/10.5281/zenodo.25448868) | 46 Lean 4.37 (37 Palomar, 5/5 kernels) · 9/9 BugInjection · 1.38% TCB |
| [constellation-core](https://github.com/inSeas0n/constellation-core) [v1.1.0](https://doi.org/10.5281/zenodo.25484247) | 83 Lean 4.37 (0 Choice, 5/5 kernels) · 87.84% LOC cut · 165k-decl hypergraph |

## Stack & Licenses

- **Catalog & Stack:** [docs/CATALOG.md](docs/CATALOG.md) · C++20 (`AVX-512+GFNI`), CUDA `sm_89`, Rust, Go, WASM · Lean 4.36/4.37 (`Init`+`Mathlib4`), Z3, Arb, Clarabel · Tauri v2, MCP.
- **Licenses & Contact:** `CC0-1.0` (data) · `MIT`/`Apache-2.0` (code) · `CC-BY-4.0` (reports) · [jdendres93@gmail.com](mailto:jdendres93@gmail.com)

---

*Research tooling, formalization scripts, and manuscript drafts are developed with AI assistance (Gemini 4 Neon xHigh); all mathematical statements, Lean 4 / Z3 proofs, and empirical benchmarks are independently machine-verified and human-reviewed.*

*Affiliation Disclaimer: This work is independent research by Jordan D. Endres and is not affiliated with, endorsed by, sponsored by, or officially connected to Google LLC, Google DeepMind, Alphabet Inc., or Springer Nature / Nature Portfolio. Preprints are self-published independent technical reports; any references to Gemini or Google products denote third-party tools used or evaluated, and all trademarks belong to their respective owners.*
