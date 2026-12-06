# Jordan D. Endres

**Independent Researcher & Systems Engineer** — High-performance vector search, quantization theory, SIMD systems engineering, and formal verification of numerical algorithms.

**[jordanendres.com](https://jordanendres.com)** · **[Interactive Cone-RaBitQ Showcase](https://jordanendres.com/cone-rabitq)** · **[LinkedIn](https://www.linkedin.com/in/jordanendres/)** · **[jdendres93@gmail.com](mailto:jdendres93@gmail.com)**

---

### Research & Systems Focus

- **Vector Search & Quantization Theory** — Exact-tail distance error bounds, anisotropic & multi-cone embedding geometry, and zero-overhead SIMD FastScan integration (`RaBitQ`, `Faiss`, `AVX-512`, `AVX2`, `WASM SIMD128`).
- **Machine-Checked Numerical Verification** — Kernel-checked proofs in **Lean 4** (`Init`/`Std`-only, zero `sorryAx`) paired with nonlinear real-arithmetic **Z3** (`QF_NRA`) and `SymPy`/`SciPy` certificates.
- **Cross-Language Systems Parity** — Header-only **C++20** primitives with bit-exact **Python** (`nanobind`) and **JS/WASM** parity.

### Selected Work

- **[Cone-RaBitQ](https://github.com/inSeas0n/Cone-RaBitQ)** *(Open-source release scheduled December 20, 2026 — [interactive theorem explorer](https://jordanendres.com/cone-rabitq))*
  Cone-axis $\alpha^*$ orthogonal projection and exact-tail Spherical–Wilson error bounds for 1-bit, progressive `1+1`, and $B$-bit Extended RaBitQ across Cosine, Inner Product, and unnormalized $L_2$. Includes header-only C++20 AVX-512 kernels, 12 Lean 4.36.0 kernel proofs, native `RaBitQ-Library` and Meta `Faiss` adapters, 4-regime benchmarks, and a standalone Technical Report.

### Core Stack

`C++20` · `AVX-512 / AVX2` · `Python (nanobind)` · `WebAssembly SIMD128` · `Lean 4` · `Z3` · `Faiss`
