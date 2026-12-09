# Jordan D. Endres

**Independent Researcher & Systems Engineer** — Discrete geometry & packing records (Grassmannian packings, spherical codes, lattice quantizers), high-performance SIMD vector search, and machine-checked formal verification of numerical algorithms.

**[jordanendres.com](https://jordanendres.com)** · **[Certified Records & Verifier](https://jordanendres.com/records)** · **[SIMD, Cone-RaBitQ & Synthesis](https://jordanendres.com/systems)** · **[Lab Notes & Honest Kills](https://jordanendres.com/notes)** · **[jdendres93@gmail.com](mailto:jdendres93@gmail.com)**

---

### Research & Systems Focus

- **Discrete Geometry & Certified Packings** — Native CUDA Riemannian L-BFGS / Flash-LogSumExp and exact-simplicial Augmented Lagrangian minimax jamming, QR-gauge Sequential LP + over-constrained Newton–KKT polishing, universal Delsarte–Levenshtein LP upper bounds, and Conway–Sloane laminated dual lattice quantizers.
- **Vector Search & Quantization Theory** — Exact-tail Spherical–Wilson distance error bounds, anisotropic & multi-cone embedding geometry, exact-integer Nested Voronoi (`E₈`, `BW₁₆`, `Λ₂₄`) codecs, and zero-overhead SIMD FastScan (`RaBitQ`, `Faiss`, `AVX-512`, `GFNI`, `AVX2`, `WASM SIMD128`).
- **Machine-Checked Numerical Verification** — Standalone kernel-checked proofs in **Lean 4.36.0** (`Init`-only, zero `sorryAx`, zero `native_decide`, zero `Classical.choice` on witness certificates, 1-ULP tight failing negative soundness gates) paired with nonlinear real-arithmetic **Z3** (`QF_NRA`) certificates.
- **Cross-Language Systems Parity** — Header-only **C++20** primitives with bit-exact **Python** (`nanobind`) and **JS/WASM** parity.

---

### Selected Publications & Open-Source Releases

#### 1. [Real Grassmannian Line & Subspace Packing Records](https://github.com/inSeas0n/grassmannian-records) (`v3.0.0` · Dec 9, 2026)
[![v3.0.0 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25024246.svg)](https://doi.org/10.5281/zenodo.25024246) [![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24975413.svg)](https://doi.org/10.5281/zenodo.24975413) [![Verify Packings & Lean 4.36.0 Proofs](https://github.com/inSeas0n/grassmannian-records/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/grassmannian-records/actions/workflows/verify.yml)

**[Interactive Showcase & Proofs](https://jordanendres.com/grassmannian-records)** · **[Records Hub & Subspace Table](https://jordanendres.com/records#grassmannian)** · **[v3.0.0 Release Archive (`CC0-1.0` / `MIT`)](https://github.com/inSeas0n/grassmannian-records/releases/tag/v3.0.0)** · **`v3.0.0` DOI:** [`10.5281/zenodo.25024246`](https://doi.org/10.5281/zenodo.25024246) *(Concept: [`10.5281/zenodo.24975413`](https://doi.org/10.5281/zenodo.24975413))*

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

#### 2. [Improved Spherical Codes](https://github.com/inSeas0n/spherical-codes-records) (`v1.0.0` · Dec 9, 2026)
[![Verify Spherical Codes & Lean 4.36.0 Proofs](https://github.com/inSeas0n/spherical-codes-records/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/spherical-codes-records/actions/workflows/verify.yml) [![Data License: CC0-1.0](https://img.shields.io/badge/Data%20%26%20Proofs-CC0--1.0-lightgrey.svg)](https://github.com/inSeas0n/spherical-codes-records/blob/main/LICENSE-DATA-CC0)

**[Spherical Codes Showcase](https://jordanendres.com/records#spherical-codes)** · **[v1.0.0 Release Archive (`CC0-1.0` / `MIT`)](https://github.com/inSeas0n/spherical-codes-records/releases/tag/v1.0.0)** · **Target Table:** [spherical-codes.org](https://spherical-codes.org/)

**81 KKT-optimal (`kkt_res <= 7.66e-8`), strictly non-redundant spherical codes** across **9 dimensions** (`D = 8, 12, 16, 17, 18, 21, 24, 25, 31`) strictly improving the maximal pairwise inner product (`ceil12`) over the pinned December 9, 2026 `spherical-codes.org` table, plus **63 additional non-redundant tier-2 archival codes** (`144` total). Backed by a zero-dependency exact rational Python verifier (`SHA256SUMS.txt`, 319 files) and **162 standalone `Init`-only Pure-`Nat` Lean 4.36.0 kernel proofs** (81 positive witness certificates + 81 companion 1-ULP tight negative soundness gates).

#### 3. [Cone-RaBitQ](https://github.com/inSeas0n/Cone-RaBitQ) (`v1.0.0` · Dec 8, 2026)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24975818.svg)](https://doi.org/10.5281/zenodo.24975818) [![Verify C++20, Python, WASM & Formal Proofs](https://github.com/inSeas0n/Cone-RaBitQ/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/Cone-RaBitQ/actions/workflows/verify.yml)

**[Interactive Theorem Explorer](https://jordanendres.com/cone-rabitq)** · **[Systems & Pareto Hub](https://jordanendres.com/systems)** · **[v1.0.0 Technical Report PDF](https://github.com/inSeas0n/Cone-RaBitQ/releases/tag/v1.0.0)** · **Zenodo DOI:** [`10.5281/zenodo.24975818`](https://doi.org/10.5281/zenodo.24975818) *(Concept: [`10.5281/zenodo.24975817`](https://doi.org/10.5281/zenodo.24975817))*

Cone-axis $\alpha^*$ orthogonal projection and exact-tail Spherical–Wilson error bounds for 1-bit, progressive `1+1`, and $B$-bit Extended RaBitQ across Cosine, Inner Product, and unnormalized $L_2$. Includes header-only C++20 AVX-512/AVX2 kernels, `0.0f` 3-way parity (`C++20` / `Python nanobind` / `JS WASM SIMD128`), 12 Lean 4.36.0 kernel proofs + factored Z3 `QF_NRA` certificates, native `RaBitQ-Library` and Meta `Faiss` adapters (`5.06×–5.43×` fewer reranks on GIST-1M at higher R@10), 4-regime benchmarks, and an 11-page standalone Technical Report.

---

### Core Stack

`C++20` · `AVX-512 / GFNI / AVX2` · `CUDA` · `Python (nanobind)` · `WebAssembly SIMD128` · `Lean 4` · `Z3` · `SciPy / HiGHS` · `Faiss`

*Research tooling and formalization scripts are developed with AI assistance (**Gemini 4 Neon xHigh**); all mathematical results, Lean 4 / Z3 proofs, and empirical benchmarks are independently machine-verified and human-reviewed.*
