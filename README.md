# Jordan D. Endres

**Independent Researcher & Systems Engineer** — High-performance vector search, real Grassmannian line packings & spherical codes, SIMD systems engineering, and machine-checked formal verification of numerical algorithms.

**[jordanendres.com](https://jordanendres.com)** · **[Cone-RaBitQ Showcase](https://jordanendres.com/cone-rabitq)** · **[12 Grassmannian Records](https://jordanendres.com/grassmannian-records)** · **[jdendres93@gmail.com](mailto:jdendres93@gmail.com)**

---

### Research & Systems Focus

- **Vector Search & Quantization Theory** — Exact-tail distance error bounds, anisotropic & multi-cone embedding geometry, and zero-overhead SIMD FastScan integration (`RaBitQ`, `Faiss`, `AVX-512`, `AVX2`, `WASM SIMD128`).
- **Spherical Codes & Grassmannian Packings** — Multi-replica CUDA Riemannian L-BFGS with antipodal $\cosh$-LogSumExp annealing, Curvature-Corrected Sequential Linear Programming (CC-SLP) Maxwell jamming, and universal Delsarte–Levenshtein LP upper bounds.
- **Machine-Checked Numerical Verification** — Kernel-checked proofs in **Lean 4.36.0** (`Init`/`Std`-only, zero `sorryAx`, 1-ULP tight failing negative soundness gates) paired with nonlinear real-arithmetic **Z3** (`QF_NRA`) and `SymPy`/`SciPy` certificates.
- **Cross-Language Systems Parity** — Header-only **C++20** primitives with bit-exact **Python** (`nanobind`) and **JS/WASM** parity.

---

### Selected Publications & Open-Source Releases

#### 1. [Cone-RaBitQ](https://github.com/inSeas0n/Cone-RaBitQ) (`v1.0.0` · Dec 8, 2026)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24975818.svg)](https://doi.org/10.5281/zenodo.24975818) [![Verify C++20, Python, WASM & Formal Proofs](https://github.com/inSeas0n/Cone-RaBitQ/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/Cone-RaBitQ/actions/workflows/verify.yml)

**[Interactive Theorem Explorer](https://jordanendres.com/cone-rabitq)** · **[v1.0.0 Technical Report PDF](https://github.com/inSeas0n/Cone-RaBitQ/releases/tag/v1.0.0)** · **Zenodo DOI:** [`10.5281/zenodo.24975818`](https://doi.org/10.5281/zenodo.24975818) *(Concept: [`10.5281/zenodo.24975817`](https://doi.org/10.5281/zenodo.24975817))*

Cone-axis $\alpha^*$ orthogonal projection and exact-tail Spherical–Wilson error bounds for 1-bit, progressive `1+1`, and $B$-bit Extended RaBitQ across Cosine, Inner Product, and unnormalized $L_2$. Includes header-only C++20 AVX-512/AVX2 kernels, `0.0f` 3-way parity (`C++20` / `Python nanobind` / `JS WASM SIMD128`), 12 Lean 4.36.0 kernel proofs + factored Z3 `QF_NRA` certificates, native `RaBitQ-Library` and Meta `Faiss` adapters (`5.06×–5.43×` fewer reranks on GIST-1M at higher R@10), 4-regime benchmarks, and an 11-page standalone Technical Report.

#### 2. [Real Grassmannian Line Packing Records](https://github.com/inSeas0n/grassmannian-records) (`v1.0.0` · Dec 8, 2026)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24975415.svg)](https://doi.org/10.5281/zenodo.24975415) [![Verify Packings & Lean 4.36.0 Proofs](https://github.com/inSeas0n/grassmannian-records/actions/workflows/verify.yml/badge.svg)](https://github.com/inSeas0n/grassmannian-records/actions/workflows/verify.yml)

**[Full Showcase & Proofs](https://jordanendres.com/grassmannian-records)** · **[DSpace@MIT Format Archive](https://github.com/inSeas0n/grassmannian-records/releases/tag/v1.0.0)** · **Zenodo DOI:** [`10.5281/zenodo.24975415`](https://doi.org/10.5281/zenodo.24975415) *(Concept: [`10.5281/zenodo.24975413`](https://doi.org/10.5281/zenodo.24975413))*

**12 improved real Grassmannian line packings** ($n = 1$ subspaces in $\mathbb{R}^m$; $m = 8, 10, 11, 12$) strictly surpassing the December 8, 2026 entries of Henry Cohn's MIT table ([cohn.mit.edu/grassmannian/](https://cohn.mit.edu/grassmannian/)), verified with a zero-dependency exact rational Python checker (`SHA256SUMS.txt`) and **28 standalone `Init`-only Lean 4.36.0 kernel proofs** (12 positive witness certificates + 12 companion 1-ULP tight $10^{-12}$ negative gates + universal arbitrary-dimension Delsarte–Levenshtein upper bounds + core spherical coding theory).

| `(m, n, N)` | File | Prior MIT `d²` | New `d²` (Exact) | Gain `Δd²` | Lean 4 Lower (1-ULP) | Upper Bound |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `(8, 1, 56)` | [`8-1-56.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/8-1-56.txt) | `0.7751086506` | `0.775184302530` | `+0.0000756519` | `> 0.775184301605` | `≤ 49/60 = 0.8166666667` |
| `(8, 1, 60)` | [`8-1-60.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/8-1-60.txt) | `0.7642196488` | `0.764475788254` | `+0.0002561395` | `> 0.764475787297` | `≤ 21/26 = 0.8076923077` |
| `(8, 1, 64)` | [`8-1-64.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/8-1-64.txt) | `0.7558588647` | `0.756644438987` | `+0.0007855743` | `> 0.756644438108` | `≤ 4/5 = 0.8000000000` |
| `(8, 1, 67)` | [`8-1-67.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/8-1-67.txt) | `0.7519520329` | `0.752466533070` | `+0.0005145002` | `> 0.752466532114` | `≤ 469/590 = 0.7949152542` |
| `(8, 1, 68)` | [`8-1-68.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/8-1-68.txt) | `0.7518166838` | `0.752233947501` | `+0.0004172637` | `> 0.752233946509` | `≤ 119/150 = 0.7933333333` |
| `(8, 1, 72)` | [`8-1-72.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/8-1-72.txt) | `0.7504913975` | `0.750592597300` | `+0.0001011998` | `> 0.750592596955` | `≤ 63/80 = 0.7875000000` |
| `(8, 1, 76)` | [`8-1-76.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/8-1-76.txt) | `0.7500470209` | `0.750093842311` | `+0.0000468214` | `> 0.750093841259` | `≤ 133/170 = 0.7823529412` |
| `(10, 1, 64)` | [`10-1-64.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/10-1-64.txt) | `0.8625538365` | `0.862555942220` | `+0.0000021057` | `> 0.862555941399` | `≤ 8/9 = 0.8888888889` |
| `(11, 1, 56)` | [`11-1-56.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/11-1-56.txt) | `0.8925841307` | `0.892771483074` | `+0.0001873524` | `> 0.892771482931` | Welch: `0.9256198348` |
| `(12, 1, 60)` | [`12-1-60.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/12-1-60.txt) | `0.8989062320` | `0.899043710121` | `+0.0001374781` | `> 0.899043709430` | Welch: `0.9322033899` |
| `(12, 1, 63)` | [`12-1-63.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/12-1-63.txt) | `0.8968364230` | `0.897141723072` | `+0.0003053001` | `> 0.897141722640` | Welch: `0.9314516130` |
| `(12, 1, 64)` | [`12-1-64.txt`](https://github.com/inSeas0n/grassmannian-records/blob/main/packings/12-1-64.txt) | `0.8961411903` | `0.896861711365` | `+0.0007205211` | `> 0.896861710565` | Welch: `0.9312169313` |

---

### Core Stack

`C++20` · `AVX-512 / AVX2` · `CUDA` · `Python (nanobind)` · `WebAssembly SIMD128` · `Lean 4` · `Z3` · `SciPy / HiGHS` · `Faiss`
