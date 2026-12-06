# Jordan D. Endres

**Independent Researcher** — High-performance vector search, quantization theory, SIMD systems engineering, and formal verification of numerical algorithms.

---

### Research & Systems Focus

- **Vector Search & Quantization Theory** — Exact-tail distance error bounds, anisotropic & multi-cone embedding geometry, and zero-overhead SIMD FastScan integration (`RaBitQ`, `Faiss`, `AVX-512`, `AVX2`, `WASM SIMD128`).
- **Machine-Checked Numerical Verification** — Kernel-checked proofs in **Lean 4** (`Init`/`Std`-only, zero `sorryAx`) paired with nonlinear real-arithmetic **Z3** (`QF_NRA`) and `SymPy`/`SciPy` certificates.
- **Cross-Language Systems Parity** — Header-only **C++20** primitives with bit-exact **Python** (`nanobind`) and **JS/WASM** parity.

### Selected Work

- **[Cone-RaBitQ](https://github.com/inSeas0n/Cone-RaBitQ)** *(Under Peer Review — PVLDB Vol. 20; artifact releasing upon submission)*
  Cone-axis $\alpha^*$ orthogonal projection and exact-tail Spherical–Wilson error bounds for 1-bit, progressive `1+1`, and $B$-bit Extended RaBitQ across Cosine, Inner Product, and unnormalized $L_2$. Includes header-only C++20 AVX-512 kernels, 12 Lean 4.36.0 kernel proofs, native `RaBitQ-Library` and Meta `Faiss` adapters, and reproducible 4-regime benchmarks.

### Core Stack

`C++20` · `AVX-512 / AVX2` · `Python (nanobind)` · `WebAssembly SIMD128` · `Lean 4` · `Z3` · `Faiss`

---

**Contact:** [jdendres93@gmail.com](mailto:jdendres93@gmail.com)
