# Jordan D. Endres

**Independent Researcher & Systems Engineer** — High-performance vector search, real Grassmannian packings & spherical codes, SIMD systems engineering, and machine-checked formal verification of numerical algorithms.

**[jordanendres.com](https://jordanendres.com)** · **[Cone-RaBitQ Showcase](https://jordanendres.com/cone-rabitq)** · **[121 Grassmannian Records](https://jordanendres.com/grassmannian-records)** · **[jdendres93@gmail.com](mailto:jdendres93@gmail.com)**

---

### Research & Systems Focus

- **Vector Search & Quantization Theory** — Exact-tail distance error bounds, anisotropic & multi-cone embedding geometry, and zero-overhead SIMD FastScan integration (`RaBitQ`, `Faiss`, `AVX-512`, `AVX2`, `WASM SIMD128`).
- **Spherical Codes & Grassmannian Packings** — Native CUDA Riemannian L-BFGS / Flash-LogSumExp and exact-simplicial Augmented Lagrangian minimax jamming, QR-gauge Sequential LP + over-constrained Newton–KKT polishing, and universal Delsarte–Levenshtein LP upper bounds.
- **Machine-Checked Numerical Verification** — Standalone kernel-checked proofs in **Lean 4.36.0** (`Init`-only, zero `sorryAx`, zero `native_decide`, zero `Classical.choice` on witness certificates, 1-ULP tight failing negative soundness gates) paired with nonlinear real-arithmetic **Z3** (`QF_NRA`) certificates.
- **Cross-Language Systems Parity** — Header-only **C++20** primitives with bit-exact **Python** (`nanobind`) and **JS/WASM** parity.

---

### Selected Publications & Open-Source Releases

#### 1. [Real Grassmannian Line Packing Records](https://github.com/inSeas0n/grassmannian-records) (`v2.0.0` · Dec 8, 2026)
[![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24975413.svg)](https://doi.org/10.5281/zenodo.24975413) [![Verify Packings & Lean 4.36.0 Proofs](https://github.com/inSeas0n/grassmannian-records/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/grassmannian-records/actions/workflows/verify.yml)

**[Full Showcase & Proofs](https://jordanendres.com/grassmannian-records)** · **[DSpace@MIT Format Archive](https://github.com/inSeas0n/grassmannian-records/releases/tag/v2.0.0)** · **`v2.0.0` DOI:** [`10.5281/zenodo.24986026`](https://doi.org/10.5281/zenodo.24986026) *(Concept: [`10.5281/zenodo.24975413`](https://doi.org/10.5281/zenodo.24975413))*

**121 improved real Grassmannian line packings** ($n = 1$ subspaces in $\mathbb{R}^m$ across nine dimensions $m = 6, 7, 8, 9, 10, 11, 12, 15, 16$) strictly surpassing the December 8, 2026 entries of Henry Cohn's MIT table ([cohn.mit.edu/grassmannian/](https://cohn.mit.edu/grassmannian/)), verified with a zero-dependency exact rational Python checker (`SHA256SUMS.txt`), zero monotonicity inversions, 121/121 strict KKT optimality (108/121 full Maxwell rank), and **246 standalone `Init`-only Lean 4.36.0 kernel proofs** (121 positive witness certificates + 121 companion 1-ULP tight $10^{-12}$ negative soundness gates + universal arbitrary-dimension Delsarte–Levenshtein upper bounds + core spherical coding theory).

| Dimension $m$ | Records | Range | Max Gain $\Delta d^2$ | Standout Record |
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

#### 2. [Cone-RaBitQ](https://github.com/inSeas0n/Cone-RaBitQ) (`v1.0.0` · Dec 8, 2026)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24975818.svg)](https://doi.org/10.5281/zenodo.24975818) [![Verify C++20, Python, WASM & Formal Proofs](https://github.com/inSeas0n/Cone-RaBitQ/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/Cone-RaBitQ/actions/workflows/verify.yml)

**[Interactive Theorem Explorer](https://jordanendres.com/cone-rabitq)** · **[v1.0.0 Technical Report PDF](https://github.com/inSeas0n/Cone-RaBitQ/releases/tag/v1.0.0)** · **Zenodo DOI:** [`10.5281/zenodo.24975818`](https://doi.org/10.5281/zenodo.24975818) *(Concept: [`10.5281/zenodo.24975817`](https://doi.org/10.5281/zenodo.24975817))*

Cone-axis $\alpha^*$ orthogonal projection and exact-tail Spherical–Wilson error bounds for 1-bit, progressive `1+1`, and $B$-bit Extended RaBitQ across Cosine, Inner Product, and unnormalized $L_2$. Includes header-only C++20 AVX-512/AVX2 kernels, `0.0f` 3-way parity (`C++20` / `Python nanobind` / `JS WASM SIMD128`), 12 Lean 4.36.0 kernel proofs + factored Z3 `QF_NRA` certificates, native `RaBitQ-Library` and Meta `Faiss` adapters (`5.06×–5.43×` fewer reranks on GIST-1M at higher R@10), 4-regime benchmarks, and an 11-page standalone Technical Report.

---

### Core Stack

`C++20` · `AVX-512 / AVX2` · `CUDA` · `Python (nanobind)` · `WebAssembly SIMD128` · `Lean 4` · `Z3` · `SciPy / HiGHS` · `Faiss`

*Research tooling and formalization scripts are developed with AI assistance (**Gemini 4 Neon xHigh**); all mathematical results, Lean 4 / Z3 proofs, and empirical benchmarks are independently machine-verified and human-reviewed.*
