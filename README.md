<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
<img alt="Jordan D. Endres (@inSeas0n) — 26 Repos" src="assets/hero-light.svg" width="100%">
</picture>
</p>

<p align="center">
<a href="https://jordanendres.com"><img src="https://img.shields.io/badge/Website-jordanendres.com-1a73e8?style=flat-square" alt="Website"></a>
<a href="https://jordanendres.com/papers"><img src="https://img.shields.io/badge/Preprints-19_Open_PDFs-0f9d58?style=flat-square" alt="Preprints"></a>
<a href="https://huggingface.co/jdendres93"><img src="https://img.shields.io/badge/HuggingFace-%40jdendres93-ffd21e?style=flat-square" alt="HuggingFace"></a>
<a href="https://orcid.org/0009-0007-1081-324X"><img src="https://img.shields.io/badge/ORCID-0009--0007--1081--324X-a6ce39?style=flat-square" alt="ORCID"></a>
<a href="https://jordanendres.com/notes"><img src="https://img.shields.io/badge/Lab_Notes-Honest_Kills-fc413f?style=flat-square" alt="Lab Notes"></a>
<a href="llms.txt"><img src="https://img.shields.io/badge/Agents-llms.txt-7472fe?style=flat-square" alt="Agent Index"></a>
</p>

**Independent Researcher & Systems Engineer** (`Madison, WI`) — Certified discrete geometry, AVX-512/`sm_89` CUDA codecs & LLMs, and Lean 4/Z3 verification (**26 Zenodo repos**, `0 sorryAx`).

> **Explorer & Agents:** [Constellation](https://jordanendres.com/constellation) · [SKILL.md](SKILL.md) · [inseason_atlas.py](atlas/inseason_atlas.py) · [llms.txt](llms.txt) · [catalog.json](catalog.json) · [facts.json](facts.json) · [theorems.json](theorems.json)

<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/research-map-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/research-map-light.svg">
<img alt="Research Lineage Map (26 Repos)" src="assets/research-map-light.svg" width="100%">
</picture>
</p>

## Research Constellation (26/26 Zenodo DOIs)

### Pillar I — [Discrete Geometry & Algebraic Frontiers](https://jordanendres.com/records) (9)

| Repo | Verified Result |
|---|---|
| [grassmannian-records](https://github.com/inSeas0n/grassmannian-records) [v3.0.0](https://doi.org/10.5281/zenodo.25024246) | 124 MIT [22] + 10 P64 · 272 Lean proofs |
| [spherical-codes-records](https://github.com/inSeas0n/spherical-codes-records) [v1.2.0](https://doi.org/10.5281/zenodo.25193555) | 105 KKT codes (17 dims) · 210 Lean proofs |
| [lattice-covering-records](https://github.com/inSeas0n/lattice-covering-records) [v1.0.0](https://doi.org/10.5281/zenodo.25109001) | 8 open Θ/γ records · 168 Init + 47 Mathlib4 |
| [high-d-spherical-coverings](https://github.com/inSeas0n/high-d-spherical-coverings) [v1.0.0](https://doi.org/10.5281/zenodo.25108994) | 86 exact S3–S5 coverings · 12,385 simplices |
| [lattice-quantizer-records](https://github.com/inSeas0n/lattice-quantizer-records) [v1.2.1](https://doi.org/10.5281/zenodo.25100226) | 17 quantizer SOTA (MC) + 0-MC NR16 & D7+ proofs |
| [deletion-labs-frontier](https://github.com/inSeas0n/deletion-labs-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25193546) | n=40..47 exact optima · F_del=3.0188 · 26 Lean |
| [erasure-frames-frontier](https://github.com/inSeas0n/erasure-frames-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25201451) | +1.60% live P65 (5,14) · 29 Lean proofs |
| [complex-projective-frontier](https://github.com/inSeas0n/complex-projective-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25240563) | 186 Lean proofs · 43 GoS beats · 45 deg-8 LBs |
| [probe-codebook-frontier](https://github.com/inSeas0n/probe-codebook-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25265044) | 4/7 live P70 beats · 224 Lean proofs |

### Pillar II — [Bare-Metal SIMD/CUDA, LLM Runtime & Neural Packing](https://jordanendres.com/systems) (7)

| Repo | Verified Result |
|---|---|
| [Cone-RaBitQ](https://github.com/inSeas0n/Cone-RaBitQ) [v3.0.0](https://doi.org/10.5281/zenodo.25184750) | 1,887 QPS GIST-1M · 8.49 Bv/s · 61 Lean |
| [lattice-simd](https://github.com/inSeas0n/lattice-simd) [v1.0.1](https://doi.org/10.5281/zenodo.25025978) | 14.03 Bv/s sm_89 · 30.2x Golay · 56 Lean |
| [SphereLUT](https://github.com/inSeas0n/SphereLUT) [v2.0.0](https://doi.org/10.5281/zenodo.25228920) · [HF](https://huggingface.co/jdendres93/SphereLUT-Qwen2.5) | 304.9 tok/s 7B · 260.8 JSON (3.64x) · 20 Lean |
| [relu-cone-packing](https://github.com/inSeas0n/relu-cone-packing) [v1.0.0](https://doi.org/10.5281/zenodo.25262447) | 36 Lean 4.37 · 4.79x AVX-512 · 16x SAE stab |
| [ez-lattice](https://github.com/inSeas0n/ez-lattice) [v1.0.0](https://doi.org/10.5281/zenodo.25270858) | 3,081 QPS · 1.64× SDPA · 29 Lean 4.37 |
| [grassmann-lora](https://github.com/inSeas0n/grassmann-lora) [v1.0.0](https://doi.org/10.5281/zenodo.25275842) | 112 Lean 4.37 (0 choice) · -68.7%..-87.1% LoRA interf · 2.000 bpd SafeKV (+36.1 dB) |
| [cover-ttc](https://github.com/inSeas0n/cover-ttc) [v1.0.0](https://doi.org/10.5281/zenodo.25280144) | 21 Lean 4.37 · 49.43x AVX-512 CELF · Qwen-0.5B GSM8K +17.2 pp |

### Pillar III — [Formal Verification, Synthesis & Tooling](https://jordanendres.com/systems#math-abstract) (10)

| Repo | Verified Result |
|---|---|
| [MathAbstract](https://github.com/inSeas0n/MathAbstract) [v2.0.0](https://doi.org/10.5281/zenodo.25062816) | 423 Lean thms · 34 Mathlib4 families · +30 CG |
| [dred-egglog](https://github.com/inSeas0n/dred-egglog) [v1.0.0](https://doi.org/10.5281/zenodo.25168015) | 5,251x leaf speedup · 11 0-axiom Lean + Z3 |
| [kernelguard-frontier](https://github.com/inSeas0n/kernelguard-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25271728) | 32 Lean + 42 0-axiom certs · 32.8x DRed-HB · 0 FN |
| [bpfcert-frontier](https://github.com/inSeas0n/bpfcert-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25272505) | 46 Lean · 8/8 CVEs cured · 30.43x AVX-512 |
| [safebarrier-av](https://github.com/inSeas0n/safebarrier-av) [v1.0.0](https://doi.org/10.5281/zenodo.25273171) | 26 Lean + 4 certs · 0.525 us p95 (819x) · 100% DAE |
| [zklut-frontier](https://github.com/inSeas0n/zklut-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25274222) | 104.5-bit PQ · 3.92x Sable-Fp8 · 24 Lean + 3 certs |
| [reltaylor-fp](https://github.com/inSeas0n/reltaylor-fp) [v1.0.0](https://doi.org/10.5281/zenodo.25274884) | 43 Lean + 44 certs · 7.61x FP64 · 2,237x repair |
| [qldpc-frontier](https://github.com/inSeas0n/qldpc-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25275054) | 17 Lean + 14 certs · 4,284 Stim parity · ZMM16 |
| [ckks-slot-compiler](https://github.com/inSeas0n/ckks-slot-compiler) [v1.0.0](https://doi.org/10.5281/zenodo.25276496) | 51 Lean 4.37 + 7 neg · DRed-CC v2 + HiGHS==CP-SAT · 21 sm_89 |
| [Engram](https://github.com/inSeas0n/Engram) [v1.0.1](https://doi.org/10.5281/zenodo.25025933) | Tauri v2 · SQLite FTS5 · Wall-5 Rust MCP |

## Stack & Licenses

- **Catalog & Stack:** [docs/CATALOG.md](docs/CATALOG.md) · C++20 (`AVX-512+GFNI`), CUDA `sm_89`, Rust, Go, WASM · Lean 4.36/4.37 (`Init`+`Mathlib4`), Z3, Arb, Clarabel · Tauri v2, MCP.
- **Licenses & Contact:** `CC0-1.0` (data) · `MIT`/`Apache-2.0` (code) · `CC-BY-4.0` (reports) · [jdendres93@gmail.com](mailto:jdendres93@gmail.com)

---

*Research tooling, formalization scripts, and manuscript drafts are developed with AI assistance (Gemini 4 Neon xHigh); all mathematical statements, Lean 4 / Z3 proofs, and empirical benchmarks are independently machine-verified and human-reviewed.*

*Affiliation Disclaimer: This work is independent research by Jordan D. Endres and is not affiliated with, endorsed by, sponsored by, or officially connected to Google LLC, Google DeepMind, Alphabet Inc., or Springer Nature / Nature Portfolio. Preprints are self-published independent technical reports; any references to Gemini or Google products denote third-party tools used or evaluated, and all trademarks belong to their respective owners.*
