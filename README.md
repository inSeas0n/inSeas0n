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

**Independent Researcher & Systems Engineer** (`Madison, WI`) — Certified discrete geometry, AVX-512/`sm_89` CUDA codecs & LLMs, and Pure-`Init` Lean 4/Z3 verification (**67 Zenodo repos**, **11,598 proofs**, `0 sorryAx`).

> **67-Repo · 4-Language · Pillar I–III Milestone:** 15 real-code `BugInjection/` security stacks across **Rust, Go, C11 & Python** (`158/158` CVEs disproved & caught, incl. CoreDNS v1.15.0 & aiohttp v3.14.5), Polar/`2E₈` quantizers (`PolarNestQuant`), silicon counterexample certification (`CounterexampleEngine`), `ConstellationCore v1.1.0` (`ByteSec`), and `dred-egglog v1.2.0` — explore all **67** repos at **[jordanendres.com/constellation](https://jordanendres.com/constellation)**, [CATALOG](docs/CATALOG.md), [SKILL.md](SKILL.md), [llms.txt](llms.txt), [catalog.json](catalog.json), [facts.json](facts.json), and [theorems.json](theorems.json).

> **Palomar Audit:** **65/65** Lean repos · **64 × 5/5** kernels (`lean`, `leanchecker`, `nanoda`, `con-leche`, `con-ron`) · **2,096** pinned `Challenge.lean` theorems (`1,656` zero-choice).

<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/research-map-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="assets/research-map-light.svg">
<img alt="Research Lineage Map (67 Repos)" src="assets/research-map-light.svg" width="100%">
</picture>
</p>

## Flagship Showcase (19 Flagships · 67/67 Zenodo DOIs · 8 Sub-Tracks)

Full 67-repo index, DOIs & BibTeX: [jordanendres.com/constellation](https://jordanendres.com/constellation) · [docs/CATALOG.md](docs/CATALOG.md) · [llms-full.txt](llms-full.txt).

### Pillar I — [Discrete Geometry & Algebraic Frontiers](https://jordanendres.com/records) (12 Repos)

`Packing & Codes` (7) · `Coverings & Quantizers` (5, +`polar-nest-quant`) — [CATALOG](docs/CATALOG.md)

| Flagship Repo | Verified Result |
|---|---|
| [grassmannian-records](https://github.com/inSeas0n/grassmannian-records) [v3.0.0](https://doi.org/10.5281/zenodo.25024246) | 124 MIT [22] + 10 P64 · 272 Lean |
| [spherical-codes-records](https://github.com/inSeas0n/spherical-codes-records) [v1.2.0](https://doi.org/10.5281/zenodo.25193555) | 105 KKT (17 dims) · 210 Lean |
| [lattice-covering-records](https://github.com/inSeas0n/lattice-covering-records) [v1.0.0](https://doi.org/10.5281/zenodo.25109001) | 8 Θ/γ records · 168 Init + 47 Mathlib |
| [lattice-quantizer-records](https://github.com/inSeas0n/lattice-quantizer-records) [v1.3.0](https://doi.org/10.5281/zenodo.25025975) | n=17..23 & 32D/64D SOTA + 0-MC NR16 & D7+ |
| [complex-projective-frontier](https://github.com/inSeas0n/complex-projective-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25240563) | 186 Lean · 43 GoS · 45 deg-8 LBs |
| [flagspeccert-frontier](https://github.com/inSeas0n/flagspeccert-frontier) [v1.0.0](https://doi.org/10.5281/zenodo.25338354) | 188 Lean · 6.7× ℚ-LDLᵀ · 40 Z3 |

### Pillar II — [SIMD/CUDA, LLM Runtime & Neural Packing](https://jordanendres.com/systems) (14 Repos)

`SIMD/CUDA` (5) · `LLM Runtime` (4) · `Neural Compilers` (5) — [CATALOG](docs/CATALOG.md)

| Flagship Repo | Verified Result |
|---|---|
| [Cone-RaBitQ](https://github.com/inSeas0n/Cone-RaBitQ) [v3.0.0](https://doi.org/10.5281/zenodo.25184750) | 1,887 QPS · 8.49 Bv/s · 61 Lean |
| [SphereLUT](https://github.com/inSeas0n/SphereLUT) [v2.2.0](https://doi.org/10.5281/zenodo.25451108) · [HF](https://huggingface.co/jdendres93/SphereLUT-Qwen3) | 14B: 231.6 Tools · 75% MATH · 32 Lean |
| [relu-cone-packing](https://github.com/inSeas0n/relu-cone-packing) [v1.0.0](https://doi.org/10.5281/zenodo.25262447) | 36 Lean · 4.79× AVX-512 · 16× SAE |
| [ez-lattice](https://github.com/inSeas0n/ez-lattice) [v2.0.0](https://doi.org/10.5281/zenodo.25325788) | 3,081 QPS · 8× sm_89 KV · 43 Lean |
| [grassmann-lora](https://github.com/inSeas0n/grassmann-lora) [v1.0.0](https://doi.org/10.5281/zenodo.25275842) | 112 Lean · -87.1% interf · SafeKV |

### Pillar III — [Formal Verification, Synthesis & Tooling](https://jordanendres.com/systems#math-abstract) (41 Repos)

`Systems Verifiers` (22, Rust/Go/C11/Python) · `Math/Crypto` (8) · `E-Graphs/Data/Tools` (11) — [CATALOG](docs/CATALOG.md)

| Flagship Repo | Verified Result |
|---|---|
| [MathAbstract](https://github.com/inSeas0n/MathAbstract) [v2.0.0](https://doi.org/10.5281/zenodo.25062816) | 423 Lean · 34 Mathlib families |
| [dred-egglog](https://github.com/inSeas0n/dred-egglog) [v1.2.0](https://doi.org/10.5281/zenodo.25502075) | 5,251× leaf · 57.3× Extract · 19 0-ax |
| [kernelguard-frontier](https://github.com/inSeas0n/kernelguard-frontier) [v1.1.0](https://doi.org/10.5281/zenodo.25316898) | 32 Lean + 42 certs · 32.8× DRed-HB |
| [bpfcert-frontier](https://github.com/inSeas0n/bpfcert-frontier) [v1.1.0](https://doi.org/10.5281/zenodo.25316889) | 46 Lean · 8/8 CVEs · 30.43× AVX-512 |
| [ckks-slot-compiler](https://github.com/inSeas0n/ckks-slot-compiler) [v1.1.0](https://doi.org/10.5281/zenodo.25316901) | 51 Lean · DRed-CC v2 · 21 sm_89 |
| [libcrux-codecert](https://github.com/inSeas0n/libcrux-codecert) [v1.0.0](https://doi.org/10.5281/zenodo.25445364) | 60 Lean · 9/9 BugInj · 3.42% TCB |
| [wasmtime-codecert](https://github.com/inSeas0n/wasmtime-codecert) [v1.0.0](https://doi.org/10.5281/zenodo.25448868) | 46 Lean · 9/9 BugInj · 1.38% TCB |
| [constellation-core](https://github.com/inSeas0n/constellation-core) [v1.1.0](https://doi.org/10.5281/zenodo.25484247) | 102 Canon (ByteSec) · 88.6% LOC cut |

## Stack & Licenses

- **Stack:** [jordanendres.com](https://jordanendres.com) · [CATALOG](docs/CATALOG.md) · C++20/C11 (`AVX-512+GFNI`), CUDA `sm_89`, Rust, Go, Python · Lean 4.36/4.37, Z3, Arb, Clarabel.
- **Licenses:** `CC0-1.0` (data) · `MIT`/`Apache-2.0` (code) · `CC-BY-4.0` (reports) · [jdendres93@gmail.com](mailto:jdendres93@gmail.com)

---

*Research tooling, formalization scripts, and manuscript drafts are developed with AI assistance (Gemini 4 Neon xHigh); all mathematical statements, Lean 4 / Z3 proofs, and empirical benchmarks are independently machine-verified and human-reviewed.*

*Affiliation Disclaimer: This work is independent research by Jordan D. Endres and is not affiliated with, endorsed by, sponsored by, or officially connected to Google LLC, Google DeepMind, Alphabet Inc., or Springer Nature / Nature Portfolio. Preprints are self-published independent technical reports; any references to Gemini or Google products denote third-party tools used or evaluated, and all trademarks belong to their respective owners.*
