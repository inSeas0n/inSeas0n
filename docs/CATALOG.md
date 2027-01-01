# @inSeas0n Full Research Catalog (119 Archived Repositories)

Offloaded L2 reference companion to [`../README.md`](../README.md). Machine-readable index: [`../llms.txt`](../llms.txt) · [`../llms-full.txt`](../llms-full.txt) · [`../catalog.json`](../catalog.json).

> **Palomar Multi-Kernel Audit Rollup:** **116/117** Lean repos (`116 × 5/5` paranoid kernels + `0` Mathlib4 challenge) · **5,608** axiom-pinned `Challenge.lean` theorems (`2,759` zero-axiom, `5,037` zero-choice).

## Cross-Repo Lineage

- **`spherical-codes-records`** -> **`lattice-quantizer-records`**: packing geometry -> Voronoi quantizers
- **`lattice-quantizer-records`** -> **`lattice-simd`**: E8 / BW16 / Leech24 -> AVX-512 & sm_89 silicon
- **`lattice-simd`** -> **`Cone-RaBitQ`**: GFNI-Golay/Leech -> 1,887 QPS vector search
- **`lattice-simd`** -> **`SphereLUT`**: Dual-Bent K(4) & PTQ audit -> 0-mul LLM runtime
- **`lattice-simd`** -> **`ez-lattice`**: E8 / BW16 / Leech24 -> anisotropic mixed-lattice DP
- **`Cone-RaBitQ`** -> **`ez-lattice`**: GFNI-Golay/Leech & SW -> progressive Split-Slab & KV
- **`spherical-codes-records`** -> **`relu-cone-packing`**: one-sided spherical cones -> SAE & MoE routers
- **`grassmannian-records`** -> **`erasure-frames-frontier`**: subspace packings -> erasure-robust frames
- **`grassmannian-records`** -> **`complex-projective-frontier`**: real Gr(n,m) -> complex CP^{d-1} packings
- **`deletion-labs-frontier`** -> **`probe-codebook-frontier`**: exact-integer CUDA search -> Z[i] MIMO radar
- **`MathAbstract`** -> **`dred-egglog`**: e-graph synthesis -> decremental proof-carrying egglog
- **`SphereLUT`** -> **`zklut-frontier`**: Dual-Bent K(4) FWHT16 -> PQ lookup-native zkML
- **`dred-egglog`** -> **`kernelguard-frontier`**: DRed-CC incremental DAG -> DRed-HB GPU kernel verifier
- **`dred-egglog`** -> **`bpfcert-frontier`**: decremental e-graphs -> EqSat-AI eBPF verifier
- **`dred-egglog`** -> **`ckks-slot-compiler`**: DRed-CC v2 e-graphs -> proof-carrying CKKS slot compiler
- **`safebarrier-av`** -> **`reltaylor-fp`**: Clarabel exact-Q certs -> Farkas Taylor-model FP repair
- **`high-d-spherical-coverings`** -> **`cover-ttc`**: S^3-S^5 certified templates -> Q-Cover-TTC test-time compute
- **`SphereLUT`** -> **`codeccert-frontier`**: Dual-Bent K(4) & GGML codecs -> 36-pair proof-carrying codec compiler
- **`dred-egglog`** -> **`einsumcert-frontier`**: e-graph extraction -> witnessed einsum & tiled layout compiler
- **`reltaylor-fp`** -> **`certflow-frontier`**: outward FP rounding -> quantized DNN certifier compiler
- **`SphereLUT`** -> **`tokencert-frontier`**: Canonical-BPE Byte-DFA -> BPE left-ripple & streaming splice certifier
- **`dred-egglog`** -> **`datalog-guard-frontier`**: DRed retraction -> decremental Datalog capability reference monitor
- **`datalog-guard-frontier`** -> **`sqlcert-frontier`**: Datalog integrity -> U-expression SQL equivalence & fan-out guard
- **`kernelguard-frontier`** -> **`weakmemcert-frontier`**: happens-before graphs -> KAT weak-memory SC-robustness & fence synth
- **`safebarrier-av`** -> **`costcert-frontier`**: Clarabel exact-Q Farkas -> WCET & CoreFi real-time cost certifier
- **`safebarrier-av`** -> **`probcert-frontier`**: exact-Q certificate emitters -> signed probabilistic loop & Bezoutian certifier
- **`dred-egglog`** -> **`eqabscert-frontier`**: decremental e-graphs -> flow-sensitive abstract-interp EqSat & B-hyperpaths
- **`Cone-RaBitQ`** -> **`vistacert-frontier`**: verifiable ANN & multiset conservation -> 2,144x semantic-facet RAG
- **`lattice-simd`** -> **`simdcert-frontier`**: AVX-512+GFNI intrinsics -> cross-ISA SIMD, GFNI AES & MLIR certifier
- **`bpfcert-frontier`** -> **`typeconfguard-frontier`**: boundary soundness -> MCP/contract type-confusion & graded effects
- **`sqlcert-frontier`** -> **`chopcert-frontier`**: SQL integrity constraints -> trigger-aware chopping & Lipton movers
- **`probcert-frontier`** -> **`statcert-frontier`**: exact probabilistic certificates -> blind-holdout & Ville/Simon study-design types
- **`dred-egglog`** -> **`fusecert-frontier`**: retractable e-graph keys & folds -> traversal fusion, ADT bit-layouts & RW certs
- **`spherical-codes-records`** -> **`flagspeccert-frontier`**: KKT spherical contact graphs -> exact-Q Lovasz-Theta & tau-Cheeger audits
- **`qldpc-frontier`** -> **`flagspeccert-frontier`**: BB72/BB144 Tanner graphs -> bipartite tau=1 & Lovasz-Theta certification
- **`dred-egglog`** -> **`flagspeccert-frontier`**: e-graph connectivity -> Ramanujan 2-lift & spectral cut-Rayleigh checks
- **`statcert-frontier`** -> **`fdrcert-frontier`**: study-design e-values & holdouts -> weighted BH, compound SL, ordered fallback, p-carving & TV-RIPr
- **`qldpc-frontier`** -> **`entanglecert-frontier`**: quantum circuits & exact-Q certificates -> PPT-squared toroidal cores, NPT bound entanglement, NPA & GKSL
- **`spherical-codes-records`** -> **`finiteinfocert-frontier`**: spherical packing geometry -> VURC Gaussian-MAC concentric shells, ORBGRAND & tensor Reed-Muller
- **`zklut-frontier`** -> **`libcrux-codecert`**: post-quantum lattice crypto proofs -> real-code cryspen/libcrux ML-KEM verification & BugInjection disproofs
- **`bpfcert-frontier`** -> **`libcrux-codecert`**: real-CVE formal audit & Palomar kernels -> 9/9 TempDir CVE-reintroduction & 3.42% trust boundary

---

## Pillar I — Discrete Geometry & Algebraic Frontiers

Certified packings, coverings, vector quantizers, and combinatorial sequences backed by exact arithmetic and pure Init-only Lean 4 proofs.

### [grassmannian-records](https://github.com/inSeas0n/grassmannian-records) (`v3.3.0` · `2026-12-30` · `packing-codes` · Flagship)

**Version DOI:** [`10.5281/zenodo.25786859`](https://doi.org/10.5281/zenodo.25786859) · **Concept DOI:** [`10.5281/zenodo.24975413`](https://doi.org/10.5281/zenodo.24975413) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/grassmannian-records](https://jordanendres.com/grassmannian-records) · **Preprint:** [8 pp PDF](https://jordanendres.com/papers/grassmannian-records.pdf)

KKT-optimal real Grassmannian line packings across 9 dimensions plus 13 pure-Nat Lean-certified higher-rank subspace packings (124 merged live into Henry Cohn's MIT table as ref [22]: 121 Gr(1,m) + Gr(4,8) N=34, 73 & Gr(4,11) N=56) and 10 accepted MinMax Arena P64 Gr(2,d) records; v3.3.0 adds live MIT world records Gr(1,8) N=50 and Gr(1,9) N=56 with Pure-Init Lean 4.36.0 certs and 7-kernel Palomar seal atop v3.1.0's Gr(4,11) N=56 world record (d_c^2 = 2.591475391287).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `46` axiom-pinned theorems (`46` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/grassmannian-records/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/grassmannian-records/blob/main/comparator.json)
- **Primary Verification:** `python3 verify_submission.py --check-sha256 --check-consistency`
- **Related:** [`spherical-codes-records`](https://github.com/inSeas0n/spherical-codes-records), [`complex-projective-frontier`](https://github.com/inSeas0n/complex-projective-frontier), [`erasure-frames-frontier`](https://github.com/inSeas0n/erasure-frames-frontier)

<details>
<summary>BibTeX (grassmannian-records v3.3.0)</summary>

```bibtex
@dataset{endres2026grassmannian,
  author       = {Jordan D. Endres},
  title        = {Real Grassmannian Line & Subspace Packing Records (122 Gr(1, m) + 13 Lean-Certified Gr(n >= 2, m) + 10 P64 Records) with 274 Lean 4.36.0 Kernel Certificates},
  year         = {2026},
  month        = dec,
  version      = {3.3.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25786859},
  url          = {https://doi.org/10.5281/zenodo.25786859}
}
```

</details>

### [spherical-codes-records](https://github.com/inSeas0n/spherical-codes-records) (`v1.3.0` · `2026-12-30` · `packing-codes` · Flagship)

**Version DOI:** [`10.5281/zenodo.25784361`](https://doi.org/10.5281/zenodo.25784361) · **Concept DOI:** [`10.5281/zenodo.25025971`](https://doi.org/10.5281/zenodo.25025971) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/records#spherical-codes](https://jordanendres.com/records#spherical-codes) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/spherical-codes-records.pdf)

Two v1.3.0 GEO-06 certified world records — (11, 302) (0.455292152500) and K(14, 3/10) >= 192 (0.299477022614) — plus Pure-Init Lean 4.36.0 Fibered LP duality (arXiv:2607.25254, 20 theorems, 64 golden vectors) paired with 105 KKT-optimal spherical codes across 17 dimensions (+ 63 tier-2 codes) beating pinned spherical-codes.org baselines across 222 Lean 4.36.0 files (112 pos + 110 neg, 38 Palomar 5-kernel theorems, 0 Classical.choice).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `38` axiom-pinned theorems (`38` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/spherical-codes-records/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/spherical-codes-records/blob/main/comparator.json)
- **Primary Verification:** `python3 scripts/verify_codes.py --check-sha256`
- **Related:** [`grassmannian-records`](https://github.com/inSeas0n/grassmannian-records), [`lattice-quantizer-records`](https://github.com/inSeas0n/lattice-quantizer-records), [`relu-cone-packing`](https://github.com/inSeas0n/relu-cone-packing)

<details>
<summary>BibTeX (spherical-codes-records v1.3.0)</summary>

```bibtex
@dataset{endres2026sphericalcodes,
  author       = {Jordan D. Endres},
  title        = {Improved Spherical Codes Across 17 Dimensions: 105 KKT Records, GEO-06 World Records, and Pure-Init Lean 4.36.0 Fibered LP Duality},
  year         = {2026},
  month        = dec,
  version      = {1.3.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25784361},
  url          = {https://doi.org/10.5281/zenodo.25784361}
}
```

</details>

### [lattice-covering-records](https://github.com/inSeas0n/lattice-covering-records) (`v1.0.0` · `2026-12-12` · `coverings-quantizers` · Flagship)

**Version DOI:** [`10.5281/zenodo.25109001`](https://doi.org/10.5281/zenodo.25109001) · **Concept DOI:** [`10.5281/zenodo.25109000`](https://doi.org/10.5281/zenodo.25109000) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/records#lattice-coverings](https://jordanendres.com/records#lattice-coverings) · **Preprint:** [6 pp PDF](https://jordanendres.com/papers/lattice-covering-records.pdf)

Eight machine-checked open world records for lattice covering thickness (Θ₁₃, Θ₁₅, Θ₂₁) and packing-covering constant (γ₁₃, γ₁₅, γ₁₈, γ₁₉, γ₂₁) plus an L₁₂,₅(79/100) ground-truth control, certified with zero floating-point arithmetic over 12,979 exact rational McCormick/FBBT/Neumaier–Shcherbina B&B leaves, 168-job pure-Init Lean 4.36.0 kernel certificates, and 47 Mathlib4 theorems closing both EuclideanSpace.volume_ball and [L_{n,m} : ℤⁿ] = m.

- **Epistemic Tiers:** `LEAN_KERNEL, MATHLIB4, EXACT_RATIONAL`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `11` axiom-pinned theorems (`0` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/lattice-covering-records/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/lattice-covering-records/blob/main/comparator.json)
- **Primary Verification:** `pytest tests/ -v && python3 verify_coverings_exact.py`
- **Related:** [`high-d-spherical-coverings`](https://github.com/inSeas0n/high-d-spherical-coverings), [`lattice-quantizer-records`](https://github.com/inSeas0n/lattice-quantizer-records), [`grassmannian-records`](https://github.com/inSeas0n/grassmannian-records)

<details>
<summary>BibTeX (lattice-covering-records v1.0.0)</summary>

```bibtex
@dataset{Endres2026LatticeCoveringRecords,
  author       = {Jordan D. Endres},
  title        = {Machine-Checked High-Dimensional Lattice Covering and Packing-Covering Records (n = 13, 15, 18, 19, 21) via Exact Rational Branch-and-Bound and Lean 4 + Mathlib4},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25109001},
  url          = {https://doi.org/10.5281/zenodo.25109001}
}
```

</details>

### [high-d-spherical-coverings](https://github.com/inSeas0n/high-d-spherical-coverings) (`v1.0.0` · `2026-12-12` · `coverings-quantizers`)

**Version DOI:** [`10.5281/zenodo.25108994`](https://doi.org/10.5281/zenodo.25108994) · **Concept DOI:** [`10.5281/zenodo.25108993`](https://doi.org/10.5281/zenodo.25108993) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/records#spherical-coverings](https://jordanendres.com/records#spherical-coverings) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/high-d-spherical-coverings.pdf)

86 exact 0-drift Degree-1 Ray-Shooting certified higher-dimensional spherical coverings spanning 12,385 oriented simplices across S³ (39), S⁴ (28), and S⁵ (19), verified by a zero-dependency bare-stdlib Python 3 exact rational Bareiss/polar-polytope checker with 14 built-in negative tamper controls (including 2-sheet and 4-sheet branched covers).

- **Epistemic Tiers:** `EXACT_RATIONAL`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `27` axiom-pinned theorems (`27` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/high-d-spherical-coverings/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/high-d-spherical-coverings/blob/main/comparator.json)
- **Primary Verification:** `python3 verify_coverings.py --check-sha256`
- **Related:** [`lattice-covering-records`](https://github.com/inSeas0n/lattice-covering-records), [`spherical-codes-records`](https://github.com/inSeas0n/spherical-codes-records), [`grassmannian-records`](https://github.com/inSeas0n/grassmannian-records)

<details>
<summary>BibTeX (high-d-spherical-coverings v1.0.0)</summary>

```bibtex
@dataset{endres2026highdsphericalcoverings,
  author       = {Jordan D. Endres},
  title        = {Eighty-Six Exact-Verified Spherical Coverings of S^3, S^4, and S^5 with Degree-1 Ray-Shooting Rational Certificates},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25108994},
  url          = {https://doi.org/10.5281/zenodo.25108994}
}
```

</details>

### [lattice-quantizer-records](https://github.com/inSeas0n/lattice-quantizer-records) (`v1.3.0` · `2026-12-23` · `coverings-quantizers` · Flagship)

**Version DOI:** [`10.5281/zenodo.25552938`](https://doi.org/10.5281/zenodo.25552938) · **Concept DOI:** [`10.5281/zenodo.25025975`](https://doi.org/10.5281/zenodo.25025975) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/records#lattice-quantizers](https://jordanendres.com/records#lattice-quantizers) · **Preprint:** [13 pp PDF](https://jordanendres.com/papers/lattice-quantizer-records.pdf)

Three-pillar release with strict epistemic separation between zero-Monte-Carlo mathematical proofs and unbiased FP64 Monte Carlo records: (1) Single-lattice n = 17..23 frontier (Steiner S(5,8,24) parametric Λ₁₇*..Λ₁₉* sharpened via 6.44B/4.29B/10.87B zero-tree-search Rao-Blackwell benchmarks, Λ₁₉*(1.017814) = 0.067588466 ± 6.84e-8, exact Λ₁₇*(s) Voronoi phase-stability bracket √(7/6) < s*₁₇ < √(6/5), plus rigid duals Λ₂₀*..Λ₂₃*); (2) Track 1A Lean 4.36.0 + 400-bit/160-bit Arb Multi-Shell Deeb strict local-optimality proofs for Λ₂₂ (>=+3.14%), Λ₂₃* (>=+1.54%), and Λ₂₂* (>=+0.73%) plus documented Stab(z)-anisotropy obstruction on Λ₂₁*/Λ₂₀*; (3) Track 1B multi-coset periodic non-lattice quantizers beating single-lattice SOTA in n = 7, 9..17 (67.1M-pair NR₁₇ showdown, zero-MC proof G(NR₁₆) <= 0.068106535 < 0.068124209 <= G(BW₁₆), exact Θ(NR₁₆) = 2π⁸/315, pure-Lean G(D₇⁺) < G(E₇*)), plus new 32D/64D two-level Construction-C quantizers decoded via exact warp-shuffle RM(3,5)/RM(4,6) Viterbi DP (<= 7.1e-15 parity): 32D Schur d_H=12 ceiling proof, index-2 lattice BW32_idx2_d12 (0.0655205, +25.8σ < BW₃₂), strict non-lattices BCH32_K32 (0.0653361, +82.9σ < Torquato UB) and NR32_C_K8 (0.0653426, +42σ < identical-weight-enumerator BCH32_K8), and 64D Schur-closed RM(2,6) lattices reaching 0.0627132.

- **Epistemic Tiers:** `LEAN_KERNEL, ARB_RIGOROUS, FP64_MC_FRONTIER`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `12` axiom-pinned theorems (`1` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/lattice-quantizer-records/blob/main/multishell_deeb/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/lattice-quantizer-records/blob/main/comparator.json)
- **Primary Verification:** `python3 verify_quantizers.py --samples 32 --periodic-samples 4 --check-sha256 && pytest tests/ -q`
- **Related:** [`lattice-simd`](https://github.com/inSeas0n/lattice-simd), [`spherical-codes-records`](https://github.com/inSeas0n/spherical-codes-records), [`lattice-covering-records`](https://github.com/inSeas0n/lattice-covering-records)

<details>
<summary>BibTeX (lattice-quantizer-records v1.3.0)</summary>

```bibtex
@dataset{endres2026latticequantizers,
  author       = {Jordan D. Endres},
  title        = {High-Dimensional Lattice and Periodic Vector Quantizers: Leech-Section Anisotropy (n = 17..23), Formal Multi-Shell Deeb Proofs, Zero-MC Proofs G(NR_16) < G(BW_16) and G(D_7^+) < G(E_7^*), and 32D/64D Construction C},
  year         = {2026},
  month        = dec,
  version      = {1.3.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25552938},
  url          = {https://doi.org/10.5281/zenodo.25552938}
}
```

</details>

### [deletion-labs-frontier](https://github.com/inSeas0n/deletion-labs-frontier) (`v1.0.0` · `2026-12-14` · `coverings-quantizers`)

**Version DOI:** [`10.5281/zenodo.25193546`](https://doi.org/10.5281/zenodo.25193546) · **Concept DOI:** [`10.5281/zenodo.25193545`](https://doi.org/10.5281/zenodo.25193545) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/records#deletion-labs](https://jordanendres.com/records#deletion-labs) · **Preprint:** [12 pp PDF](https://jordanendres.com/papers/deletion-labs-frontier.pdf)

Formal, analytic, and computational foundation for minimax single- and multi-deletion Low-Autocorrelation Binary Sequences (Deletion-LABS, MinMax Arena P102): (1) 26 zero-sorry Init-only Lean 4.36.0 theorems + 3 failing negative controls certifying Z₂×Z₂ symmetry collapse, 2- and 3-block Cross-Cut Decompositions, Universal Cross-Cut Parseval, t-deletion mod-4 parity, Mertens pruning, GPU Gray updates, and exact integer/Z[√71] Legendre ceiling certificates; (2) Mixed Weil–Perel'muter cross-shift lemma and exact fixed-t Rotated Legendre ceilings 12/7 (t=1) and globally Bernstein-certified (326328−852√71)/244349 ≈ 1.3061 across 13 chambers (t=2), plus unimodular and M-harmonic Fresnel chirp universal ζ(5) floor (2.9411) and Diophantine (1,-3;3,3) resonance verified through n=262,144; (3) Zero-spill sm_89 SWAR+dp4a exact certification of n=40..47 (1,192/1,192 audited SHA-256 shards, 4.19M CPU leaf replays, 190.25 Gseq/s) and blind L₄-Tabu discovery breaking F_del = 3.0188 at n = 200.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_EXHAUSTIVE, GPU_DISCOVERY`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `26` axiom-pinned theorems (`26` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/deletion-labs-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/deletion-labs-frontier/blob/main/comparator.json)
- **Primary Verification:** `python3 verify_all.py`
- **Related:** [`probe-codebook-frontier`](https://github.com/inSeas0n/probe-codebook-frontier), [`erasure-frames-frontier`](https://github.com/inSeas0n/erasure-frames-frontier), [`complex-projective-frontier`](https://github.com/inSeas0n/complex-projective-frontier)

<details>
<summary>BibTeX (deletion-labs-frontier v1.0.0)</summary>

```bibtex
@software{endres2026deletionlabs,
  author       = {Jordan D. Endres},
  title        = {Deletion-Robust Low-Autocorrelation Binary Sequences: Exact Symmetry Collapse, General t-Deletion Legendre Ceilings, Fresnel Chirp zeta(5) Resonance Theory, and Exact Optima Through n = 47},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25193546},
  url          = {https://doi.org/10.5281/zenodo.25193546}
}
```

</details>

### [erasure-frames-frontier](https://github.com/inSeas0n/erasure-frames-frontier) (`v1.1.0` · `2026-12-21` · `packing-codes`)

**Version DOI:** [`10.5281/zenodo.25509356`](https://doi.org/10.5281/zenodo.25509356) · **Concept DOI:** [`10.5281/zenodo.25201450`](https://doi.org/10.5281/zenodo.25201450) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/records#erasure-frames](https://jordanendres.com/records#erasure-frames) · **Preprint:** [9 pp PDF](https://jordanendres.com/papers/erasure-frames-frontier.pdf)

Formal, analytic, algebraic, and empirical study of extremal volume-robust measurement frames V_min(d,n) (MinMax Arena P65): (1) Grassmannian/Parseval Volume-Ratio Monotonicity Tower (crediting Ethan Hendren's prior Parseval duality, link/deletion monotonicity, exact rank-2/(d,d+2)/(3,6)/(3,7)/(3,8) optima & unit-vector transfer in 10.5281/zenodo.24698146 and 10.5281/zenodo.24987005, propagating his (3,7)/(3,8) optima to sharpen 9 ceilings and prove strict Parseval-vs.-unit-norm separation), John/Forster weighted-tightness KKT and weighted Naimark self-duality criterion, bi-Lipschitz Heilbronn (d-1)-simplex equivalence, and the Petersen (5,10) ETF catastrophe (90/252 zero 5-minors); (2) 29 zero-sorry Init-only Lean 4.36.0 theorems + 6 failing negative controls including all 70 minors of the (4,8) Clifford FUNTF and exact certificates for (5,12) and (4,14); (3) Brand-new closed-form algebraic constructions for open (5,12) and (4,14), 240-digit continuous (3,8), a +1.602% live MinMax Arena P65 world record on (5,14) (588,357,657,666,677 via [4,4,4,1,1] projective C4 + 2 poles), a 20-instance sm_89 CUDA + Clarabel SQP tightness-breaking map (14/20 non-tight, up to +24.56%), and a real 768-dim embeddinggemma-2 LS/MMSE quantized erasure phase diagram.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_ALGEBRAIC, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `29` axiom-pinned theorems (`29` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/erasure-frames-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/erasure-frames-frontier/blob/main/comparator.json)
- **Primary Verification:** `uv run --no-sync pytest -v tests/test_erasure_frames.py`
- **Related:** [`grassmannian-records`](https://github.com/inSeas0n/grassmannian-records), [`complex-projective-frontier`](https://github.com/inSeas0n/complex-projective-frontier), [`probe-codebook-frontier`](https://github.com/inSeas0n/probe-codebook-frontier)

<details>
<summary>BibTeX (erasure-frames-frontier v1.1.0)</summary>

```bibtex
@software{endres2026erasureframes,
  author       = {Jordan D. Endres},
  title        = {Erasure-Robust Measurement Frames: Grassmannian Projection Ceilings, Tightness Breaking, Exact Algebraic Optima, Lean 4 Certificates, and Quantized Erasure Phase Diagrams},
  year         = {2026},
  month        = dec,
  version      = {1.1.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25509356},
  url          = {https://doi.org/10.5281/zenodo.25509356}
}
```

</details>

### [complex-projective-frontier](https://github.com/inSeas0n/complex-projective-frontier) (`v1.0.0` · `2026-12-15` · `packing-codes` · Flagship)

**Version DOI:** [`10.5281/zenodo.25240563`](https://doi.org/10.5281/zenodo.25240563) · **Concept DOI:** [`10.5281/zenodo.25240562`](https://doi.org/10.5281/zenodo.25240562) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/records#complex-projective](https://jordanendres.com/records#complex-projective) · **Preprint:** [8 pp PDF](https://jordanendres.com/papers/complex-projective-frontier.pdf)

Formally audited study of optimal line packings in complex projective space CP^{d-1} covering 100% of all 178 open d=3..7 (n<=49) Game of Sloanes cells and all 25 MinMax Arena P61 cells: (1) 186 pure Init-only Lean 4.36.0 public theorems across 20 modules + 7 failing negative controls (zero Mathlib, sorryAx, Classical.choice, native_decide, grind), including four flagship exact algebraic certificates—exact F_7 Gauss-sum 8-basis (6,48) AMUB in Z[zeta_42] (mu=sqrt(7)/6), zero-axiom explicit tight (3,15) coordinate proof, zero-axiom closed-form (4,9) Heron existence proof in Z[sqrt(29)], and equiangular cubic (4,12) resultant—plus 7 BigInt GoS certs (n<=24), 7 IVT minpoly certs, and 45 degree-<=8 rational Delsarte-Jacobi lower-bound sharpenings (up to +0.0711 on (3,39)); (2) Zero-header sm_89 CUDA NVRTC adaptive L-BFGS + CPU Elser RRR + Clarabel SOCP Farkas KKT engine locking 168/178 cells, beating 43 live merged GameofSloanes main (e43ad02a) records (7/7 OpenAI), of which 7 strictly beat all 21 pending May-Dec 2026 open PRs (#11-#31) and 17 independently tie within 1e-8 (incl. (6,48) tying PR #31), plus 4 newly isolated 200-digit PSLQ minimal polynomials; (3) Strictly CPU-only (0 B GPU) MIMO, Conic-Weighted QST (exposing a 2.6x phase reversal between d=3 and (4,32)), and OMP/BPDN sparse recovery benchmarks (all 3 degenerate-cone controls p=0.0002).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_ALGEBRAIC, KKT_LOCKED, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `70` axiom-pinned theorems (`70` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/complex-projective-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/complex-projective-frontier/blob/main/comparator.json)
- **Primary Verification:** `python3 verify_all.py`
- **Related:** [`grassmannian-records`](https://github.com/inSeas0n/grassmannian-records), [`erasure-frames-frontier`](https://github.com/inSeas0n/erasure-frames-frontier), [`probe-codebook-frontier`](https://github.com/inSeas0n/probe-codebook-frontier)

<details>
<summary>BibTeX (complex-projective-frontier v1.0.0)</summary>

```bibtex
@software{endres2026complexprojective,
  author       = {Jordan D. Endres},
  title        = {Complex Projective Packing Frontier: Constructive Lean 4 Bounds, Cyclotomic Gauss-Sum AMUBs, Degree-8 Delsarte-Jacobi Certificates, and Physical MIMO/QST/Sparse Recovery},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25240563},
  url          = {https://doi.org/10.5281/zenodo.25240563}
}
```

</details>

### [probe-codebook-frontier](https://github.com/inSeas0n/probe-codebook-frontier) (`v1.0.0` · `2026-12-15` · `packing-codes`)

**Version DOI:** [`10.5281/zenodo.25265044`](https://doi.org/10.5281/zenodo.25265044) · **Concept DOI:** [`10.5281/zenodo.25265043`](https://doi.org/10.5281/zenodo.25265043) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/records#probe-codebook](https://jordanendres.com/records#probe-codebook) · **Preprint:** [6 pp PDF](https://jordanendres.com/papers/probe-codebook-frontier.pdf)

Formally audited algebraic, computational, and physical-benchmark study of four-phase (QPSK, Z[i]) K=5 MIMO radar probe codebooks across all 9 live MinMax Arena Problem P70 instances (N in {9, 13, 17, 21, 25, 29, 33, 37, 73}): (1) 224 pure Init-only Lean 4.36.0 public theorems across 12 modules + 6 failing negative controls (zero Mathlib, sorryAx, Classical.choice, native_decide, grind), proving the Complementary-Set Parseval Energy Identity, odd-K/odd-N complementary-set non-existence, sharp parity energy floor E >= 10 N^2 + (N - 1)/2, Gaussian-norm mod-4 and S2S peak obstructions, 1,920x canonical symmetry invariance, rational Welch-Levenshtein peak lower bounds for all 9 lengths, independent N=9 optimality (M <= 9 UNSAT across 1,342 orbits), and 9/9 exact-integer record certificates; (2) Zero-header, zero-float sm_89 CUDA SMEM int16 Gibbs Parallel Tempering engine (~350M steps/s, 0/10,000 mismatches vs. pure-Python BigInt), strictly improving 4/7 open live MinMax Arena P70 records (N=21: 26·7·4672; N=25: 34·10·6504; N=29: 40·5·9070; N=37: 52·7·14334) and matching exact peak M on 8/9 instances; (3) Strictly CPU-only (0 B GPU, n_boot=5,000, 500 clusters) physical benchmarks showing 2.6x–8.9x higher weak-target MIMO detection Pd (p=0.0002), honest Range-Doppler PSLR erosion (+3.45 to +4.16 dB over nu*N in [0, 0.30]), and -22.2% asynchronous 5-user multipath pilot LS MSE at N=33 (exact 0.00 dB PAPR; all degenerate controls p=0.0002).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `59` axiom-pinned theorems (`59` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/probe-codebook-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/probe-codebook-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python scripts/verify_all.py`
- **Related:** [`deletion-labs-frontier`](https://github.com/inSeas0n/deletion-labs-frontier), [`complex-projective-frontier`](https://github.com/inSeas0n/complex-projective-frontier), [`erasure-frames-frontier`](https://github.com/inSeas0n/erasure-frames-frontier)

<details>
<summary>BibTeX (probe-codebook-frontier v1.0.0)</summary>

```bibtex
@software{endres2026probecodebook,
  author       = {Jordan D. Endres},
  title        = {Four-Phase MIMO Radar Probe Codebook Frontier (P70): Complementary-Set Parseval Theory, Init-Only Lean 4.36.0 Certificates, SMEM sm_89 CUDA Exact-Integer Engine, and Physical MIMO/Doppler/Pilot Benchmarks},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25265044},
  url          = {https://doi.org/10.5281/zenodo.25265044}
}
```

</details>

### [flagspeccert-frontier](https://github.com/inSeas0n/flagspeccert-frontier) (`v1.0.0` · `2026-12-17` · `packing-codes` · Flagship)

**Version DOI:** [`10.5281/zenodo.25338354`](https://doi.org/10.5281/zenodo.25338354) · **Concept DOI:** [`10.5281/zenodo.25338353`](https://doi.org/10.5281/zenodo.25338353) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#flagspeccert](https://jordanendres.com/systems#flagspeccert) · **Preprint:** [6 pp PDF](https://jordanendres.com/papers/flagspeccert-frontier.pdf)

Strictly 0 B GPU, zero-float-TCB proof-carrying certifier unifying five extremal and spectral graph pillars over one shared exact-rational LDLᵀ PSD kernel: Razborov flag algebras (Mantel 1/2, K₄-free Turán 2/3, Erdős pentagon 24/625, FS1), degree-normalized Clebsch local flag density (Fin-16 Cl P(Cl)=192 and parametric k-blowup 12/625 ≤ 1/40 invariance, FS2), Clarabel-to-exact-ℚ Lovász-Theta dual SDPs (8/8 graphs up to G(32,1/2) on attempt 1, 6.7× faster exact check at 201.9 ms vs 1,361 ms, FS3), Bilu–Linial H₂ Ramanujan 2-lift towers, switching-gauge canonicalization, Hilbert-modular mod-2ⁿ checks, and Garland links (FS4), and second-gap τ-Cheeger bounds with C₄ sharpness = 1 and compositional verifyFlagSpecPipeline (FS5). Backed by 188 positive / 157 public Pure-Init Lean 4.37.0 theorems (91 VerifyAxioms, 29 Challenge.lean pins, 0 Classical.choice, 5/5 Palomar + paranoid kernels, 10/10 failing neg controls), 40/40 exact-rational Z3 checks, 46/46 3-way golden parity, strictly read-only Channel-1 audits of qldpc-frontier (BB72/BB144), dred-egglog, and spherical-codes-records, and 12/12 fail-closed red-team blocks.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `29` axiom-pinned theorems (`29` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/flagspeccert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/flagspeccert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`spherical-codes-records`](https://github.com/inSeas0n/spherical-codes-records), [`qldpc-frontier`](https://github.com/inSeas0n/qldpc-frontier), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`safebarrier-av`](https://github.com/inSeas0n/safebarrier-av)

<details>
<summary>BibTeX (flagspeccert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026flagspeccert,
  author       = {Jordan D. Endres},
  title        = {FlagSpecCert: Proof-Carrying Flag Algebras, Local Clebsch Tightness, Exact-Rational Lovász-Theta Dual SDPs, Bilu--Linial Ramanujan 2-Lift Towers \\& Second-Gap τ-Cheeger Bounds},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25338354},
  url          = {https://doi.org/10.5281/zenodo.25338354}
}
```

</details>

### [finiteinfocert-frontier](https://github.com/inSeas0n/finiteinfocert-frontier) (`v1.0.0` · `2026-12-20` · `packing-codes`)

**Version DOI:** [`10.5281/zenodo.25445362`](https://doi.org/10.5281/zenodo.25445362) · **Concept DOI:** [`10.5281/zenodo.25445361`](https://doi.org/10.5281/zenodo.25445361) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#finiteinfocert](https://jordanendres.com/systems#finiteinfocert)

Strictly 0 B GPU, zero-float-TCB exact-ℚ coding and information-theory certifier unifying five finite-blocklength laws in Pure-Init Lean 4.37.0, zero-dependency C++20/AVX-512F (portable scalar fallback), Z3, and Python: meta-converse LP weak duality & BEC VLF stopping (FI1), ORBGRAND finite-n U-statistic decoding & expectation barrier (FI2), q-deformed Edgeworth skewness absorption (FI3), VURC concentric multi-shell Gaussian-MAC sphere-packing & SIC SINR (FI4), and blocked/tensor Reed-Muller capacity & adversarial decoding radius (FI5). Verified across 162 positive theorems (75 VerifyAxioms, 28 Challenge.lean pins, 0 Classical.choice, 5/5 Palomar kernels, 10/10 failing neg controls), 34/34 Z3 checks, 69/69 4-way bit-exact parity, up to 4.21× AVX-512F speedups, and 12/12 red-team blocks.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/finiteinfocert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/finiteinfocert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`spherical-codes-records`](https://github.com/inSeas0n/spherical-codes-records), [`lattice-quantizer-records`](https://github.com/inSeas0n/lattice-quantizer-records), [`probe-codebook-frontier`](https://github.com/inSeas0n/probe-codebook-frontier), [`fdrcert-frontier`](https://github.com/inSeas0n/fdrcert-frontier)

<details>
<summary>BibTeX (finiteinfocert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026finiteinfocert,
  author       = {Jordan D. Endres},
  title        = {FiniteInfoCert: Proof-Carrying Finite-Blocklength Meta-Converse, ORBGRAND, q-Edgeworth, VURC-MAC, and Tensor Reed-Muller Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25445362},
  url          = {https://doi.org/10.5281/zenodo.25445362}
}
```

</details>

### [polar-nest-quant](https://github.com/inSeas0n/polar-nest-quant) (`v1.0.0` · `2026-12-21` · `coverings-quantizers`)

**Version DOI:** [`10.5281/zenodo.25500836`](https://doi.org/10.5281/zenodo.25500836) · **Concept DOI:** [`10.5281/zenodo.25500835`](https://doi.org/10.5281/zenodo.25500835) · **Licenses:** `MIT` · **Showcase:** [/systems#polar-nest-quant](https://jordanendres.com/systems#polar-nest-quant)

Pure-Init Lean 4.37.0 formalization and dual-rail native silicon engine (C++20 AVX-512 and bounded CUDA sm_89 NVRTC with 0-ULP bit-exact cross-ISA parity across 31 Lean golden vectors) unifying Polar Lattice Quantization Goodness (arXiv:2405.04051) and NestQuant 2E₈ Voronoi Modulo Codes, Lemma 4.2 QA-LDLQ, and Appendix F Multi-Scale Beta-DP (arXiv:2502.09720). Ships 186 public theorems (84 owned + 102 vendored ConstellationCore v1.1.0, 0 Classical.choice, 20 Palomar 5/5 pins, 10 failing neg controls), fused GEMV speedups up to 155.7× on sm_89 (24.82 Gwt/s) and 6.60× AVX-512 SoA, Polar Construction-D NSM down to 0.06374 (< 1/12), and 15/15 QA-LDLQ LLM matrix-product wins.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `21` axiom-pinned theorems (`21` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/polar-nest-quant/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/polar-nest-quant/blob/main/comparator.json)
- **Primary Verification:** `pytest -q`
- **Related:** [`lattice-quantizer-records`](https://github.com/inSeas0n/lattice-quantizer-records), [`SphereLUT`](https://github.com/inSeas0n/SphereLUT), [`lattice-simd`](https://github.com/inSeas0n/lattice-simd), [`constellation-core`](https://github.com/inSeas0n/constellation-core)

<details>
<summary>BibTeX (polar-nest-quant v1.0.0)</summary>

```bibtex
@software{endres2026polarnestquant,
  author       = {Jordan D. Endres},
  title        = {PolarNestQuant: Pure-Init Lean 4.37.0 Verification and Dual-Rail Silicon Engine for Polar Lattice Quantization Goodness and NestQuant Voronoi QA-LDLQ},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25500836},
  url          = {https://doi.org/10.5281/zenodo.25500836}
}
```

</details>

---

## Pillar II — Bare-Metal SIMD/CUDA, LLM Runtime & Neural Packing

Algebraic geometry compiled into AVX-512+GFNI and sm_89 CUDA kernels for vector search, dequantization-free LLMs, sparse neural dictionaries, and Grassmannian multi-LoRA / SafeKV protection.

### [Cone-RaBitQ](https://github.com/inSeas0n/Cone-RaBitQ) (`v3.1.0` · `2026-12-30` · `simd-cuda-search` · Flagship)

**Version DOI:** [`10.5281/zenodo.25787540`](https://doi.org/10.5281/zenodo.25787540) · **Concept DOI:** [`10.5281/zenodo.24975817`](https://doi.org/10.5281/zenodo.24975817) · **Licenses:** `MIT` / `CC-BY-4.0` · **Showcase:** [/cone-rabitq](https://jordanendres.com/cone-rabitq) · **Preprint:** [14 pp PDF](https://jordanendres.com/papers/cone-rabitq.pdf)

Header-only C++20 AVX-512+GFNI+VBMI / AVX2 / Python nanobind / WASM SIMD128 / zero-SDK sm_89 CUDA library for codebook-free vector quantization and exact Spherical–Wilson pruning. v3.1.0 adds GFNI-3xGolay (1.5 bpd, 4:3:2), GFNI-4xGolay (2.0 bpd, 8:6:4:3), and Progressive Split-Slab 0.5b->1.5b/2.0b sharing one 8 KiB vpermb LUT (0 query CVP): 5.97× fewer reranks and 2.24× QPS vs ExRaBitQ-2b on GIST-1M @99.56% R@10, 4.07 Bv/s Cold-L2 sm_89 (+87.6% vs ExRaBitQ-2b, +10.0% vs E8Q-FS, 0 B spills, 0.0f parity, 0.0000 LBviol), backed by 112 Pure-Init Lean 4.36.0 proofs (5-kernel Palomar C3/A, 6/6 failing negative gates, Z3 QF_NRA) and an honest >=4.0 bpd kill boundary.

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `112` axiom-pinned theorems (`46` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/Cone-RaBitQ/blob/main/proofs/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/Cone-RaBitQ/blob/main/comparator.json)
- **Primary Verification:** `uv run pytest proofs/ tests/ -q`
- **Related:** [`lattice-simd`](https://github.com/inSeas0n/lattice-simd), [`SphereLUT`](https://github.com/inSeas0n/SphereLUT), [`relu-cone-packing`](https://github.com/inSeas0n/relu-cone-packing)

<details>
<summary>BibTeX (Cone-RaBitQ v3.1.0)</summary>

```bibtex
@software{endres2026conerabitq,
  author       = {Jordan D. Endres},
  title        = {Cone-RaBitQ v3.1.0: Multi-Layer Algebraic 24D GFNI-Golay (1.5/2.0 bpd), Progressive Split-Slab 0.5b->2.0b SIMD/CUDA Codecs, Exact Spherical--Wilson Bounds, and 112 Lean 4.36.0 Proofs},
  year         = {2026},
  month        = dec,
  version      = {3.1.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25787540},
  url          = {https://doi.org/10.5281/zenodo.25787540}
}
```

</details>

### [lattice-simd](https://github.com/inSeas0n/lattice-simd) (`v1.1.0` · `2026-12-17` · `simd-cuda-search`)

**Version DOI:** [`10.5281/zenodo.25322631`](https://doi.org/10.5281/zenodo.25322631) · **Concept DOI:** [`10.5281/zenodo.25025977`](https://doi.org/10.5281/zenodo.25025977) · **Licenses:** `MIT OR Apache-2.0` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#lattice-simd](https://jordanendres.com/systems#lattice-simd) · **Preprint:** [6 pp PDF](https://jordanendres.com/papers/lattice-simd.pdf)

Unified norm-2 Gaussian similarity S_d for exact-integer Nested Voronoi quantization (E₈, BW₁₆, Λ₂₄ within 0.84 dB of Shannon), zero-spill V4 sm_89 CUDA fused GEMV (42/42 kernels 0 local bytes; 19.3×–30.2× faster Λ₂₄ vs V3 at 10.84–13.50 ms, BW₁₆ 2.94–3.38 ms, E₈ 170.5 GB/s), Z3-unsat lop3/GFNI Golay & Leech circuits, 14.03 Bv/s Cold-L2 GPU FastScan, 7-for-7 Pareto dominance, 69 Init-only Lean 4.36.0 theorems (+5 neg gates), and Stage 4 SphereLUT + honest Stage 2 PTQ audit.

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `40` axiom-pinned theorems (`23` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/lattice-simd/blob/main/proofs/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/lattice-simd/blob/main/comparator.json)
- **Primary Verification:** `uv run python verify_lattice_simd.py --check-sha256 --check-lean && uv run pytest tests/ -q`
- **Related:** [`lattice-quantizer-records`](https://github.com/inSeas0n/lattice-quantizer-records), [`Cone-RaBitQ`](https://github.com/inSeas0n/Cone-RaBitQ), [`SphereLUT`](https://github.com/inSeas0n/SphereLUT)

<details>
<summary>BibTeX (lattice-simd v1.1.0)</summary>

```bibtex
@software{endres2026latticesimd,
  author       = {Jordan D. Endres},
  title        = {lattice-simd: Bare-Metal Exact-Integer Nested Voronoi (E8, BW16, Leech24), Alien-Silicon GFNI/lop3 Superoptimization, and SphereLUT Quantization Kernels},
  year         = {2026},
  month        = dec,
  version      = {1.1.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25322631},
  url          = {https://doi.org/10.5281/zenodo.25322631}
}
```

</details>

### [SphereLUT](https://github.com/inSeas0n/SphereLUT) (`v2.5.0` · `2026-12-30` · `llm-runtime-inference` · Flagship)

**Version DOI:** [`10.5281/zenodo.25789009`](https://doi.org/10.5281/zenodo.25789009) · **Concept DOI:** [`10.5281/zenodo.25168960`](https://doi.org/10.5281/zenodo.25168960) · **Licenses:** `MIT OR Apache-2.0` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/spherelut](https://jordanendres.com/spherelut) · **Preprint:** [10 pp PDF](https://jordanendres.com/papers/spherelut.pdf) · **HuggingFace:** [Checkpoints](https://huggingface.co/jdendres93/SphereLUT-Qwen3)

Dequantization-free lattice-native LLM architecture, LDLQ-anchored Sparse-Logit Group STE QAT, and standalone zero-Python, zero-dependency C++20 runtime (dynamic NVRTC sm_89 CUDA LUT decode + query-tiled BQ=16 0-bank-conflict EZ-Lattice FlashPrefill + 8.000x EZ-Lattice KV-cache fitting 128K Qwen3-14B in 8.07 GiB + certified Split-K 4x-ILP sparse-value --kv-skip-tau decode + certified KeyWi/ZipBack/LITHE AVX-512 PCLMUL/GQA KV reads + built-in Qwen3/Qwen2.5 BPE/ChatML/OpenAI HTTP server). v2.5.0 adds certified Split-K Sink+Recency-seeded 4x-ILP sparse-value sm_89 EZ-KV decode (0% dense penalty, 0/64 30K Qwen2.5-7B NIAH greedy mismatches at tau>=12.0, honest kills of M2-ZeroByte and M2-PageBall) atop v2.4.0's 2.05x–2.19x FlashPrefill (468.7 tok/s @32K, 0 B spills) and 73.7% certified AVX-512 KV skip (0/71,680 violations, 104x PCLMUL CRC32), backed by 60 audited pure-Init Lean 4.36.0 theorems (146 positive) + 21 failing negative controls (8-kernel Palomar C3/A verified).

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `60` axiom-pinned theorems (`34` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/SphereLUT/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/SphereLUT/blob/main/comparator.json)
- **Primary Verification:** `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build --config Release -j && pytest tests/ -q`
- **Related:** [`lattice-simd`](https://github.com/inSeas0n/lattice-simd), [`Cone-RaBitQ`](https://github.com/inSeas0n/Cone-RaBitQ), [`relu-cone-packing`](https://github.com/inSeas0n/relu-cone-packing)

<details>
<summary>BibTeX (SphereLUT v2.5.0)</summary>

```bibtex
@software{endres2026spherelut,
  author       = {Jordan D. Endres},
  title        = {SphereLUT and SpecGrammarLUT: Zero-Mul K(4) Lattice-Native LLM Runtime, 8x EZ-Lattice KV-Cache, Speculative Tool-Calling, Native Thinking CRANE & Lean 4.36.0 Proofs},
  year         = {2026},
  month        = dec,
  version      = {2.5.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25789009},
  url          = {https://doi.org/10.5281/zenodo.25789009}
}
```

</details>

### [relu-cone-packing](https://github.com/inSeas0n/relu-cone-packing) (`v1.0.0` · `2026-12-15` · `neural-tensor-compilers` · Flagship)

**Version DOI:** [`10.5281/zenodo.25262447`](https://doi.org/10.5281/zenodo.25262447) · **Concept DOI:** [`10.5281/zenodo.25262446`](https://doi.org/10.5281/zenodo.25262446) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#relu-cone](https://jordanendres.com/systems#relu-cone) · **Preprint:** [10 pp PDF](https://jordanendres.com/papers/relu-cone-packing.pdf)

Closes the gap between symmetric Welch/Gerzon line packing and asymmetric one-sided / (a,b)-avoiding spherical packing (arXiv:2611.08709) for non-negative sparse neural layers (JumpReLU/BatchTopK SAEs & overcomplete Top-k MoE routers): (1) 36 pure Init-only Lean 4.37.0 theorems across 4 modules + 6/6 failing negative controls (0 Mathlib, 0 sorryAx), Z3/SymPy LP verifier reproducing 47104/11178/2025 with 2.00×–5.55× headroom, and 6 zero-axiom finite (a,b)-avoiding codes beating symmetric LP by 1.20×–2.00×; (2) header-only C++20 AVX-512/AVX2/scalar engine + nanobind (4.79× Gram repulsion, 3.60× JumpReLU on Ryzen 7 9800X3D) and zero-header sm_89 CUDA NVRTC kernels (0.0 max error vs. Scalar, 0/100k support mismatches, 128× VRAM cut at N=32,768); (3) sealed blind-holdout benchmarks showing +15.5–25.3 pp k=3 exact recovery, 16× Qwen2.5-1.5B SAE stabilization (FVU 0.4183 vs. 1.5328 Random, 0 duplicates vs. 180,612 DataSample, p=0.0002), 12.7×–32.8× JumpReLU dead-latent suppression, and 2.0×–2.65× lower MoE peak load via SigmaCone Sinkhorn/bias calibration.

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`7` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/relu-cone-packing/blob/main/proofs/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/relu-cone-packing/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python scripts/verify_all.py`
- **Related:** [`spherical-codes-records`](https://github.com/inSeas0n/spherical-codes-records), [`Cone-RaBitQ`](https://github.com/inSeas0n/Cone-RaBitQ), [`SphereLUT`](https://github.com/inSeas0n/SphereLUT)

<details>
<summary>BibTeX (relu-cone-packing v1.0.0)</summary>

```bibtex
@software{endres2026relucone,
  author       = {Jordan D. Endres},
  title        = {ReLU-Cone: Asymmetric One-Sided and (a,b)-Avoiding Spherical Packing for Sparse Autoencoders, MoE Routers, and Superposition Capacity},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25262447},
  url          = {https://doi.org/10.5281/zenodo.25262447}
}
```

</details>

### [ez-lattice](https://github.com/inSeas0n/ez-lattice) (`v2.3.0` · `2026-12-30` · `simd-cuda-search` · Flagship)

**Version DOI:** [`10.5281/zenodo.25817804`](https://doi.org/10.5281/zenodo.25817804) · **Concept DOI:** [`10.5281/zenodo.25270857`](https://doi.org/10.5281/zenodo.25270857) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/ez-lattice](https://jordanendres.com/ez-lattice) · **Preprint:** [15 pp PDF](https://jordanendres.com/papers/ez-lattice.pdf)

Preserves spectral anisotropy in neural embeddings and LLM KV caches with 0 B learned codebook RAM and zero model weight mutation: (1) 61 audited pure Init-only Lean 4.37.0 theorems (46 in Challenge.lean, 121 positive) + 24/24 failing negative controls (rc=1, 8-kernel Palomar C3/A verified) and Z3 QF_NRA/SymPy certificates; (2) Ledoit-Wolf SVD + metadata-exact Extended-Zador (EZ) mixed-lattice DP (E₈/BW₁₆/NR₁₆/𝒢₂₄/Λ₂₄, +4.84 to +32.97 dB SQNR on blind holdouts, <=0.0047 dB drift on N(0,I)); (3) certified MaxSim+LITHE+KeyWi 8-query register-tiled AVX-512 C-API (98.94% skip, 0.0 float64 diff, 2.76×–4.63× speedup, 22/22 ABI probes) + Split-Slab ANNS (3,081.5 QPS GIST-1M 2.95×, 99.93% S1 prune); (4) 4-language .ezkv v1 standard (Python, zero-dep C++20 ezkv_v1.hpp, CUDA sm_89 NVRTC, Lean T5) + 16 zero-spill sm_89 kernels + v2.3.0 certified Split-K 4×-ILP sparse-value KV decode (1.83×–2.41× Cold-L2 on Qwen-7B B=32 S=32K, 0.0% dense fallback penalty, real-weight Qwen2.5-7B-Instruct .ezkv audit across 224 heads with worst_cos=1.000000 at tau=14.0 and 0.999981 at tau=12.0, plus live T7a negative control and honest kills of M2-ZeroByte/M2-PageBall).

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `46` axiom-pinned theorems (`14` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/ez-lattice/blob/main/proofs/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/ez-lattice/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python scripts/verify_all.py --check-clean-git`
- **Related:** [`Cone-RaBitQ`](https://github.com/inSeas0n/Cone-RaBitQ), [`lattice-simd`](https://github.com/inSeas0n/lattice-simd), [`SphereLUT`](https://github.com/inSeas0n/SphereLUT)

<details>
<summary>BibTeX (ez-lattice v2.3.0)</summary>

```bibtex
@software{endres2026ezlattice,
  author       = {Jordan D. Endres},
  title        = {EZ-Lattice v2.3.0: Anisotropic Spectral Decomposition, Certified Sparse-Page sm_89 KV Decode (T7), MaxSim+LITHE+KeyWi & 4-Language .ezkv v1},
  year         = {2026},
  month        = dec,
  version      = {2.3.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25817804},
  url          = {https://doi.org/10.5281/zenodo.25817804}
}
```

</details>

### [grassmann-lora](https://github.com/inSeas0n/grassmann-lora) (`v1.0.0` · `2026-12-16` · `llm-runtime-inference` · Flagship)

**Version DOI:** [`10.5281/zenodo.25275842`](https://doi.org/10.5281/zenodo.25275842) · **Concept DOI:** [`10.5281/zenodo.25275841`](https://doi.org/10.5281/zenodo.25275841) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#grassmann-lora](https://jordanendres.com/systems#grassmann-lora) · **Preprint:** [8 pp PDF](https://jordanendres.com/papers/grassmann-lora.pdf)

Overcomplete Grassmannian subspace packing framework for multi-LoRA continual learning and merging strictly inside the orthogonal complement of a contrastive safety subspace, paired with byte-exact 2.000 bpd Fiber-SafeKV and Hybrid SafeKV+EZ KV-cache protection (strictly 0 B GPU): (1) 4-module Pure-Init Lean 4.37.0 proof tower with 112 theorems (27 audited #print axioms <= {propext, Quot.sound}, zero Classical.choice, zero Mathlib, zero sorryAx, zero native_decide, including a pure-Nat kernel certificate for the Gr(2,16) N=49 Kronecker GQA lift to Gr(16,128) max_spec < 0.4622) plus 8/8 failing negative controls (rc=1); (2) 23/23 SymPy and Z3 QF_NRA checks with anti-vacuity gates and 6 bundled CC0-1.0 seed packings attributed to inSeas0n/grassmannian-records (DOI 10.5281/zenodo.25024246); (3) sealed CPU benchmarks showing -68.7% to -87.1% multi-LoRA interference energy cuts across 1x–8x overcompleteness with 0 dead tasks (vs 105 O-LoRA/OSF), ~1e-16 safety-nullspace leakage, byte-exact 2.000 bpd (32 B/vec) Hybrid SafeKV+EZ achieving +7.66 dB bulk / +36.06 dB safety SQNR, 1.000 refusal retention, 0.000 benign FPR, and standalone PEFT & EZ-Lattice SafeKV adapters.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `27` axiom-pinned theorems (`27` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/grassmann-lora/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/grassmann-lora/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python -m pytest -v`
- **Related:** [`grassmannian-records`](https://github.com/inSeas0n/grassmannian-records), [`ez-lattice`](https://github.com/inSeas0n/ez-lattice), [`relu-cone-packing`](https://github.com/inSeas0n/relu-cone-packing), [`SphereLUT`](https://github.com/inSeas0n/SphereLUT)

<details>
<summary>BibTeX (grassmann-lora v1.0.0)</summary>

```bibtex
@software{endres2026grassmannlora,
  author       = {Jordan D. Endres},
  title        = {Grassmann-LoRA: Overcomplete Grassmannian Subspace Packing for Multi-LoRA Continual Learning \\& Contrastive Fibered Safety-Subspace KV Protection},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25275842},
  url          = {https://doi.org/10.5281/zenodo.25275842}
}
```

</details>

### [cover-ttc](https://github.com/inSeas0n/cover-ttc) (`v1.0.0` · `2026-12-16` · `llm-runtime-inference`)

**Version DOI:** [`10.5281/zenodo.25280144`](https://doi.org/10.5281/zenodo.25280144) · **Concept DOI:** [`10.5281/zenodo.25280143`](https://doi.org/10.5281/zenodo.25280143) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#cover-ttc](https://jordanendres.com/systems#cover-ttc) · **Preprint:** [8 pp PDF](https://jordanendres.com/papers/cover-ttc.pdf)

Quality-weighted sequential covering-radius packing framework (Q-Cover-TTC) resolving mode collapse in Best-of-N / Top-PRM selection and outlier waste in unweighted farthest-point sampling (strictly 0 B GPU): (1) 21 Pure-Init Lean 4.37.0 theorems (T1–T4; 0 Mathlib, 0 sorryAx, 0 native_decide, 0 Classical.choice) + 7/7 failing negative controls (rc=1) + 5/5 Z3/SymPy proofs + 10 vendored CC0-1.0 certified S³/S⁴/S⁵ spherical templates attributed to inSeas0n/high-d-spherical-coverings (DOI 10.5281/zenodo.25108994); (2) zero-dependency header-only C++20 AVX-512/POSIX engine with ctypes bridge (0/100,000 index mismatches vs scalar, 49.43× CELF speedup vs naive C++ = 55.1 ms vs 2,722.5 ms) plus fail-closed Python shim & cover-ttc CLI; (3) sealed 0 B-GPU holdouts (n_boot=5,000) achieving 100.0% Suite A Pass@k (+58.0 pp vs iid_bon, 0.0% trash), 4.00/4 unique evo basins + 100% certified PACE top-1, 35.1°/44.8° stereological Voronoi blind-spot discovery (p<=0.0004), and real Qwen2.5-0.5B-Instruct CPU 48-token prefix pruning on GSM8K (+17.2 pp at k=2, 67.3% tokens saved, p=0.0072) alongside an honest IFEval raw-logprob boundary.

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `23` axiom-pinned theorems (`23` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/cover-ttc/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/cover-ttc/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python -m pytest -v`
- **Related:** [`high-d-spherical-coverings`](https://github.com/inSeas0n/high-d-spherical-coverings), [`relu-cone-packing`](https://github.com/inSeas0n/relu-cone-packing), [`grassmann-lora`](https://github.com/inSeas0n/grassmann-lora), [`SphereLUT`](https://github.com/inSeas0n/SphereLUT)

<details>
<summary>BibTeX (cover-ttc v1.0.0)</summary>

```bibtex
@software{endres2026coverttc,
  author       = {Jordan D. Endres},
  title        = {Cover-TTC: Quality-Weighted Sequential Covering-Radius Packing for Test-Time Compute, Evolutionary Search, and Stereological Blind-Spot Auditing},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25280144},
  url          = {https://doi.org/10.5281/zenodo.25280144}
}
```

</details>

### [codeccert-frontier](https://github.com/inSeas0n/codeccert-frontier) (`v1.0.0` · `2026-12-16` · `neural-tensor-compilers`)

**Version DOI:** [`10.5281/zenodo.25314294`](https://doi.org/10.5281/zenodo.25314294) · **Concept DOI:** [`10.5281/zenodo.25314293`](https://doi.org/10.5281/zenodo.25314293) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#codeccert](https://jordanendres.com/systems#codeccert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/codeccert-frontier.pdf)

Proof-carrying composable quantization codec compiler unifying incumbent GGML scalar formats (Q4_0, Q4_K_M, Q8_0) and Constellation geometric/lattice formats (EZ_LATTICE_E8, SPHERELUT_K4, FIBER_SAFEKV_CONE) across all 36 fused weight-activation pairs. Backed by 78 Pure-Init Lean 4.37.0 theorems (+8 failing negative controls), 10/10 Z3 QF_BV/QF_NRA checks, 72/72 cross-language pair parity, 15.68× LLM decode GEMV (3.13× median / 12.28× peak AVX-512F/VNNI), static KernelGuard WF1–WF5 sm_89 CUDA schedules, and 12/12 fail-closed red-team defenses strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`6` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/codeccert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/codeccert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`SphereLUT`](https://github.com/inSeas0n/SphereLUT), [`ez-lattice`](https://github.com/inSeas0n/ez-lattice), [`grassmann-lora`](https://github.com/inSeas0n/grassmann-lora), [`einsumcert-frontier`](https://github.com/inSeas0n/einsumcert-frontier)

<details>
<summary>BibTeX (codeccert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026codeccert,
  author       = {Jordan D. Endres},
  title        = {CodecCert: Proof-Carrying Composable Quantization Codec Compiler},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25314294},
  url          = {https://doi.org/10.5281/zenodo.25314294}
}
```

</details>

### [einsumcert-frontier](https://github.com/inSeas0n/einsumcert-frontier) (`v1.0.0` · `2026-12-16` · `neural-tensor-compilers`)

**Version DOI:** [`10.5281/zenodo.25314299`](https://doi.org/10.5281/zenodo.25314299) · **Concept DOI:** [`10.5281/zenodo.25314298`](https://doi.org/10.5281/zenodo.25314298) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#einsumcert](https://jordanendres.com/systems#einsumcert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/einsumcert-frontier.pdf)

Proof-carrying e-graph einsum and tiled/XOR-swizzled tensor-layout compiler combining 86 Pure-Init Lean 4.37.0 theorems (55 audited, 10 failing negative controls), 11/11 Z3 FP32 reassociation checks, RelTaylor-FP outward rational rounding envelopes, zero-FMA AVX-512F masked-tail kernels reaching 69.03 GFLOP/s (8.23× scalar C11, 7.05× opt_einsum), 12/12 golden 0-ULP parity, 2/2 static sm_89 KernelGuard barrier certificates, and 12/12 red-team defenses strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/einsumcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/einsumcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`reltaylor-fp`](https://github.com/inSeas0n/reltaylor-fp), [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`codeccert-frontier`](https://github.com/inSeas0n/codeccert-frontier)

<details>
<summary>BibTeX (einsumcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026einsumcert,
  author       = {Jordan D. Endres},
  title        = {EinsumCert: Proof-Carrying E-Graph Einsum \& Tensor-Layout Compiler},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25314299},
  url          = {https://doi.org/10.5281/zenodo.25314299}
}
```

</details>

### [certflow-frontier](https://github.com/inSeas0n/certflow-frontier) (`v1.0.0` · `2026-12-16` · `neural-tensor-compilers`)

**Version DOI:** [`10.5281/zenodo.25314303`](https://doi.org/10.5281/zenodo.25314303) · **Concept DOI:** [`10.5281/zenodo.25314302`](https://doi.org/10.5281/zenodo.25314302) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#certflow](https://jordanendres.com/systems#certflow) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/certflow-frontier.pdf)

Proof-carrying outward-rounded and quantized deep neural network certifier compiler featuring 133 Pure-Init Lean 4.37.0 theorems (62 audited, 10 failing negative controls), 12/12 Z3 IEEE-754 FP(8,24) directed-rounding checks, 143/143 sound enclosures across 10 benchmark networks, AVX-512F EVEX embedded-rounding kernels delivering 68.85× FP32 and 411.63× quantized speedups over fesetround baselines, and 12/12 fail-closed red-team checks strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/certflow-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/certflow-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`reltaylor-fp`](https://github.com/inSeas0n/reltaylor-fp), [`codeccert-frontier`](https://github.com/inSeas0n/codeccert-frontier), [`einsumcert-frontier`](https://github.com/inSeas0n/einsumcert-frontier), [`relu-cone-packing`](https://github.com/inSeas0n/relu-cone-packing)

<details>
<summary>BibTeX (certflow-frontier v1.0.0)</summary>

```bibtex
@software{endres2026certflow,
  author       = {Jordan D. Endres},
  title        = {CertFlow: Proof-Carrying Outward-Rounded \& Quantized DNN Certifier Compiler},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25314303},
  url          = {https://doi.org/10.5281/zenodo.25314303}
}
```

</details>

### [tokencert-frontier](https://github.com/inSeas0n/tokencert-frontier) (`v1.0.0` · `2026-12-16` · `llm-runtime-inference`)

**Version DOI:** [`10.5281/zenodo.25314306`](https://doi.org/10.5281/zenodo.25314306) · **Concept DOI:** [`10.5281/zenodo.25314305`](https://doi.org/10.5281/zenodo.25314305) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#tokencert](https://jordanendres.com/systems#tokencert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/tokencert-frontier.pdf)

Proof-carrying BPE tokenization and grammar-aligned constrained-decoding certifier proving exact left-ripple lookbehind radii and safe streaming cut-splicing invariants in 67 Pure-Init Lean 4.37.0 theorems (+10 failing negative controls) and 18/18 Z3 checks, paired with a zero-dependency C++20 AVX-512F engine hitting 106.1× DAG, 88.1× grammar mask, and 118.3× DRed(128) speedups, 24/24 suite parity, 0 RAG chunking desyncs, and 12/12 red-team blocks strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/tokencert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/tokencert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`SphereLUT`](https://github.com/inSeas0n/SphereLUT), [`cover-ttc`](https://github.com/inSeas0n/cover-ttc), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`codeccert-frontier`](https://github.com/inSeas0n/codeccert-frontier)

<details>
<summary>BibTeX (tokencert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026tokencert,
  author       = {Jordan D. Endres},
  title        = {TokenCert: Proof-Carrying BPE Left-Ripple Lookbehind Radius, Safe Streaming Cut Splicing \& Grammar-Aligned Constrained-Decoding Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25314306},
  url          = {https://doi.org/10.5281/zenodo.25314306}
}
```

</details>

### [vistacert-frontier](https://github.com/inSeas0n/vistacert-frontier) (`v1.0.0` · `2026-12-16` · `simd-cuda-search`)

**Version DOI:** [`10.5281/zenodo.25315662`](https://doi.org/10.5281/zenodo.25315662) · **Concept DOI:** [`10.5281/zenodo.25315661`](https://doi.org/10.5281/zenodo.25315661) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#vistacert](https://jordanendres.com/systems#vistacert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/vistacert-frontier.pdf)

Proof-carrying verifiable Random Projection Forest (RPF) ANN index synthesis with folded-PCA adjoints, KoalaBear prime-field multiset record conservation, certified top-k candidate dominance, and 40-byte overflow-safe online max-shifted softmax semantic-facet RAG aggregation backed by 86 Pure-Init Lean 4.37.0 theorems (0 Classical.choice, 10 failing negative controls) and 15/15 Z3 checks. Delivers 24/24 4-way parity, 24/24 (100%) Hippo facet recall at 0.0 max error (vs. 9/24 global top-k), 2,144.5× AVX-512F L2 top-k / 1,628.0× RPF / 1,301.0× O(1) facet maintenance, and 12/12 red-team defenses strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/vistacert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/vistacert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`Cone-RaBitQ`](https://github.com/inSeas0n/Cone-RaBitQ), [`ez-lattice`](https://github.com/inSeas0n/ez-lattice), [`lattice-simd`](https://github.com/inSeas0n/lattice-simd), [`simdcert-frontier`](https://github.com/inSeas0n/simdcert-frontier)

<details>
<summary>BibTeX (vistacert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026vistacert,
  author       = {Jordan D. Endres},
  title        = {VISTACert: Proof-Carrying Verifiable ANN Index Synthesis, Multiset Record Conservation, and Certified Online Softmax Semantic-Facet RAG Aggregation},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25315662},
  url          = {https://doi.org/10.5281/zenodo.25315662}
}
```

</details>

### [simdcert-frontier](https://github.com/inSeas0n/simdcert-frontier) (`v1.0.0` · `2026-12-16` · `simd-cuda-search`)

**Version DOI:** [`10.5281/zenodo.25315668`](https://doi.org/10.5281/zenodo.25315668) · **Concept DOI:** [`10.5281/zenodo.25315667`](https://doi.org/10.5281/zenodo.25315667) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#simdcert](https://jordanendres.com/systems#simdcert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/simdcert-frontier.pdf)

Proof-carrying cross-ISA SIMD translation, Zen 5 GFNI / Fixsliced AES-128 cryptographic MIR, and MLIR CPU nano-kernel certifier backed by 78 Pure-Init Lean 4.37.0 theorems (0 Classical.choice, 10 failing negative controls) and 23/23 Z3 QF_BV/QF_FP/QF_LIA checks. Delivers 26/26 4-way parity, 38.61 GiB/s GFNI affine throughput, 2.75 GiB/s constant-time ZMM GFNI AES-128 passing 2/2 FIPS-197 KATs, 33.39 GFLOPS zero-FMA GEMM, read-only audits of 2,613 lattice-simd intrinsics and hippo_premise_simd.wasm, and 12/12 red-team blocks strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/simdcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/simdcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`lattice-simd`](https://github.com/inSeas0n/lattice-simd), [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`codeccert-frontier`](https://github.com/inSeas0n/codeccert-frontier), [`vistacert-frontier`](https://github.com/inSeas0n/vistacert-frontier)

<details>
<summary>BibTeX (simdcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026simdcert,
  author       = {Jordan D. Endres},
  title        = {SIMDCert: Proof-Carrying Cross-ISA SIMD Translation, Zen 5 GFNI / Fixsliced Crypto MIR \\& MLIR CPU Nano-Kernel Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25315668},
  url          = {https://doi.org/10.5281/zenodo.25315668}
}
```

</details>

### [fusecert-frontier](https://github.com/inSeas0n/fusecert-frontier) (`v1.0.0` · `2026-12-17` · `neural-tensor-compilers`)

**Version DOI:** [`10.5281/zenodo.25325704`](https://doi.org/10.5281/zenodo.25325704) · **Concept DOI:** [`10.5281/zenodo.25325703`](https://doi.org/10.5281/zenodo.25325703) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#fusecert](https://jordanendres.com/systems#fusecert) · **Preprint:** [6 pp PDF](https://jordanendres.com/papers/fusecert-frontier.pdf)

Strictly 0 B GPU proof-carrying certifier uniting four compiler and runtime soundness walls inside typed FuseIR: exact product-automaton stateful traversal fusion with sharp 3-state vs 4-state thresholds and exponential 2^t shortest counterexamples (FC1), relational invariant certificates for retractable streaming folds (FC2), composable disjoint ADT64 bitfield layout bijections (FC3), and global read-write record-quotient & geometric exploration-floor certification (FC4). Backed by 106 Pure-Init Lean 4.37.0 declarations (88 audited public, 32 Challenge.lean, 5/5 paranoid + Palomar kernels, 10/10 neg controls), 11/11 Z3 5.5.0 checks, 21/21 0-drift 3-way parity, 156/256 refuted Gibbons-Oliveira stages, 14/14 Flink folds, Zen 5 AVX-512F speedups up to 17.32× vs scalar (897.8× vs Python), read-only Channel-1 audits of dred-egglog (6/6 keys, 3/3 folds) and MathAbstract (106 arms), and 12/12 red-team blocks.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `32` axiom-pinned theorems (`17` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/fusecert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/fusecert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`MathAbstract`](https://github.com/inSeas0n/MathAbstract), [`einsumcert-frontier`](https://github.com/inSeas0n/einsumcert-frontier), [`simdcert-frontier`](https://github.com/inSeas0n/simdcert-frontier)

<details>
<summary>BibTeX (fusecert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026fusecert,
  author       = {Jordan D. Endres},
  title        = {FuseCert: Proof-Carrying Stateful Traversal Fusion, Retractable Incremental Folds, Composable ADT Bit-Layouts, and Read-Write Interface Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25325704},
  url          = {https://doi.org/10.5281/zenodo.25325704}
}
```

</details>

### [neural-decompile](https://github.com/inSeas0n/neural-decompile) (`v2.2.0` · `2026-12-31` · `neural-tensor-compilers`)

**Version DOI:** [`10.5281/zenodo.25838810`](https://doi.org/10.5281/zenodo.25838810) · **Concept DOI:** [`10.5281/zenodo.25552906`](https://doi.org/10.5281/zenodo.25552906) · **Licenses:** `MIT` · **Showcase:** [/systems#neural-decompile](https://jordanendres.com/systems#neural-decompile)

Witness-first neural-to-Lean-4 decompilation engine pairing FP64 differentiable PEP BMI discovery, Sparse Tropical Microscopes Targets 4.4a–4.4h (monotone A^2 & Q towers, exact-rational step-1 Collatz-Wielandt sandwiches, fractional clique-deflated Laplacian bounds, and the universal constructive degree-weighted Hoffman independence/chromatic lower bound theorem for arbitrary regular and irregular graphs), and 62 exact integer PEP SOS schedules (Nonconvex T=2..6, Convex Momentum Anytime T=3..10 beating Silver T=3/7/15 at every horizon via split-SOS, and Strongly Convex F_{1/10,1} & F_{1/100,1}) with dual-lane Lean certification (1,024 Pure-Init Lean 4.37.0 zero-Choice theorems, 80 Challenge pins passing 7/7 Palomar kernels, 36/36 failing negative controls, plus 36 preserved Mathlib4 v4.36.0 theorems) and an offline Rust preorder e-graph verified across 20/20 golden vectors.

- **Epistemic Tiers:** `LEAN_KERNEL, MATHLIB4, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run pytest -q`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`MathAbstract`](https://github.com/inSeas0n/MathAbstract), [`CounterexampleEngine`](https://github.com/inSeas0n/CounterexampleEngine)

<details>
<summary>BibTeX (neural-decompile v2.2.0)</summary>

```bibtex
@software{endres2026neuraldecompile,
  author       = {Jordan D. Endres},
  title        = {NeuralDecompile: Witness-First Neural-to-Lean-4 Decompilation, Preorder E-Graphs \\& Dual-Lane Pure-Init Lean 4.37.0 Palomar 5/5 Certificates},
  year         = {2026},
  month        = dec,
  version      = {2.2.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25838810},
  url          = {https://doi.org/10.5281/zenodo.25838810}
}
```

</details>

---

## Pillar III — Formal Verification, Synthesis & Tooling

Pure-Init Lean 4.37.0 proof-carrying verifiers (GPU kernels, Linux eBPF, hybrid CBF shields, PQ zkML, IEEE-754 Taylor repair, qLDPC), Mathlib4 abstraction synthesis, decremental e-graphs, and local-first MCP tools.

### [MathAbstract](https://github.com/inSeas0n/MathAbstract) (`v2.0.0` · `2026-12-10` · `math-crypto-numeric` · Flagship)

**Version DOI:** [`10.5281/zenodo.25062816`](https://doi.org/10.5281/zenodo.25062816) · **Concept DOI:** [`10.5281/zenodo.25025981`](https://doi.org/10.5281/zenodo.25025981) · **Licenses:** `Apache-2.0` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#math-abstract](https://jordanendres.com/systems#math-abstract) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/mathabstract.pdf)

Track-1 Formal Concept Analysis over 13,242 live Mathlib4 v4.36.0 declarations producing an 11-module Mathlib4 PR-ready DirectedSupClosed stack (34 families across 9 domains, 30 new IsCompactlyGenerated instances, 323 theorems, +0 transitive imports, v4.37 master packager, -69 LOC in-place diff demo) plus 3 SetLikeNext modules (InfClosed + Moore Closure Theorem, zero-typeclass MapComap, GI-free Birkhoff-Frink, Universal Noetherian/ACC, 2x2 sharpness; 100 theorems, 0 Batteries #lint), paired with an honest Phase-1 HARD_KILL on Heyting.Hom.

- **Epistemic Tiers:** `LEAN_KERNEL, MATHLIB4, EMPIRICAL_SYNTHESIS`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `39` axiom-pinned theorems (`4` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/MathAbstract/blob/main/lean_env/mathlib_scout/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/MathAbstract/blob/main/comparator.json)
- **Primary Verification:** `cargo test --release && uv run pytest tests/ -q && uv run python -m mathabstract.pr_packager --audit`
- **Related:** [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`Engram`](https://github.com/inSeas0n/Engram), [`lattice-covering-records`](https://github.com/inSeas0n/lattice-covering-records)

<details>
<summary>BibTeX (MathAbstract v2.0.0)</summary>

```bibtex
@software{endres2026mathabstract,
  author       = {Jordan D. Endres},
  title        = {MathAbstract: Autonomous Dual-Track Mathematical Abstraction Invention Engine for Lean 4.36.0 and Mathlib4},
  year         = {2026},
  month        = dec,
  version      = {2.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25062816},
  url          = {https://doi.org/10.5281/zenodo.25062816}
}
```

</details>

### [dred-egglog](https://github.com/inSeas0n/dred-egglog) (`v1.5.0` · `2026-12-30` · `egraphs-data-prob-tools` · Flagship)

**Version DOI:** [`10.5281/zenodo.25817809`](https://doi.org/10.5281/zenodo.25817809) · **Concept DOI:** [`10.5281/zenodo.25168014`](https://doi.org/10.5281/zenodo.25168014) · **Licenses:** `MIT` / `CC-BY-4.0` · **Showcase:** [/systems#dred-egglog](https://jordanendres.com/systems#dred-egglog) · **Preprint:** [6 pp PDF](https://jordanendres.com/papers/dred-egglog.pdf)

Zero-dependency Go implementation and dual-CLI suite (cmd/dred-proof-cli, cmd/dred-tms) for Proof-Carrying Decremental Egglog (DRed-CC v2), uniting two-tier Rank-MSF connectivity, incremental proof-carrying cost extraction (DRed-Extract, 57.3× speedup), 2-pass stratified truth maintenance (DRed-TMS), zero-ghost ProofDAG emission, and PureInit437 Lean 4.37.0 certificate emission. v1.5.0 adds Online Incremental & Decremental (DRed-Safe) Eclear-Fused Extraction (2,149.2× irrelevance skip, Layer-2 cycle/domination pruning, arXiv:2612.04180) atop Decremental Slotted α-Symmetry E-Graphs (62.5× delete speedup) across 63 literally zero-axiom flagship Lean 4.37.0 theorems, 17 failing negative controls, 212 Lean-to-Go golden vectors, 8/8 isolated TempDir Go mutants, Palomar 5/5 + K6/K7, and 15/15 Z3 checks.

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `63` axiom-pinned theorems (`63` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/dred-egglog/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/dred-egglog/blob/main/comparator.json)
- **Primary Verification:** `go test -race ./... && lean -D warningAsError=true -D warn.sorry=true formal/DecrementalEgglog.lean`
- **Related:** [`MathAbstract`](https://github.com/inSeas0n/MathAbstract), [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier)

<details>
<summary>BibTeX (dred-egglog v1.5.0)</summary>

```bibtex
@software{endres2026dredegglog,
  author       = {Jordan D. Endres},
  title        = {Proof-Carrying Decremental Egglog (DRed-CC v2): Well-Founded Rank-MSF Connectivity, Zero-Ghost Proof Extraction, and Pure Init-Only Lean 4 Certificate Emission},
  year         = {2026},
  month        = dec,
  version      = {1.5.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25817809},
  url          = {https://doi.org/10.5281/zenodo.25817809}
}
```

</details>

### [kernelguard-frontier](https://github.com/inSeas0n/kernelguard-frontier) (`v1.1.0` · `2026-12-17` · `systems-hardware-verifiers` · Flagship)

**Version DOI:** [`10.5281/zenodo.25316898`](https://doi.org/10.5281/zenodo.25316898) · **Concept DOI:** [`10.5281/zenodo.25271727`](https://doi.org/10.5281/zenodo.25271727) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#kernelguard](https://jordanendres.com/systems#kernelguard) · **Preprint:** [9 pp PDF](https://jordanendres.com/papers/kernelguard-frontier.pdf)

3-Stage Proof-Carrying Warp-Specialized & Async GPU Kernel Verifier (strictly 0 B GPU) combining a zero-dependency Go (CGO_ENABLED=0) incremental DRed-HB happens-before engine (v1.1.0 flat noscan bitsets + opt-in AVX-512 SIMD hitting 70.0× 16-stage / 53.7× 24-stage at 0 B/op, 0 allocs/op, 0 ghost edges), parametric Z3 SMT oracle, standalone zero-axiom Pure-Init Lean 4.37.0 certificate emitter, and 1-line Python/NVRTC drop-in compile gate. Ships 32/32 audited T1–T4 Lean meta-theory theorems, 9/9 failing negative controls, and 42/42 zero-axiom per-kernel certificates across 23 real sm_89 kernels, 6 async templates, and 13 adversarial bug classes (100% catch rate, TP=14, FP=0, TN=28, FN=0).

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `32` axiom-pinned theorems (`16` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/kernelguard-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/kernelguard-frontier/blob/main/comparator.json)
- **Primary Verification:** `CGO_ENABLED=0 go -C go test -v ./... && CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python -m pytest -v`
- **Related:** [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`SphereLUT`](https://github.com/inSeas0n/SphereLUT), [`Cone-RaBitQ`](https://github.com/inSeas0n/Cone-RaBitQ)

<details>
<summary>BibTeX (kernelguard-frontier v1.1.0)</summary>

```bibtex
@software{endres2026kernelguard,
  author       = {Jordan D. Endres},
  title        = {KernelGuard: Proof-Carrying Warp-Specialized \\& Async GPU Kernel Verifier (Go DRed-HB + Z3 + Pure-Init Lean 4.37.0)},
  year         = {2026},
  month        = dec,
  version      = {1.1.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25316898},
  url          = {https://doi.org/10.5281/zenodo.25316898}
}
```

</details>

### [bpfcert-frontier](https://github.com/inSeas0n/bpfcert-frontier) (`v1.1.0` · `2026-12-17` · `systems-hardware-verifiers` · Flagship)

**Version DOI:** [`10.5281/zenodo.25316889`](https://doi.org/10.5281/zenodo.25316889) · **Concept DOI:** [`10.5281/zenodo.25272504`](https://doi.org/10.5281/zenodo.25272504) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#bpfcert](https://jordanendres.com/systems#bpfcert) · **Preprint:** [9 pp PDF](https://jordanendres.com/papers/bpfcert-frontier.pdf)

3-Stage Proof-Carrying Linux eBPF Abstract Interpreter (strictly 0 B GPU) combining header-only C++20 AVX-512 ZMM16 16-lane tnum_step32 & exact 3-slab 5-domain emptiness kernels (30.43× p50 speedup, 0/120,015 cross-engine bit mismatches), zero-dep Go (CGO_ENABLED=0) CFG/EqSat-AI verifier (v1.1.0 persistent CoW noscan RelEGraph + slab statePool + opt-in AVX-512 SIMD hitting 5.58× on branch-heavy XDP with −99.5% allocs) and zero-axiom Pure-Init Lean 4.37.0 certificate emitter, and Z3 QF_BV(64) CVE oracle. Ships 46/46 audited T1–T4 meta-theory theorems (9 empty-axiom), 9/9 failing negative controls, 14/14 zero-axiom XDP/Cilium certs eliminating 8/8 false rejections, 8/8 historical Linux eBPF CVE proofs, and 16/16 adversarial attacks caught (0 FN).

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`4` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/bpfcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/bpfcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CGO_ENABLED=0 go -C go test -v ./... && CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python -m pytest -v`
- **Related:** [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`lattice-simd`](https://github.com/inSeas0n/lattice-simd)

<details>
<summary>BibTeX (bpfcert-frontier v1.1.0)</summary>

```bibtex
@software{endres2026bpfcert,
  author       = {Jordan D. Endres},
  title        = {BPFCert: Proof-Carrying Linux eBPF Abstract Interpreter (tnum\\_step + Exact 3-Slab 5-Domain + EqSat-AI + Pure-Init Lean 4.37.0 + C++20 AVX-512 + Zero-Dep Go)},
  year         = {2026},
  month        = dec,
  version      = {1.1.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25316889},
  url          = {https://doi.org/10.5281/zenodo.25316889}
}
```

</details>

### [safebarrier-av](https://github.com/inSeas0n/safebarrier-av) (`v1.0.0` · `2026-12-16` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25273171`](https://doi.org/10.5281/zenodo.25273171) · **Concept DOI:** [`10.5281/zenodo.25273170`](https://doi.org/10.5281/zenodo.25273170) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#safebarrier](https://jordanendres.com/systems#safebarrier) · **Preprint:** [9 pp PDF](https://jordanendres.com/papers/safebarrier-av.pdf)

Proof-Carrying Anytime-Valid Hybrid Control Barrier Shield (strictly 0 B GPU) fusing Pure-Init Lean 4.37.0 meta-theory (26/26 audited T1–T4 theorems, 4 empty-axiom, 8/8 failing negative controls), zero-trust Clarabel conic SDP to exact-rational LDL^T to standalone Lean 4.37.0 certificate emission (4/4 verified certs, 0 polynomial residual), Z3 parametric checks, and header-only C++20 AVX-512/AVX2/scalar Dual E-Process + Spectral-MCBF QP kernels. Achieves 0.525 μs p95 fused shield latency at 64×8 (819.0× faster than 0.43 ms), 0.00% valid-null Type-I error vs 29.33% CUSUM breach (99.2% shift detection), 46.8× Spectral-MCBF speedup over Clarabel SDP, 100.0% Index-1 Power DAE safety vs 4.0% naive ODE-CBF, 0.0% unsafe VLA exits (81.7% task completion), and 10/10 red-team attacks caught.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `36` axiom-pinned theorems (`9` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/safebarrier-av/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/safebarrier-av/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python -m pytest -v`
- **Related:** [`reltaylor-fp`](https://github.com/inSeas0n/reltaylor-fp), [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog)

<details>
<summary>BibTeX (safebarrier-av v1.0.0)</summary>

```bibtex
@software{endres2026safebarrier,
  author       = {Jordan D. Endres},
  title        = {SafeBarrier-AV: Proof-Carrying Anytime-Valid Hybrid Control Barrier Shield (Pure-Init Lean 4.37.0 + Clarabel Exact-Rational LDL\\^{}T + Z3 + C++20 AVX-512)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25273171},
  url          = {https://doi.org/10.5281/zenodo.25273171}
}
```

</details>

### [zklut-frontier](https://github.com/inSeas0n/zklut-frontier) (`v1.0.0` · `2026-12-16` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25274222`](https://doi.org/10.5281/zenodo.25274222) · **Concept DOI:** [`10.5281/zenodo.25274221`](https://doi.org/10.5281/zenodo.25274221) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#zklut](https://jordanendres.com/systems#zklut) · **Preprint:** [9 pp PDF](https://jordanendres.com/papers/zklut-frontier.pdf)

Proof-Carrying Post-Quantum Lookup-Native zkML engine (strictly 0 B GPU) fusing Kerdock K(4) 8× sign-twisted FWHT16 lookup linear layers, stage-collapsed Weighted-Histogram LogUp-GKR, dual-mode (open_weight and zk_blinded) KoalaBear F_{p^4} Affine-Combiner BaseFold PCS (104.48-bit PQ soundness at ρ=1/2 q=162 with 30-bit PoW vs -57.52-bit broken scalar F_{p^4}), header-only C++20 AVX-512/AVX2/scalar kernels (0 mod-p drift, bit-exact BLAKE3), Z3/SymPy 9/9 checks, 10/10 cryptographic red-team rejections, ZK KS p=0.7246 audit, and Pure-Init Lean 4.37.0 verification (24/24 T1–T4 theorems, 8/8 neg controls, 3/3 Qwen2.5 layer certs). Reaches up to 3.92× speedup vs Sable-Fp8, 2.01× vs Sable-Fp4-Affine, 16× weight-commit reduction, proves a 4,902.7× GF(2^128) carry tax, and certifies Qwen2.5-0.5B (93.65% greedy match) and Qwen2.5-7B (0.998642 cosine).

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `24` axiom-pinned theorems (`9` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/zklut-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/zklut-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python -m pytest -v`
- **Related:** [`SphereLUT`](https://github.com/inSeas0n/SphereLUT), [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`safebarrier-av`](https://github.com/inSeas0n/safebarrier-av)

<details>
<summary>BibTeX (zklut-frontier v1.0.0)</summary>

```bibtex
@software{endres2026zklut,
  author       = {Jordan D. Endres},
  title        = {ZKLUT-Frontier: Proof-Carrying Post-Quantum Lookup-Native zkML (K(4) FWHT16 + WH-LogUp-GKR + F\\_{p\\^{}4} Affine-Combiner BaseFold + Pure-Init Lean 4.37.0)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25274222},
  url          = {https://doi.org/10.5281/zenodo.25274222}
}
```

</details>

### [reltaylor-fp](https://github.com/inSeas0n/reltaylor-fp) (`v1.0.0` · `2026-12-16` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25274884`](https://doi.org/10.5281/zenodo.25274884) · **Concept DOI:** [`10.5281/zenodo.25274883`](https://doi.org/10.5281/zenodo.25274883) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#reltaylor-fp](https://jordanendres.com/systems#reltaylor-fp) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/reltaylor-fp.pdf)

Proof-carrying IEEE-754 floating-point roundoff verifier and automated numerical repair engine (strictly 0 B GPU) combining rounding-aware Taylor models, exact-rational HiGHS/Clarabel Farkas joint-LP conflict certificates (6/6 + 6/6 projected to exact ℚ), Z3 QF_FP/QF_NRA counterexamples, header-only C++20 AVX-512/AVX2/scalar outward-rounded SIMD branch-and-bound and Boldo-Muller guarded EFT kernels (7.61× FP64 and 6.93× FP32 geomean speedups, 0 raw IEEE-754 bit mismatches across 100k+ boxes, 0 enclosure breaches), and a Pure-Init Lean 4.37.0 tower (43/43 audited T1–T4 theorems, 9/9 failing neg controls, 44/44 standalone emitted certificates). Certifies 25/25 FPBench/FPTaylor/Real2Float benchmarks (3.52× vs Interval, 1.95× vs Affine), repairs 13/13 ML/scientific kernels (3 overflows eliminated, 2,237.0× geomean error drop), and catches 12/12 adversarial soundness attacks.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `219` axiom-pinned theorems (`113` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/reltaylor-fp/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/reltaylor-fp/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python -m pytest -v`
- **Related:** [`safebarrier-av`](https://github.com/inSeas0n/safebarrier-av), [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`zklut-frontier`](https://github.com/inSeas0n/zklut-frontier)

<details>
<summary>BibTeX (reltaylor-fp v1.0.0)</summary>

```bibtex
@software{endres2026reltaylorfp,
  author       = {Jordan D. Endres},
  title        = {RelTaylor-FP: Proof-Carrying IEEE-754 Rounding-Aware Relational Taylor-Model Verifier and AVX-512 Numerical Repair Engine},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25274884},
  url          = {https://doi.org/10.5281/zenodo.25274884}
}
```

</details>

### [qldpc-frontier](https://github.com/inSeas0n/qldpc-frontier) (`v1.0.0` · `2026-12-16` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25275054`](https://doi.org/10.5281/zenodo.25275054) · **Concept DOI:** [`10.5281/zenodo.25275053`](https://doi.org/10.5281/zenodo.25275053) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#qldpc](https://jordanendres.com/systems#qldpc) · **Preprint:** [9 pp PDF](https://jordanendres.com/papers/qldpc-frontier.pdf)

Proof-carrying Quantum LDPC circuit-distance verifier, Proxima/Cutwidth syndrome-extraction-circuit (SEC) co-design compiler, and zero-dependency header-only C++20 AVX-512/AVX2/scalar ZMM16 Guided-Frontier & Sliding-Window decoder (strictly 0 B GPU). Combines a Pure-Init Lean 4.37.0 T1–T4 tower (17/17 audited theorems, 8/8 failing neg controls) with 14 standalone code/schedule certificates across BB72–BB288 and non-abelian Mitten [[300,60,14]] over C₁₀ × S₃; triple-solver exact distance parity (HiGHS, CP-SAT, Z3); Pauli-tableau Heisenberg SEC crosstalk verification catching 36/36 bad entanglements fail-closed; 4,284/4,284 exact Stim DEM mechanism parity; 100k-step bit-exact f32/f64 ZMM16 XOR-convolution parity (0.00e+00 drift); and sealed B=1 circuit-level LER benchmarks (0/160 Gross144 Y-bias fails vs 4/160 Relay-BP and 1/160 BP+OSD0) with transparent exact-DP vs heuristic latency trade-offs.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `33` axiom-pinned theorems (`33` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/qldpc-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/qldpc-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python -m pytest -v`
- **Related:** [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`safebarrier-av`](https://github.com/inSeas0n/safebarrier-av), [`zklut-frontier`](https://github.com/inSeas0n/zklut-frontier)

<details>
<summary>BibTeX (qldpc-frontier v1.0.0)</summary>

```bibtex
@software{endres2026qldpc,
  author       = {Jordan D. Endres},
  title        = {QLDPC-Frontier: Proof-Carrying Quantum LDPC Circuit-Distance Certification, Proxima/Cutwidth SEC Co-Design \\& AVX-512 ZMM16 Guided-Frontier Sliding-Window Decoder},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25275054},
  url          = {https://doi.org/10.5281/zenodo.25275054}
}
```

</details>

### [ckks-slot-compiler](https://github.com/inSeas0n/ckks-slot-compiler) (`v1.1.0` · `2026-12-17` · `math-crypto-numeric` · Flagship)

**Version DOI:** [`10.5281/zenodo.25316901`](https://doi.org/10.5281/zenodo.25316901) · **Concept DOI:** [`10.5281/zenodo.25276495`](https://doi.org/10.5281/zenodo.25276495) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#slotgraph](https://jordanendres.com/systems#slotgraph) · **Preprint:** [6 pp PDF](https://jordanendres.com/papers/ckks-slot-compiler.pdf)

Proof-carrying four-layer cross-layer CKKS complex-slot compiler and real 128-bit RLWE execution engine (strictly 0 B GPU). Unifies complex-plaintext linear matrix fusion, zero-level cyclotomic phase monomial rewriting (M = X^(N/4)), exact 1-HMult dual-lane squaring (DSq) and CrossProd identities, and 2D/3D Triple-Hoisted BSGS schedules inside a zero-dependency Go DRed-CC v2 e-graph (v1.1.0 noscan arena/WCOJ/AVX-512 engine hitting 3.76× ComplexFusion, 3.70× CyclicRotationRing, and 3.03× SwiGLU48 with −96.5% allocs) with paired HiGHS and CP-SAT exact extraction (0.0 optimality gap parity), a Pure-Init Lean 4.37.0 proof tower (51 audited public theorems, 7/7 failing negative controls), a header-only C++20 50-bit AVX-512IFMA real RNS-CKKS engine (1.75× 1T INTT speedup, 0/10,000 scalar limb mismatches), and 21 zero-#include sm_89 CUDA NVRTC kernels.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `51` axiom-pinned theorems (`51` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/ckks-slot-compiler/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/ckks-slot-compiler/blob/main/comparator.json)
- **Primary Verification:** `CGO_ENABLED=0 go -C go test -v ./... && CUDA_VISIBLE_DEVICES=-1 uv run --no-sync python -m pytest -v`
- **Related:** [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`zklut-frontier`](https://github.com/inSeas0n/zklut-frontier)

<details>
<summary>BibTeX (ckks-slot-compiler v1.1.0)</summary>

```bibtex
@software{endres2026slotgraph,
  author       = {Jordan D. Endres},
  title        = {SlotGraph: Proof-Carrying Cross-Layer CKKS Complex-Slot and Matrix Packing Compilation via DRed-CC v2 E-Graphs, Exact ILP/CP-SAT, and Bare-Metal AVX-512IFMA RNS-CKKS},
  year         = {2026},
  month        = dec,
  version      = {1.1.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25316901},
  url          = {https://doi.org/10.5281/zenodo.25316901}
}
```

</details>

### [Engram](https://github.com/inSeas0n/Engram) (`v1.0.1` · `2026-12-09` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25025933`](https://doi.org/10.5281/zenodo.25025933) · **Concept DOI:** [`10.5281/zenodo.25025932`](https://doi.org/10.5281/zenodo.25025932) · **Licenses:** `MIT` · **Showcase:** [/systems#tools](https://jordanendres.com/systems#tools)

Minimalist floating-rail scratchpad (368×640 px) with zero in-window LLM, privacy-first Live note toggle (Wall-5 fail-closed matrix), pure Markdown persistence, and non-destructive margin whispers over native Rust MCP stdio.

- **Epistemic Tiers:** `SYSTEM_SOFTWARE`
- **Primary Verification:** `cargo test --workspace --offline && npx tsc --noEmit`
- **Related:** [`MathAbstract`](https://github.com/inSeas0n/MathAbstract), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog)

<details>
<summary>BibTeX (Engram v1.0.1)</summary>

```bibtex
@software{endres2026engram,
  author       = {Jordan D. Endres},
  title        = {Engram: Local-First Working-Memory Scratchpad and Privacy-Gated MCP Companion},
  year         = {2026},
  month        = dec,
  version      = {1.0.1},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25025933},
  url          = {https://doi.org/10.5281/zenodo.25025933}
}
```

</details>

### [datalog-guard-frontier](https://github.com/inSeas0n/datalog-guard-frontier) (`v1.0.0` · `2026-12-16` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25314309`](https://doi.org/10.5281/zenodo.25314309) · **Concept DOI:** [`10.5281/zenodo.25314308`](https://doi.org/10.5281/zenodo.25314308) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#datalog-guard](https://jordanendres.com/systems#datalog-guard) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/datalog-guard-frontier.pdf)

Proof-carrying decremental Datalog (DRed) engine and fail-closed capability reference monitor for agentic data systems, verified by 62 Pure-Init Lean 4.37.0 theorems (44 zero-axiom, 10 failing negative controls) and 18/18 Z3 symbolic checks. Ships a zero-dependency C++20/AVX-512F core reaching 441.05× vs SQLite recursive CTEs (48.85× Python, 58.7 µs/retract), 12/12 3-way Lean/C++/Python golden parity, and 12/12 fail-closed red-team defenses strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/datalog-guard-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/datalog-guard-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`sqlcert-frontier`](https://github.com/inSeas0n/sqlcert-frontier), [`eqabscert-frontier`](https://github.com/inSeas0n/eqabscert-frontier), [`Engram`](https://github.com/inSeas0n/Engram)

<details>
<summary>BibTeX (datalog-guard-frontier v1.0.0)</summary>

```bibtex
@software{endres2026datalogguard,
  author       = {Jordan D. Endres},
  title        = {DatalogGuard: Proof-Carrying Decremental Datalog \& Capability Reference Monitor for Reliable Agentic Data Systems},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25314309},
  url          = {https://doi.org/10.5281/zenodo.25314309}
}
```

</details>

### [sqlcert-frontier](https://github.com/inSeas0n/sqlcert-frontier) (`v1.0.0` · `2026-12-16` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25314311`](https://doi.org/10.5281/zenodo.25314311) · **Concept DOI:** [`10.5281/zenodo.25314310`](https://doi.org/10.5281/zenodo.25314310) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#sqlcert](https://jordanendres.com/systems#sqlcert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/sqlcert-frontier.pdf)

Proof-carrying U-expression bag/Kleene-3VL SQL equivalence verifier, grain-aware join fan-out guard, and verified rewrite compiler certified by 80 Pure-Init Lean 4.37.0 theorems (+10 failing negative controls) and 29/29 Z3 symbolic checks. Achieves 35/35 4-way Lean/C++/AVX-512F/Python golden parity, repairs 7/7 GrainTraps with 0.0% metric distortion, runs at 219.26× AVX-512F (1.94B rows/s), and blocks 12/12 red-team attacks strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/sqlcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/sqlcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`datalog-guard-frontier`](https://github.com/inSeas0n/datalog-guard-frontier), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`eqabscert-frontier`](https://github.com/inSeas0n/eqabscert-frontier), [`probcert-frontier`](https://github.com/inSeas0n/probcert-frontier)

<details>
<summary>BibTeX (sqlcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026sqlcert,
  author       = {Jordan D. Endres},
  title        = {SQLCert: Proof-Carrying U-Expression SQL Equivalence, Grain-Aware Fan-Out Guard \& Verified Rewrite Compiler},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25314311},
  url          = {https://doi.org/10.5281/zenodo.25314311}
}
```

</details>

### [weakmemcert-frontier](https://github.com/inSeas0n/weakmemcert-frontier) (`v1.0.0` · `2026-12-16` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25314320`](https://doi.org/10.5281/zenodo.25314320) · **Concept DOI:** [`10.5281/zenodo.25314319`](https://doi.org/10.5281/zenodo.25314319) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#weakmemcert](https://jordanendres.com/systems#weakmemcert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/weakmemcert-frontier.pdf)

Proof-carrying Kleene Algebra with Tests (KAT) weak-memory sequential-consistency robustness verifier, Coarser-DPOR stateless explorer, and minimal-fence synthesizer backed by 62 Pure-Init Lean 4.37.0 theorems (61 zero-axiom, 10 failing negative controls) and 21/21 Z3 checks. Delivers 418.47× AVX-512 transitive closure (327 ns/graph), 8.89× Coarser-DPOR exploration speedup, live C++20 <atomic> litmus validation eliminating 3,878/40k relaxed anomalies to 0/40k, and 12/12 red-team blocks strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/weakmemcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/weakmemcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`costcert-frontier`](https://github.com/inSeas0n/costcert-frontier), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog)

<details>
<summary>BibTeX (weakmemcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026weakmemcert,
  author       = {Jordan D. Endres},
  title        = {WeakMemCert: Proof-Carrying KAT Weak-Memory SC-Robustness Verifier, Coarser-DPOR Explorer \& Minimal-Fence Synthesizer},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25314320},
  url          = {https://doi.org/10.5281/zenodo.25314320}
}
```

</details>

### [costcert-frontier](https://github.com/inSeas0n/costcert-frontier) (`v1.0.0` · `2026-12-16` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25314326`](https://doi.org/10.5281/zenodo.25314326) · **Concept DOI:** [`10.5281/zenodo.25314325`](https://doi.org/10.5281/zenodo.25314325) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#costcert](https://jordanendres.com/systems#costcert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/costcert-frontier.pdf)

Proof-carrying worst-case execution time (WCET), overshoot-safe Farkas, degree-2, 2-phase, and halving ranking-function cost bound certifier and CoreFi real-time pipeline verifier backed by 89 Pure-Init Lean 4.37.0 theorems (100 audited, 10 failing negative controls) and 20/20 Z3 symbolic checks. Delivers 20/20 4-way bit-exact parity, 1,421.2× AVX-512F certificate checking (0.049 µs/cert), and 12/12 fail-closed red-team defenses strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`10` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/costcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/costcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`safebarrier-av`](https://github.com/inSeas0n/safebarrier-av), [`weakmemcert-frontier`](https://github.com/inSeas0n/weakmemcert-frontier), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`probcert-frontier`](https://github.com/inSeas0n/probcert-frontier)

<details>
<summary>BibTeX (costcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026costcert,
  author       = {Jordan D. Endres},
  title        = {CostCert: Proof-Carrying WCET, Overshoot-Safe Farkas/Degree-2/2-Phase/Halving Cost Bounds \& CoreFi Real-Time Pipeline Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25314326},
  url          = {https://doi.org/10.5281/zenodo.25314326}
}
```

</details>

### [probcert-frontier](https://github.com/inSeas0n/probcert-frontier) (`v1.0.0` · `2026-12-16` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25314332`](https://doi.org/10.5281/zenodo.25314332) · **Concept DOI:** [`10.5281/zenodo.25314331`](https://doi.org/10.5281/zenodo.25314331) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#probcert](https://jordanendres.com/systems#probcert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/probcert-frontier.pdf)

Proof-carrying exact probabilistic loop kernel, signed l1 fixed-point inference, and arbitrary-degree dilated Schur-Cohn-Bezoutian closed-unit-disk zero-freeness certifier backed by 210 Pure-Init Lean 4.37.0 theorems (78 audited, 10 failing negative controls) and 17/17 Z3 symbolic checks. Delivers 20/20 4-way golden parity, 2,702× polynomial and 1,582× Bellman AVX-512F kernels, 75.7× DRed(64) incremental maintenance, and 12/12 red-team defenses strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`4` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/probcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/probcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`safebarrier-av`](https://github.com/inSeas0n/safebarrier-av), [`costcert-frontier`](https://github.com/inSeas0n/costcert-frontier), [`eqabscert-frontier`](https://github.com/inSeas0n/eqabscert-frontier), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog)

<details>
<summary>BibTeX (probcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026probcert,
  author       = {Jordan D. Endres},
  title        = {ProbCert: Proof-Carrying Exact Probabilistic Loop Kernels, Signed Fixed-Point Inference, and Dilated Schur-Cohn-Bezoutian Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25314332},
  url          = {https://doi.org/10.5281/zenodo.25314332}
}
```

</details>

### [eqabscert-frontier](https://github.com/inSeas0n/eqabscert-frontier) (`v1.0.0` · `2026-12-16` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25314335`](https://doi.org/10.5281/zenodo.25314335) · **Concept DOI:** [`10.5281/zenodo.25314334`](https://doi.org/10.5281/zenodo.25314334) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#eqabscert](https://jordanendres.com/systems#eqabscert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/eqabscert-frontier.pdf)

Proof-carrying flow-sensitive abstract-interpretation equality saturation and lossless B-hyperpath e-graph cycle certifier verified by 89 Pure-Init Lean 4.37.0 theorems (64 audited, 10 failing negative controls) and 28/28 Z3 symbolic checks. Certifies 120 cyclic e-graphs with 0 lost DAGs and 0 cyclic leaks, achieves 38/38 4-way bit-exact parity, 3,275.9× AVX-512F bitset B-hypergraph throughput, 105.2× DRed retraction, and 12/12 red-team blocks strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/eqabscert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/eqabscert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`datalog-guard-frontier`](https://github.com/inSeas0n/datalog-guard-frontier), [`sqlcert-frontier`](https://github.com/inSeas0n/sqlcert-frontier)

<details>
<summary>BibTeX (eqabscert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026eqabscert,
  author       = {Jordan D. Endres},
  title        = {EqAbsCert: Proof-Carrying Flow-Sensitive Abstract-Interpretation Equality Saturation and Lossless B-Hyperpath E-Graph Cycle Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25314335},
  url          = {https://doi.org/10.5281/zenodo.25314335}
}
```

</details>

### [typeconfguard-frontier](https://github.com/inSeas0n/typeconfguard-frontier) (`v1.0.0` · `2026-12-16` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25315660`](https://doi.org/10.5281/zenodo.25315660) · **Concept DOI:** [`10.5281/zenodo.25315659`](https://doi.org/10.5281/zenodo.25315659) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#typeconfguard](https://jordanendres.com/systems#typeconfguard) · **Preprint:** [8 pp PDF](https://jordanendres.com/papers/typeconfguard-frontier.pdf)

Proof-carrying real-ideal type-confusion security verifier for MCP tool boundaries and smart contracts unified with flexibly graded effect trees over typed partially ordered monoids, backed by 78 Pure-Init Lean 4.37.0 theorems (0 Classical.choice, 10 failing negative controls) and 5/5 Z3 algebraic laws + 6/6 witnesses. Delivers 28/28 4-way bit-exact parity, read-only audit of 100/100 live MCP schemas, 991.47 Mchecks/s (128.14×) AVX-512F boundary checking, and 12/12 fail-closed red-team defenses strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/typeconfguard-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/typeconfguard-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`datalog-guard-frontier`](https://github.com/inSeas0n/datalog-guard-frontier), [`weakmemcert-frontier`](https://github.com/inSeas0n/weakmemcert-frontier)

<details>
<summary>BibTeX (typeconfguard-frontier v1.0.0)</summary>

```bibtex
@software{endres2026typeconfguard,
  author       = {Jordan D. Endres},
  title        = {TypeConfGuard: Proof-Carrying MCP \\& Smart-Contract Type-Confusion Security, Real-Ideal Emulation \\& Flexibly Graded Effect Tree Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25315660},
  url          = {https://doi.org/10.5281/zenodo.25315660}
}
```

</details>

### [chopcert-frontier](https://github.com/inSeas0n/chopcert-frontier) (`v1.0.0` · `2026-12-16` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25315670`](https://doi.org/10.5281/zenodo.25315670) · **Concept DOI:** [`10.5281/zenodo.25315669`](https://doi.org/10.5281/zenodo.25315669) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#chopcert](https://jordanendres.com/systems#chopcert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/chopcert-frontier.pdf)

Proof-carrying certifier for trigger-aware transaction chopping, selfish-model query containment under integrity constraints, and induction-reduction Lipton mover linearizability, backed by 79 Pure-Init Lean 4.37.0 theorems (0 Classical.choice, 10 failing negative controls) and 5/5 Z3 checks. Delivers 19/19 4-way bit-exact parity, 24/24 OLTP/IR workload certifications, read-only audit of 25/25 local SQLite databases, up to 111.04× AVX-512F bitmatrix SC-cycle speedup, and 12/12 fail-closed red-team defenses strictly at 0 B GPU.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `28` axiom-pinned theorems (`28` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/chopcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/chopcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`sqlcert-frontier`](https://github.com/inSeas0n/sqlcert-frontier), [`datalog-guard-frontier`](https://github.com/inSeas0n/datalog-guard-frontier), [`weakmemcert-frontier`](https://github.com/inSeas0n/weakmemcert-frontier), [`eqabscert-frontier`](https://github.com/inSeas0n/eqabscert-frontier)

<details>
<summary>BibTeX (chopcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026chopcert,
  author       = {Jordan D. Endres},
  title        = {ChopCert: Proof-Carrying Trigger-Aware Transaction Chopping, Selfish-Model Query Containment \\& Induction-Reduction Concurrency Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25315670},
  url          = {https://doi.org/10.5281/zenodo.25315670}
}
```

</details>

### [statcert-frontier](https://github.com/inSeas0n/statcert-frontier) (`v1.0.0` · `2026-12-17` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25323449`](https://doi.org/10.5281/zenodo.25323449) · **Concept DOI:** [`10.5281/zenodo.25323448`](https://doi.org/10.5281/zenodo.25323448) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#statcert](https://jordanendres.com/systems#statcert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/statcert-frontier.pdf)

Strictly 0 B GPU proof-carrying statistical study-design and claim certifier uniting five formal laws (ST1–ST5): linear single-shot blind-holdout conservation and epistemic-tier monotonicity (ST1), finite-space Ville supermartingale optional stopping and exact rational Simon (1989) two-stage Type-I/power bounds (ST2), weighted e-LOND spending and constructive cluster-ID DEFF deduplication (ST3), matched-denominator subgroup non-regression with thin-support and NaN isolation (ST4), and datamarked source-exclusion provenance non-interference (ST5). Backed by 71 positive (60 audited public) Pure-Init Lean 4.37.0 theorems (0 Classical.choice, 5/5 paranoid + Palomar kernels, 10/10 neg controls), 17/17 Z3 + 10/10 SymPy Rational checks, 24/24 0.0-ULP 3-way parity, 0/20 SciFact verdict flips (vs 20/20 naive), 798.1× AVX-512F paired cluster-bootstrap (2.00 B draws/s at 50k), 395.5× (11.11× scalar) Ville/e-LOND, read-only Channel-1 audits (63 EV rows + 15/15 manifests), and 12/12 red-team blocks.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `26` axiom-pinned theorems (`26` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/statcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/statcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`probcert-frontier`](https://github.com/inSeas0n/probcert-frontier), [`sqlcert-frontier`](https://github.com/inSeas0n/sqlcert-frontier), [`typeconfguard-frontier`](https://github.com/inSeas0n/typeconfguard-frontier), [`costcert-frontier`](https://github.com/inSeas0n/costcert-frontier)

<details>
<summary>BibTeX (statcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026statcert,
  author       = {Jordan D. Endres},
  title        = {StatCert: Proof-Carrying Study-Design Types, Blind-Holdout Linearity, Anytime-Valid e-Value/Ville Soundness \\& Source-Exclusion Claim Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25323449},
  url          = {https://doi.org/10.5281/zenodo.25323449}
}
```

</details>

### [proofindexcert-frontier](https://github.com/inSeas0n/proofindexcert-frontier) (`v1.0.0` · `2026-12-17` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25326209`](https://doi.org/10.5281/zenodo.25326209) · **Concept DOI:** [`10.5281/zenodo.25326208`](https://doi.org/10.5281/zenodo.25326208) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#proofindexcert](https://jordanendres.com/systems#proofindexcert) · **Preprint:** [6 pp PDF](https://jordanendres.com/papers/proofindexcert-frontier.pdf)

Strictly 0 B GPU proof-carrying formal theorem indexing, rewrite-driven SMT-LIB compilation, and dependency-aware repository alignment certifier uniting four soundness laws (PI1–PI4): modulo-rewrite and dependent-safe (x not in FV(B)) binder-permutation theorem hashing (PI1), Smtlink-3 guarded Nat subtraction, UInt32 wraparound, and division-by-zero SMT-LIB lowering (PI2), FormalWeaver frozen-upstream DAG verification and canonical PI1 spec-hash semantic alignment (PI3), and mandatory SAT(H) anti-vacuity inhabitation (PI4). Backed by 83 positive (63 audited public, 26 Challenge.lean) Pure-Init Lean 4.37.0 theorems (5/5 paranoid + Palomar kernels, 10/10 failing neg controls), 16/16 fail-closed Z3 5.5.0 checks, 100% 3-way golden parity (15/15 pairs + 4/4 DAG nodes), Zen 5 AVX-512F 200k-theorem Merkle hashing at 57.97M thms/s (478.23M nodes/s, 1,110.93× vs Python, 1.894× vs scalar), strictly read-only Channel-1 audits of 12 Constellation repos (1,160 thms) and 72 mathlib4 files (1,892 thms), and 12/12 red-team blocks.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `26` axiom-pinned theorems (`23` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/proofindexcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/proofindexcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`MathAbstract`](https://github.com/inSeas0n/MathAbstract), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`eqabscert-frontier`](https://github.com/inSeas0n/eqabscert-frontier), [`probcert-frontier`](https://github.com/inSeas0n/probcert-frontier)

<details>
<summary>BibTeX (proofindexcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026proofindexcert,
  author       = {Jordan D. Endres},
  title        = {ProofIndexCert: Proof-Carrying Modulo-Rewrite \\& Binder-Permutation Theorem Equivalence Hashing, Rewrite-Driven SMT-LIB Compilation \\& Dependency-Aware Formal Repository Alignment Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25326209},
  url          = {https://doi.org/10.5281/zenodo.25326209}
}
```

</details>

### [safefficert-frontier](https://github.com/inSeas0n/safefficert-frontier) (`v1.0.0` · `2026-12-17` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25326697`](https://doi.org/10.5281/zenodo.25326697) · **Concept DOI:** [`10.5281/zenodo.25326696`](https://doi.org/10.5281/zenodo.25326696) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#safefficert](https://jordanendres.com/systems#safefficert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/safefficert-frontier.pdf)

Strictly 0 B GPU proof-carrying cross-language FFI and ABI certification stack uniting four mechanized law families (SF1–SF4): C-ABI struct layout alignment, Rust bool niche validity, and disjoint/non-wrapping mutable slice boundaries (SF1), R2C2 C-to-Rust LLVM-IR BitVec refinement covering SignExt/ZeroExt and nsw/nuw/sdiv overflow guards (SF2), view-typed 64-bit partial-borrow disjointness and callee containment (SF3), and straight-line sail-x86 RFLAGS parity plus Win64/SysV callee-saved register preservation (SF4). Backed by 78 audited Pure-Init Lean 4.37.0 theorems (33 Challenge.lean pins, 5/5 paranoid + Palomar kernels, 10/10 failing neg controls), 24/24 separated QF_LIA/QF_BV Z3 5.5.0 checks (bv2int_used=false), 35/35 3-way golden parity, 24/24 structured suites (100% recall, 0 false accepts), strictly read-only Channel-1 audits of 13/13 Constellation FFI repos (17 structs, 169 functions, 0 drift) and 21 Rust files, Zen 5 AVX-512F throughput up to 2,322.9M rec/s (11.64× scalar, 249.68× Python on SF3), and 12/12 red-team blocks.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `33` axiom-pinned theorems (`19` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/safefficert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/safefficert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`kernelguard-frontier`](https://github.com/inSeas0n/kernelguard-frontier), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`simdcert-frontier`](https://github.com/inSeas0n/simdcert-frontier), [`weakmemcert-frontier`](https://github.com/inSeas0n/weakmemcert-frontier)

<details>
<summary>BibTeX (safefficert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026safefficert,
  author       = {Jordan D. Endres},
  title        = {SafeFFICert: Proof-Carrying Safe Rust/Python FFI Contracts, R2C2 LLVM-IR Refinement, View-Typed Partial Borrows and sail-x86 Win64/SysV ABI Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25326697},
  url          = {https://doi.org/10.5281/zenodo.25326697}
}
```

</details>

### [infoflowcert-frontier](https://github.com/inSeas0n/infoflowcert-frontier) (`v1.0.0` · `2026-12-17` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25327594`](https://doi.org/10.5281/zenodo.25327594) · **Concept DOI:** [`10.5281/zenodo.25327593`](https://doi.org/10.5281/zenodo.25327593) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#infoflowcert](https://jordanendres.com/systems#infoflowcert) · **Preprint:** [6 pp PDF](https://jordanendres.com/papers/infoflowcert-frontier.pdf)

Strictly 0 B GPU proof-carrying information-flow certifier uniting five formal laws (IF1–IF5): imperative nontransitive noninterference with pc-stack confinement, audited declassifiers, and Engram Wall-5 two-way certification (IF1), I-DSA interval-field-sensitive heap taint overlap soundness/completeness eliminating 100.0% spurious scalar-header taint across 352/352 fields (IF2), exact integer-scaled Sightline attention noninterference and Lipschitz sensitivity certifying 80.0% pruning while blocking 20/20 faint/duplicate traps (IF3), 128-bit discrete split-conformal finite-sample calibration (IF4), and Nat-semiring additive multiplicity tracking coupled into @ntni_guard and PromptFlowFirewall (IF5). Backed by 53 positive / 52 public Pure-Init Lean 4.37.0 theorems (24/24 Challenge.lean pins, 0 Classical.choice, 0 Quot.sound, 5/5 paranoid + Palomar kernels, 10/10 failing neg controls), 10/10 Z3 laws + 8/8 BUG witnesses, 40/40 4-way golden parity and 24/24 Cohort A workloads (0 drift), Zen 5 AVX-512F rates of 2.99 B checks/s NTNI (363.7× Py), 3.52 B fields/s I-DSA (117.6× Py), and 7.90 B tok/s Sightline (104.9× Py, 4.34× scalar), read-only audits of Engram Wall-5 and 100 local MCP schemas (0 bypass), and 12/12 red-team blocks.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `24` axiom-pinned theorems (`24` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/infoflowcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/infoflowcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`typeconfguard-frontier`](https://github.com/inSeas0n/typeconfguard-frontier), [`datalog-guard-frontier`](https://github.com/inSeas0n/datalog-guard-frontier), [`zklut-frontier`](https://github.com/inSeas0n/zklut-frontier), [`statcert-frontier`](https://github.com/inSeas0n/statcert-frontier)

<details>
<summary>BibTeX (infoflowcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026infoflowcert,
  author       = {Jordan D. Endres},
  title        = {InfoFlowCert: Proof-Carrying Nontransitive IFC, I-DSA Interval Heap Taint, Sightline Calibrated LLM Data-Flow \\& Semiring-Graded Multiplicity Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25327594},
  url          = {https://doi.org/10.5281/zenodo.25327594}
}
```

</details>

### [fdrcert-frontier](https://github.com/inSeas0n/fdrcert-frontier) (`v1.1.0` · `2026-12-22` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25552937`](https://doi.org/10.5281/zenodo.25552937) · **Concept DOI:** [`10.5281/zenodo.25407628`](https://doi.org/10.5281/zenodo.25407628) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#fdrcert](https://jordanendres.com/systems#fdrcert) · **Preprint:** [6 pp PDF](https://jordanendres.com/papers/fdrcert-frontier.pdf)

Strictly 0 B GPU, zero-float-TCB proof-carrying multiple-testing certifier unifying eight finite-rational laws inside a ten-module Pure-Init Lean 4.37.0 constructive tower: two-branch weighted Benjamini–Hochberg calibration (FD1), compound Su–Liang e-budget and subset-peeled Bayesian local FDR bounds (FD2), ordered rejection-count monotonicity and arbitrary-dependence harmonic fallback penalties (FD3), randomized conditional p-carving post-selection thresholding (FD4), clipped total-variation ball reverse information projection (TV-ball RIPr) composite-null e-variables (FD5), label-free shortlist ETD@K/Shortlist-FDR duality and 2D Singleton-Rescue Pareto gating (FD6), exact Bayes prior-odds probability transport, binomial panel-thinning expected rank shrinkage, and bounded soft additive logit reranking (FD7), and 2-stage Benjamini–Bogomolov hierarchical selective FDR control (FD8). Verified across 254 positive / 245 public theorems (105 VerifyAxioms, 49 Challenge.lean pins, 0 Classical.choice, 5/5 Palomar + paranoid kernels, 16/16 failing neg controls), 48/48 Z3 QF_LRA/QF_NRA checks (0 unknown), 80/80 bit-exact 4-way cryptographic golden vectors, a zero-FMA C11/AVX-512F engine across 7 batched kernels delivering up to 11.62× speedups (FD3 11.62×, FD1 4.52×, FD8 4.02×, FD2 3.12×, FD7 2.46×, FD5 2.45×, FD6 2.00×) at 0.0-ULP parity (p < 0.0002), strictly read-only Channel-1 audits yielding a 5.26× file-drawer threshold tightening (ξ = 19/2000 vs. 0.05), and 22/22 fail-closed red-team probes (14 primary + 8 seam, 48/48 benign).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `49` axiom-pinned theorems (`49` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/fdrcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/fdrcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`statcert-frontier`](https://github.com/inSeas0n/statcert-frontier), [`probcert-frontier`](https://github.com/inSeas0n/probcert-frontier), [`sqlcert-frontier`](https://github.com/inSeas0n/sqlcert-frontier), [`typeconfguard-frontier`](https://github.com/inSeas0n/typeconfguard-frontier)

<details>
<summary>BibTeX (fdrcert-frontier v1.1.0)</summary>

```bibtex
@software{endres2026fdrcert,
  author       = {Jordan D. Endres},
  title        = {FDRCert: Proof-Carrying Weighted Benjamini--Hochberg, Compound Local FDR, Ordered Fallback, P-Carving Selection, TV-Ball RIPr, Shortlist ETD@K, Prior-Odds Transport \\& Benjamini--Bogomolov FDR Certifier},
  year         = {2026},
  month        = dec,
  version      = {1.1.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25552937},
  url          = {https://doi.org/10.5281/zenodo.25552937}
}
```

</details>

### [entanglecert-frontier](https://github.com/inSeas0n/entanglecert-frontier) (`v1.0.0` · `2026-12-17` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25338157`](https://doi.org/10.5281/zenodo.25338157) · **Concept DOI:** [`10.5281/zenodo.25338155`](https://doi.org/10.5281/zenodo.25338155) · **Licenses:** `MIT` / `CC0-1.0` / `CC-BY-4.0` · **Showcase:** [/systems#entanglecert](https://jordanendres.com/systems#entanglecert) · **Preprint:** [7 pp PDF](https://jordanendres.com/papers/entanglecert-frontier.pdf)

Strictly 0 B GPU, zero-float-TCB exact-ℚ/ℚ[i] quantum entanglement certifier unifying five laws inside an 11-file Pure-Init Lean 4.37.0 constructive tower: toroidal-core PPT-squared composition for DOC channels (EN1), NPT bound entanglement witnesses across every dimension d ≥ 3 (EN2), PPT entanglement-cost trace monotonicity and three-qubit 2-extendibility monogamy F ≤ 3/4 (EN3), pure-ℚ level-1 NPA Tsirelson SOS B² ≤ 8 and threshold-mixing equivalence (EN4), and non-Markovianity plus GKSL Kossakowski physicality repair (EN5). Backed by 187 positive / 87 audited theorems (25 Challenge.lean pins, 0 Classical.choice, 5/5 Palomar kernels, 10/10 failing neg controls), 37/37 Z3 checks, 44/44 3-way golden parity, 0.2335 ms exact-ℚ verification vs 0.4135 ms Clarabel discovery, 96/96 GKSL repairs, 2/2 −1e-10 boundary cliffs caught, and 12/12 red-team blocks.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `25` axiom-pinned theorems (`25` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/entanglecert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/entanglecert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-sync pytest -v`
- **Related:** [`qldpc-frontier`](https://github.com/inSeas0n/qldpc-frontier), [`flagspeccert-frontier`](https://github.com/inSeas0n/flagspeccert-frontier), [`safebarrier-av`](https://github.com/inSeas0n/safebarrier-av), [`reltaylor-fp`](https://github.com/inSeas0n/reltaylor-fp)

<details>
<summary>BibTeX (entanglecert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026entanglecert,
  author       = {Jordan D. Endres},
  title        = {EntangleCert: Proof-Carrying Quantum Entanglement, PPT-Squared Toroidal Cores, NPT Bound Entanglement in Every Dimension d >= 3, Extendibility Monogamy, Synchronous NPA Nonlocality, and GKSL Kossakowski Physicality},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25338157},
  url          = {https://doi.org/10.5281/zenodo.25338157}
}
```

</details>

### [libcrux-codecert](https://github.com/inSeas0n/libcrux-codecert) (`v1.0.0` · `2026-12-20` · `math-crypto-numeric` · Flagship)

**Version DOI:** [`10.5281/zenodo.25445364`](https://doi.org/10.5281/zenodo.25445364) · **Concept DOI:** [`10.5281/zenodo.25445363`](https://doi.org/10.5281/zenodo.25445363) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#libcrux-codecert](https://jordanendres.com/systems#libcrux-codecert)

Real-code Pure-Init Lean 4.37.0 formal verification and BugInjection non-vacuity disproof suite targeting the deployed Rust post-quantum cryptography library cryspen/libcrux (libcrux-ml-kem v0.0.13, commit ba253df469, FIPS 203). Proves 38 positive soundness, bounds, and LWE noise-margin theorems (Barrett ±31625/±31626 overflow cliff, Montgomery exact identity, rational-sandwich constant-time Compress_d/Decompress_d, 128 ZETAS_TIMES_MONTGOMERY_R entries, 7-layer NTT bounds, 12-bit serialization bijection, FO constant-time selection, and incremental guards) alongside 9 BugInjection vulnerabilities with 13 machine-checked 0-sorry Lean disproofs (3 historical upstream reverts + 6 cryptographic/bounds mutants), 5 failing neg controls, 11/11 zero-unsafe Rust differential tests, 9/9 isolated TempDir CVE-reintroduction checks, 5/5 Palomar kernels across 36 Challenge.lean theorems, and a 3.42% Tier-1 human-audit trust boundary (0 unpatched live vulnerabilities).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `36` axiom-pinned theorems (`2` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/libcrux-codecert/blob/main/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/libcrux-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_libcrux_codecert.py -v`
- **Related:** [`zklut-frontier`](https://github.com/inSeas0n/zklut-frontier), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`ckks-slot-compiler`](https://github.com/inSeas0n/ckks-slot-compiler), [`simdcert-frontier`](https://github.com/inSeas0n/simdcert-frontier)

<details>
<summary>BibTeX (libcrux-codecert v1.0.0)</summary>

```bibtex
@software{endres2026libcruxcodecert,
  author       = {Jordan D. Endres},
  title        = {LibcruxCodeCert: Real-Code Formal Verification \\& Bug-Injection Disproof Suite for cryspen/libcrux ML-KEM},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25445364},
  url          = {https://doi.org/10.5281/zenodo.25445364}
}
```

</details>

### [wasmtime-codecert](https://github.com/inSeas0n/wasmtime-codecert) (`v1.0.0` · `2026-12-20` · `systems-hardware-verifiers` · Flagship)

**Version DOI:** [`10.5281/zenodo.25448868`](https://doi.org/10.5281/zenodo.25448868) · **Concept DOI:** [`10.5281/zenodo.25448867`](https://doi.org/10.5281/zenodo.25448867) · **Licenses:** `MIT` · **Showcase:** [/systems#wasmtime-codecert](https://jordanendres.com/systems#wasmtime-codecert)

Real-code Pure-Init Lean 4.37.0 formal verification and BugInjection non-vacuity disproof suite targeting the deployed Rust Cranelift compiler sandbox core in bytecodealliance/wasmtime (cranelift-codegen + cranelift-entity, main@150776ea0b, post-v51.0.2 security baseline). Formalizes 5 Cranelift sandbox-isolation pillars across 46 positive Pure-Init Lean modules (46 audited public theorems, 37 curated Challenge.lean theorems passing 5/5 Palomar kernels), paired with 9/9 BugInjection disproofs (6 Historical CVEs H1–H6 + 3 Mutants M1–M3, 9/9 PASS_BUG_CAUGHT in isolated TempDir Rust runs), 57/57 zero-unsafe Rust golden-vector parity tests (17/17 pass), 10/10 failing neg controls, and a 1.38% Tier-1 human-audit trust boundary (0 unpatched exploitable live defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `57` axiom-pinned theorems (`57` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/wasmtime-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/wasmtime-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_wasmtime_codecert.py -v`
- **Related:** [`libcrux-codecert`](https://github.com/inSeas0n/libcrux-codecert), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`safefficert-frontier`](https://github.com/inSeas0n/safefficert-frontier)

<details>
<summary>BibTeX (wasmtime-codecert v1.0.0)</summary>

```bibtex
@software{endres2026wasmtimecodecert,
  author       = {Jordan D. Endres},
  title        = {WasmtimeCodeCert: Real-Code Formal Verification \\& Bug-Injection Disproof Suite for bytecodealliance/wasmtime (Cranelift)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25448868},
  url          = {https://doi.org/10.5281/zenodo.25448868}
}
```

</details>

### [constellation-core](https://github.com/inSeas0n/constellation-core) (`v4.3.0` · `2026-12-30` · `egraphs-data-prob-tools` · Flagship)

**Version DOI:** [`10.5281/zenodo.25817801`](https://doi.org/10.5281/zenodo.25817801) · **Concept DOI:** [`10.5281/zenodo.25448872`](https://doi.org/10.5281/zenodo.25448872) · **Licenses:** `MIT` · **Showcase:** [/systems#constellation-core](https://jordanendres.com/systems#constellation-core)

55-pillar Pure-Init Lean 4.37.0 Single-Canon Convergence shared proof library unifying RatQ..ProofChainRSI (28 core pillars), Wave87Canon..GrandUnification (18 Wave 87–91 pillars), and Pillars 47–55 (VeriWorldControl, ByteProofVM, CertKernelMPC, CoopPoolReciprocity, UniversalSixPillarBridge, RealCodeCvePedagogy, ProofCarryingExecKernel, ProofCarryingPqcAttest, and CertifiedSparseKvSkip) across 1,924 audited public theorems (1,140 zero-axiom, 784 [propext], strictly zero Classical.choice, zero Quot.sound, zero Mathlib, zero sorryAx) with 489 Challenge.lean flagship pins (233 [], 256 [propext]) passing full Palomar 7/7 + 8/8 verification (K1–K5 + K6 #trusted_closure + K7 QED_LEAF + K8 Refuto). Ships deterministic zero-network 55-module amalgamation (dist/ConstellationCoreSingle.lean, 2,010,438 B, 87.99% ReplayBench LOC cut across 18 tasks), 469 C3/A Diffo golden parity vectors (r = 1.0, 0 mismatches), 158/158 failing kernel negative controls, and a binder-modulo proof hypergraph (0 taint leaks).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `489` axiom-pinned theorems (`489` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/constellation-core/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/constellation-core/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run python -m pytest tests/test_constellation_core.py -v`
- **Related:** [`proofindexcert-frontier`](https://github.com/inSeas0n/proofindexcert-frontier), [`libcrux-codecert`](https://github.com/inSeas0n/libcrux-codecert), [`wasmtime-codecert`](https://github.com/inSeas0n/wasmtime-codecert), [`MathAbstract`](https://github.com/inSeas0n/MathAbstract)

<details>
<summary>BibTeX (constellation-core v4.3.0)</summary>

```bibtex
@software{endres2026constellationcore,
  author       = {Jordan D. Endres},
  title        = {ConstellationCore: Pure-Init Lean 4.37.0 55-Pillar Single-Canon Convergence Shared Proof Canon (RatQ..CertifiedSparseKvSkip), Offline Amalgamation & Binder-Modulo Proof Hypergraph},
  year         = {2026},
  month        = dec,
  version      = {4.3.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25817801},
  url          = {https://doi.org/10.5281/zenodo.25817801}
}
```

</details>

### [rustls-codecert](https://github.com/inSeas0n/rustls-codecert) (`v1.0.0` · `2026-12-20` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25451905`](https://doi.org/10.5281/zenodo.25451905) · **Concept DOI:** [`10.5281/zenodo.25451904`](https://doi.org/10.5281/zenodo.25451904) · **Licenses:** `MIT` · **Showcase:** [/systems#rustls-codecert](https://jordanendres.com/systems#rustls-codecert)

Real-code Pure-Init Lean 4.37.0 formal verification and BugInjection non-vacuity disproof suite targeting deployed rustls/rustls (v/0.23.49, RFC 9846 TLS 1.3). First production consumer of bit-exact vendored ConstellationCoreSingle.lean, formalizing 5 RFC 9846 pillars (record epoch monotonicity, PQ hybrid kx_hint & ECH rejection isolation, pre-auth Brotli window cap & complete_io termination, session-secret Debug non-interference, and AEAD sequence pre-checks + post-HRR / 0-RTT guards) across 47 Pure-Init Lean modules (145 public / 166 positive theorems, 40 curated Challenge.lean pins passing 5/5 Palomar kernels), paired with 9/9 BugInjection disproofs (H1–H6 historical GHSAs + M1–M3 mutants, 9/9 PASS_BUG_CAUGHT in isolated TempDir Rust runs), 64/64 zero-unsafe Rust golden vectors, 10/10 failing neg controls, and a 0.6176% project-owned Tier-1 TCB (0 unpatched live defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `40` axiom-pinned theorems (`38` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/rustls-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/rustls-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_rustls_codecert.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`libcrux-codecert`](https://github.com/inSeas0n/libcrux-codecert), [`wasmtime-codecert`](https://github.com/inSeas0n/wasmtime-codecert), [`hickory-codecert`](https://github.com/inSeas0n/hickory-codecert)

<details>
<summary>BibTeX (rustls-codecert v1.0.0)</summary>

```bibtex
@software{endres2026rustlscodecert,
  author       = {Jordan D. Endres},
  title        = {RustlsCodeCert: Real-Code Formal Verification \\& Bug-Injection Disproof Suite for rustls/rustls (v/0.23.49, RFC 9846 TLS 1.3)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25451905},
  url          = {https://doi.org/10.5281/zenodo.25451905}
}
```

</details>

### [hickory-codecert](https://github.com/inSeas0n/hickory-codecert) (`v1.0.0` · `2026-12-20` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25451907`](https://doi.org/10.5281/zenodo.25451907) · **Concept DOI:** [`10.5281/zenodo.25451906`](https://doi.org/10.5281/zenodo.25451906) · **Licenses:** `MIT` · **Showcase:** [/systems#hickory-codecert](https://jordanendres.com/systems#hickory-codecert)

Constructive Pure-Init Lean 4.37.0 (0 Classical.choice) real-code formal verification and BugInjection non-vacuity disproof suite targeting deployed hickory-dns/hickory-dns (v0.26.4 across hickory-proto, hickory-net, and hickory-resolver). Vendors bit-exact ConstellationCoreSingle.lean to formalize 9 DNS/DNSSEC security invariants (RFC 1035/4035/6891/9460 compression-pointer termination, TSIG/SVCB bounds, bailiwick & cache poisoning guards, and DNSSEC validation cache) across 17 Pure-Init Lean modules (162 public / 188 positive theorems, 40 curated Challenge.lean pins strictly <= {propext} passing 5/5 Palomar kernels), paired with 9/9 BugInjection disproofs (H1–H6 2026 GHSAs + M1–M3 mutants, 9/9 PASS_BUG_CAUGHT in isolated TempDir Rust runs), 48/48 zero-unsafe Rust golden vectors, 10/10 failing neg controls, and a 3.8373% project-owned Tier-1 TCB (0 unpatched live defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `40` axiom-pinned theorems (`40` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/hickory-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/hickory-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_hickory_codecert.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert), [`wasmtime-codecert`](https://github.com/inSeas0n/wasmtime-codecert), [`libp2p-codecert`](https://github.com/inSeas0n/libp2p-codecert)

<details>
<summary>BibTeX (hickory-codecert v1.0.0)</summary>

```bibtex
@software{endres2026hickorycodecert,
  author       = {Jordan D. Endres},
  title        = {HickoryCodeCert: Real-Code Formal Verification \\& Bug-Injection Disproof Suite for hickory-dns/hickory-dns (v0.26.4)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25451907},
  url          = {https://doi.org/10.5281/zenodo.25451907}
}
```

</details>

### [libp2p-codecert](https://github.com/inSeas0n/libp2p-codecert) (`v1.0.0` · `2026-12-20` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25451911`](https://doi.org/10.5281/zenodo.25451911) · **Concept DOI:** [`10.5281/zenodo.25451910`](https://doi.org/10.5281/zenodo.25451910) · **Licenses:** `MIT` · **Showcase:** [/systems#libp2p-codecert](https://jordanendres.com/systems#libp2p-codecert)

Constructive Pure-Init Lean 4.37.0 (0 Classical.choice, axioms <= {propext}) real-code formal verification and BugInjection non-vacuity disproof suite targeting deployed libp2p/rust-libp2p (libp2p-gossipsub v0.51.0 + libp2p-rendezvous v0.19.0 + libp2p-quic v0.15.0 / libp2p-tls v0.8.0). Vendors bit-exact ConstellationCoreSingle.lean to formalize 9 P2P networking invariants across 22 positive Lean modules (186 public / 200 positive theorems, 56 curated Challenge.lean pins passing 5/5 Palomar kernels), paired with 9/9 BugInjection disproofs (L1–L7 2026 HIGH GHSAs + M1–M2 late-2026 fixes, 9/9 PASS_BUG_CAUGHT in isolated TempDir Rust runs), 105,000/105,000 zero-unsafe Rust-vs-Lean differential vectors (0 mismatches), 12/12 failing neg controls, and a 1.2241% project-owned Tier-1 TCB (0 unpatched live defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `56` axiom-pinned theorems (`56` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/libp2p-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/libp2p-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_libp2p_codecert.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert), [`hickory-codecert`](https://github.com/inSeas0n/hickory-codecert), [`wasmtime-codecert`](https://github.com/inSeas0n/wasmtime-codecert)

<details>
<summary>BibTeX (libp2p-codecert v1.0.0)</summary>

```bibtex
@software{endres2026libp2pcodecert,
  author       = {Jordan D. Endres},
  title        = {Libp2pCodeCert: Real-Code Formal Verification \\& Bug-Injection Disproof Suite for libp2p/rust-libp2p},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25451911},
  url          = {https://doi.org/10.5281/zenodo.25451911}
}
```

</details>

### [pingora-codecert](https://github.com/inSeas0n/pingora-codecert) (`v1.0.0` · `2026-12-20` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25470156`](https://doi.org/10.5281/zenodo.25470156) · **Concept DOI:** [`10.5281/zenodo.25470155`](https://doi.org/10.5281/zenodo.25470155) · **Licenses:** `MIT` · **Showcase:** [/systems#pingora-codecert](https://jordanendres.com/systems#pingora-codecert)

Constructive Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound, axioms <= {propext}) real-code formal verification and BugInjection non-vacuity disproof suite targeting deployed cloudflare/pingora (v0.9.1, HTTP/1.x and HTTP/2 edge reverse proxy). Vendors bit-exact ConstellationCoreSingle.lean to formalize 9 proxy security invariants across 189 public / 208 positive theorems (69 curated Challenge.lean pins passing 5/5 Palomar kernels), paired with 9/9 BugInjection disproofs (all 8 published NVD CVEs P1–P8 + RFC 9110 §8.6 Content-Length reconciliation M1, 9/9 PASS_BUG_CAUGHT in isolated TempDir Rust runs), 108,000/108,000 zero-unsafe Rust-vs-Lean differential vectors (0 mismatches), 12/12 failing neg controls, and a 1.6086% project-owned Tier-1 TCB (0 unpatched live vulnerabilities).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `69` axiom-pinned theorems (`69` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/pingora-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/pingora-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_pingora.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert), [`caddy-codecert`](https://github.com/inSeas0n/caddy-codecert), [`libp2p-codecert`](https://github.com/inSeas0n/libp2p-codecert)

<details>
<summary>BibTeX (pingora-codecert v1.0.0)</summary>

```bibtex
@software{endres2026pingoracodecert,
  author       = {Jordan D. Endres},
  title        = {PingoraCodeCert: Real-Code Formal Verification \\& Bug-Injection Disproof Suite for cloudflare/pingora v0.9.1},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25470156},
  url          = {https://doi.org/10.5281/zenodo.25470156}
}
```

</details>

### [iroh-codecert](https://github.com/inSeas0n/iroh-codecert) (`v1.0.0` · `2026-12-20` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25470159`](https://doi.org/10.5281/zenodo.25470159) · **Concept DOI:** [`10.5281/zenodo.25470158`](https://doi.org/10.5281/zenodo.25470158) · **Licenses:** `MIT` · **Showcase:** [/systems#iroh-codecert](https://jordanendres.com/systems#iroh-codecert)

Pure-Init Lean 4.37.0 real-code formal verification and 10/10 GHSA BugInjection disproof suite targeting deployed n0-computer/iroh (v1.7.0 across iroh-base, iroh-relay, and iroh). Vendors bit-exact ConstellationCoreSingle.lean to formalize 10 P2P QUIC relay security invariants across 201 public / 215 positive theorems (89 curated Challenge.lean pins passing 5/5 Palomar kernels), paired with 10/10 2026 GHSA BugInjection disproofs (H1–H10, 10/10 PASS_BUG_CAUGHT in isolated TempDir Rust runs), 133/133 zero-unsafe live Rust-vs-Lean golden vectors (tls-ring-ml-kem), 8/8 failing neg controls, and a 0.8920% project-owned Tier-1 TCB (0 unpatched live vulnerabilities).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `89` axiom-pinned theorems (`69` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/iroh-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/iroh-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_iroh.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`libp2p-codecert`](https://github.com/inSeas0n/libp2p-codecert), [`pingora-codecert`](https://github.com/inSeas0n/pingora-codecert), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert)

<details>
<summary>BibTeX (iroh-codecert v1.0.0)</summary>

```bibtex
@software{endres2026irohcodecert,
  author       = {Jordan D. Endres},
  title        = {IrohCodeCert: Real-Code Formal Verification \\& 10/10 GHSA Bug-Injection Disproof Suite for n0-computer/iroh v1.7.0},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25470159},
  url          = {https://doi.org/10.5281/zenodo.25470159}
}
```

</details>

### [caddy-codecert](https://github.com/inSeas0n/caddy-codecert) (`v1.0.0` · `2026-12-20` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25470163`](https://doi.org/10.5281/zenodo.25470163) · **Concept DOI:** [`10.5281/zenodo.25470162`](https://doi.org/10.5281/zenodo.25470162) · **Licenses:** `MIT` · **Showcase:** [/systems#caddy-codecert](https://jordanendres.com/systems#caddy-codecert)

First Go-native T2 Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound, axioms <= {propext}) real-code formal verification and BugInjection disproof suite targeting deployed caddyserver/caddy (v2.11.9, CGO_ENABLED=0). Vendors bit-exact ConstellationCoreSingle.lean to formalize 10 HTTP/FastCGI/mTLS security invariants across 221 public / 244 positive theorems (66 curated Challenge.lean pins passing 5/5 Palomar kernels), paired with 10/10 2026 advisory BugInjection disproofs (C1–C10: all 8 HIGH + 2 MEDIUM CVEs, 10/10 PASS_BUG_CAUGHT in isolated TempDir Go runs), 128/128 live pure-Go differential golden vectors (r = 1.0000), 9/9 failing neg controls, and a 0.9432% project-owned Tier-1 TCB (0 unpatched live vulnerabilities).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `66` axiom-pinned theorems (`66` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/caddy-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/caddy-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_caddy_codecert.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`pingora-codecert`](https://github.com/inSeas0n/pingora-codecert), [`nats-codecert`](https://github.com/inSeas0n/nats-codecert), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert)

<details>
<summary>BibTeX (caddy-codecert v1.0.0)</summary>

```bibtex
@software{endres2026caddycodecert,
  author       = {Jordan D. Endres},
  title        = {CaddyCodeCert: First Go-Native T2 Real-Code Formal Verification \\& 10/10 Bug-Injection Suite for caddyserver/caddy v2.11.9},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25470163},
  url          = {https://doi.org/10.5281/zenodo.25470163}
}
```

</details>

### [nats-codecert](https://github.com/inSeas0n/nats-codecert) (`v1.0.0` · `2026-12-20` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25470167`](https://doi.org/10.5281/zenodo.25470167) · **Concept DOI:** [`10.5281/zenodo.25470166`](https://doi.org/10.5281/zenodo.25470166) · **Licenses:** `MIT` · **Showcase:** [/systems#nats-codecert](https://jordanendres.com/systems#nats-codecert)

Go-native Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound, axioms <= {propext}) real-code formal verification and 12/12 advisory BugInjection suite targeting deployed nats-io/nats-server (v2.15.4, CGO_ENABLED=0) across OCSP/TLS listener isolation, multi-tenant authorization callout, JetStream/Leafnode isolation, and non-pooled cluster routing. Vendors bit-exact ConstellationCoreSingle.lean across 170 public / 192 positive theorems (25 curated Challenge.lean pins passing 5/5 Palomar kernels), paired with 12/12 2026 advisory disproofs (N01–N12: 3/3 CVSS 9.1 CRITICAL + 9 HIGH, 12/12 PASS_BUG_CAUGHT in isolated TempDir Go runs), 144/144 live Go golden vectors (r = 1.0000), 12/12 failing neg controls, and a 0.9411% project-owned Tier-1 TCB (0 unpatched live vulnerabilities).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `25` axiom-pinned theorems (`25` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/nats-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/nats-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_nats.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`caddy-codecert`](https://github.com/inSeas0n/caddy-codecert), [`iroh-codecert`](https://github.com/inSeas0n/iroh-codecert), [`pingora-codecert`](https://github.com/inSeas0n/pingora-codecert)

<details>
<summary>BibTeX (nats-codecert v1.0.0)</summary>

```bibtex
@software{endres2026natscodecert,
  author       = {Jordan D. Endres},
  title        = {NatsCodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of nats-io/nats-server v2.15.4},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25470167},
  url          = {https://doi.org/10.5281/zenodo.25470167}
}
```

</details>

### [valkey-codecert](https://github.com/inSeas0n/valkey-codecert) (`v1.0.0` · `2026-12-21` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25482274`](https://doi.org/10.5281/zenodo.25482274) · **Concept DOI:** [`10.5281/zenodo.25482273`](https://doi.org/10.5281/zenodo.25482273) · **Licenses:** `MIT` · **Showcase:** [/systems#valkey-codecert](https://jordanendres.com/systems#valkey-codecert)

First C11 T2 Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound, axioms <= {propext}) real-code formal verification and 12/12 CVE BugInjection suite targeting deployed valkey-io/valkey (9.2.2, BSD-3-Clause) across memory-bounds, protocol-firewall, lifetime/UAF, and cluster-bus security invariants. Vendors bit-exact ConstellationCoreSingle.lean across 183 public theorems (61 curated Challenge.lean pins passing 5/5 Palomar kernels), paired with 12/12 2025–2026 CVE disproofs (V01–V12, 12/12 PASS_BUG_CAUGHT in isolated TempDir C11+ASan/UBSan runs), 144/144 live Valkey golden vectors (r = 1.0000), 12/12 failing neg controls, and a 1.0633% project-owned Tier-1 TCB (0 unpatched live defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `61` axiom-pinned theorems (`61` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/valkey-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/valkey-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_valkey.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`caddy-codecert`](https://github.com/inSeas0n/caddy-codecert), [`nats-codecert`](https://github.com/inSeas0n/nats-codecert), [`traefik-codecert`](https://github.com/inSeas0n/traefik-codecert)

<details>
<summary>BibTeX (valkey-codecert v1.0.0)</summary>

```bibtex
@software{endres2026valkeycodecert,
  author       = {Jordan D. Endres},
  title        = {ValkeyCodeCert: First C11 T2 Real-Code Formal Verification \\& 12/12 Bug-Injection Suite for valkey-io/valkey 9.2.2},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25482274},
  url          = {https://doi.org/10.5281/zenodo.25482274}
}
```

</details>

### [traefik-codecert](https://github.com/inSeas0n/traefik-codecert) (`v1.0.0` · `2026-12-21` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25482585`](https://doi.org/10.5281/zenodo.25482585) · **Concept DOI:** [`10.5281/zenodo.25482584`](https://doi.org/10.5281/zenodo.25482584) · **Licenses:** `MIT` · **Showcase:** [/systems#traefik-codecert](https://jordanendres.com/systems#traefik-codecert)

Go-native Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound, axioms <= {propext}) real-code formal verification and 12/12 advisory BugInjection suite targeting deployed traefik/traefik (v3.8.3, CGO_ENABLED=0) across TLS/mTLS isolation, HTTP trailer and Ingress-NGINX header firewalls, NTLM/Negotiate connection-pool isolation, and Compress/WASM os.Root/Kubernetes bounds. Vendors bit-exact ConstellationCoreSingle.lean across 181 public theorems (25 curated Challenge.lean pins passing 5/5 Palomar kernels), paired with 12/12 2026 advisory disproofs (T01–T12: 11 HIGH + 1 MEDIUM, 12/12 PASS_BUG_CAUGHT in isolated TempDir Go runs), 144/144 live white-box + 72/72 black-box Go golden vectors (r = 1.0000), 12/12 failing neg controls, and a 0.9183% project-owned Tier-1 TCB (0 unpatched live defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `25` axiom-pinned theorems (`25` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/traefik-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/traefik-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_traefik.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`caddy-codecert`](https://github.com/inSeas0n/caddy-codecert), [`nats-codecert`](https://github.com/inSeas0n/nats-codecert), [`pingora-codecert`](https://github.com/inSeas0n/pingora-codecert)

<details>
<summary>BibTeX (traefik-codecert v1.0.0)</summary>

```bibtex
@software{endres2026traefikcodecert,
  author       = {Jordan D. Endres},
  title        = {TraefikCodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of traefik/traefik v3.8.3},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25482585},
  url          = {https://doi.org/10.5281/zenodo.25482585}
}
```

</details>

### [urllib3-codecert](https://github.com/inSeas0n/urllib3-codecert) (`v1.0.0` · `2026-12-21` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25482278`](https://doi.org/10.5281/zenodo.25482278) · **Concept DOI:** [`10.5281/zenodo.25482277`](https://doi.org/10.5281/zenodo.25482277) · **Licenses:** `MIT` · **Showcase:** [/systems#urllib3-codecert](https://jordanendres.com/systems#urllib3-codecert)

First Python T2 Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound, axioms <= {propext}) real-code formal verification and 12/12 CVE BugInjection suite targeting deployed urllib3/urllib3 (2.8.1, MIT) across redirect/proxy header isolation, decompression-bomb bounds, RFC 9112 chunked framing and encoding-chain termination, and HTTPS proxy TLS isolation. Vendors bit-exact ConstellationCoreSingle.lean across 136 public theorems (13 curated Challenge.lean pins passing 5/5 Palomar kernels), paired with 12/12 2025–2026 CVE disproofs (U01–U12: 10 HIGH + 2 MEDIUM, 12/12 PASS_BUG_CAUGHT in isolated TempDir CPython 3.14 runs), 144/144 offline CPython golden vectors (r = 1.0), 12/12 failing neg controls, and a 1.75% project-owned Tier-1 TCB (0 unpatched core defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `13` axiom-pinned theorems (`13` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/urllib3-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/urllib3-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_urllib3_codecert.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`valkey-codecert`](https://github.com/inSeas0n/valkey-codecert), [`traefik-codecert`](https://github.com/inSeas0n/traefik-codecert), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert)

<details>
<summary>BibTeX (urllib3-codecert v1.0.0)</summary>

```bibtex
@software{endres2026urllib3codecert,
  author       = {Jordan D. Endres},
  title        = {Urllib3CodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of urllib3 2.8.1 HTTP Transport Invariants},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25482278},
  url          = {https://doi.org/10.5281/zenodo.25482278}
}
```

</details>

### [argocd-codecert](https://github.com/inSeas0n/argocd-codecert) (`v1.0.0` · `2026-12-21` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25489168`](https://doi.org/10.5281/zenodo.25489168) · **Concept DOI:** [`10.5281/zenodo.25489167`](https://doi.org/10.5281/zenodo.25489167) · **Licenses:** `MIT` · **Showcase:** [/systems#argocd-codecert](https://jordanendres.com/systems#argocd-codecert)

Go-native Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound, axioms <= {propext}) real-code formal verification and 12/12 advisory BugInjection suite targeting deployed argoproj/argo-cd (v3.6.7, Apache-2.0, CGO_ENABLED=0) across Git/Jsonnet/SSH proxy confinement, tar/Helm release validation, multi-tenant AppProject/Repository/ApplicationSet RBAC, and extension headers, SVG badge escaping, and 256-stripe login rate limiting. First production consumer of ConstellationCoreSingle.lean v1.1.0 across 214 public theorems (112 project + 102 canon; 26 curated Challenge.lean pins passing 5/5 Palomar kernels), paired with 12/12 2026 advisory disproofs (A1–A12: 3 CRITICAL 9.9, 8 HIGH, 1 MEDIUM; 12/12 PASS_BUG_CAUGHT in isolated TempDir Go runs), 2,112/2,112 live white-box + 1,433/1,433 black-box Go golden vectors (r = 1.0), 12/12 failing neg controls, and a 0.6246% project-owned Tier-1 TCB (0 unpatched defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `26` axiom-pinned theorems (`26` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/argocd-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/argocd-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/test_argocd.py -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`traefik-codecert`](https://github.com/inSeas0n/traefik-codecert), [`caddy-codecert`](https://github.com/inSeas0n/caddy-codecert), [`nats-codecert`](https://github.com/inSeas0n/nats-codecert)

<details>
<summary>BibTeX (argocd-codecert v1.0.0)</summary>

```bibtex
@software{endres2026argocdcodecert,
  author       = {Jordan D. Endres},
  title        = {ArgoCDCodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of argoproj/argo-cd v3.6.7},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25489168},
  url          = {https://doi.org/10.5281/zenodo.25489168}
}
```

</details>

### [CounterexampleEngine](https://github.com/inSeas0n/CounterexampleEngine) (`v2.1.0` · `2026-12-31` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25824983`](https://doi.org/10.5281/zenodo.25824983) · **Concept DOI:** [`10.5281/zenodo.25492832`](https://doi.org/10.5281/zenodo.25492832) · **Licenses:** `MIT` · **Showcase:** [/systems#counterexample-engine](https://jordanendres.com/systems#counterexample-engine)

Silicon-accelerated counterexample discovery and Pure-Init Lean 4.37.0 disproof certification engine. v2.1.0 completes the unbroken d = 3..9 machine-certified Grothendieck constant record tower (QIT-04: K_G(3) >= 1.437226923371 / v_W^(3) <= 0.695784350, K_G(4) >= 1.486089529687, K_G(5) >= 1.497696750267 / v_W^(5) <= 0.667691908 with exact global beta_exact = 129,704 via dual int16/int32 RTX sm_89 NVRTC Shifted 2-Way Gray-Code Split BnB, and K_G(6..9) >= 1.501075710016 > 3/2 / v_W^(6) <= 0.666188916 < 2/3) backed by 140/55-digit outward Decimal witnesses and 238 core + 8 NonVacuity = 246 Pure-Init Lean 4.37.0 theorems across 7 modules with 41 Palomar 5/5 Challenge pins, 16/16 failing negative controls, and 20 golden vectors.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `37` axiom-pinned theorems (`25` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/CounterexampleEngine/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/CounterexampleEngine/blob/main/comparator.json)
- **Primary Verification:** `pytest -q`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog)

<details>
<summary>BibTeX (CounterexampleEngine v2.1.0)</summary>

```bibtex
@software{endres2026counterexampleengine,
  author       = {Jordan D. Endres},
  title        = {CounterexampleEngine: Silicon-Accelerated Counterexample Discovery and Pure-Init Lean 4.37.0 Disproof Certification},
  year         = {2026},
  month        = dec,
  version      = {2.1.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25824983},
  url          = {https://doi.org/10.5281/zenodo.25824983}
}
```

</details>

### [coredns-codecert](https://github.com/inSeas0n/coredns-codecert) (`v1.0.0` · `2026-12-21` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25501891`](https://doi.org/10.5281/zenodo.25501891) · **Concept DOI:** [`10.5281/zenodo.25501890`](https://doi.org/10.5281/zenodo.25501890) · **Licenses:** `MIT` · **Showcase:** [/systems#coredns-codecert](https://jordanendres.com/systems#coredns-codecert)

Go-native Pure-Init Lean 4.37.0 real-code formal verification and 12/12 historical HIGH CVE BugInjection suite targeting deployed CNCF Graduated coredns/coredns v1.15.0 (CGO_ENABLED=0) across DNS transport/DoH/gRPC/DoQ framing, TSIG verification, transfer ACL/cache/etcd TTL guards, and proxyproto/QUIC DoS caps. Ships 177 public Lean 4.37.0 theorems (75 literally zero-axiom project theorems + 102 vendored ConstellationCore v1.1.0 canon; 40 zero-axiom Challenge.lean pins passing 5/5 Palomar kernels), 12/12 isolated TempDir Go CVE-reintroduction PASS_BUG_CAUGHT catches, 144/144 live Pure-Go golden vectors (r = 1.0), 10/10 failing neg controls, and a 0.57% project-owned Tier-1 TCB (0 unpatched defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `40` axiom-pinned theorems (`40` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/coredns-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/coredns-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest -q`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`hickory-codecert`](https://github.com/inSeas0n/hickory-codecert), [`argocd-codecert`](https://github.com/inSeas0n/argocd-codecert), [`traefik-codecert`](https://github.com/inSeas0n/traefik-codecert)

<details>
<summary>BibTeX (coredns-codecert v1.0.0)</summary>

```bibtex
@software{endres2026corednscodecert,
  author       = {Jordan D. Endres},
  title        = {CoreDNSCodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of CoreDNS v1.15.0},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25501891},
  url          = {https://doi.org/10.5281/zenodo.25501891}
}
```

</details>

### [aiohttp-codecert](https://github.com/inSeas0n/aiohttp-codecert) (`v1.0.0` · `2026-12-21` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25501956`](https://doi.org/10.5281/zenodo.25501956) · **Concept DOI:** [`10.5281/zenodo.25501955`](https://doi.org/10.5281/zenodo.25501955) · **Licenses:** `MIT` · **Showcase:** [/systems#aiohttp-codecert](https://jordanendres.com/systems#aiohttp-codecert)

Async Python T2 Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound, axioms <= {propext}) real-code formal verification and 12/12 CVE BugInjection suite targeting deployed pure-Python aio-libs/aiohttp v3.14.5 (AIOHTTP_NO_EXTENSIONS=1) across WebSocket queue overhead/oversize/RSV1 framing, HTTP/1 tail replay & pipelining backpressure, DeflateBuffer/base64/StreamReader bounds, and multipart max-size, python -O ValueError guards, and restricted CookieJar unpickling. Adopts ConstellationCore v1.1.0 across 139 public Lean theorems (37 project + 102 canon; 25 Palomar 5/5 pins), 12/12 isolated TempDir CPython 3.14 CVE-reintroduction checks, 144/144 offline golden vectors (r = 1.0), 12/12 failing neg controls, and a 1.98% project-owned Tier-1 TCB (0 unpatched core defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `25` axiom-pinned theorems (`25` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/aiohttp-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/aiohttp-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest -q`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`urllib3-codecert`](https://github.com/inSeas0n/urllib3-codecert), [`pingora-codecert`](https://github.com/inSeas0n/pingora-codecert), [`traefik-codecert`](https://github.com/inSeas0n/traefik-codecert)

<details>
<summary>BibTeX (aiohttp-codecert v1.0.0)</summary>

```bibtex
@software{endres2026aiohttpcodecert,
  author       = {Jordan D. Endres},
  title        = {AiohttpCodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of aiohttp v3.14.5 Async HTTP \\& WebSocket Invariants},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25501956},
  url          = {https://doi.org/10.5281/zenodo.25501956}
}
```

</details>

### [etcd-codecert](https://github.com/inSeas0n/etcd-codecert) (`v1.0.0` · `2026-12-23` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25631977`](https://doi.org/10.5281/zenodo.25631977) · **Concept DOI:** [`10.5281/zenodo.25631976`](https://doi.org/10.5281/zenodo.25631976) · **Licenses:** `MIT` · **Showcase:** [/systems#etcd-codecert](https://jordanendres.com/systems#etcd-codecert)

Go-native Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 12/12 advisory/mutant BugInjection suite targeting CNCF Graduated etcd-io/etcd v3.7.5 (CGO_ENABLED=0) across RBAC watch/auth/lease boundaries, MVCC compaction safety, TLS/gRPC transport, WAL decoding, and live go.etcd.io/raft/v3 v3.7.0 consensus laws. First consumer of ConstellationCore v1.4.0 Pillar 9 Consensus across 87 owned public theorems (83 zero-axiom; 324 repo-wide; 5/5 Palomar kernels), paired with 12/12 isolated TempDir Go CVE-reintroduction PASS_BUG_CAUGHT catches, 156/156 live Pure-Go golden vectors (r = 1.0), 10/10 failing neg controls, and a 0.6832% project-owned Tier-1 TCB (0 unpatched defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `45` axiom-pinned theorems (`45` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/etcd-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/etcd-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-project --with pytest --with pyyaml pytest tests/ -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`containerd-codecert`](https://github.com/inSeas0n/containerd-codecert), [`coredns-codecert`](https://github.com/inSeas0n/coredns-codecert), [`argocd-codecert`](https://github.com/inSeas0n/argocd-codecert)

<details>
<summary>BibTeX (etcd-codecert v1.0.0)</summary>

```bibtex
@software{endres2026etcdcodecert,
  author       = {Jordan D. Endres},
  title        = {EtcdCodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of etcd v3.7.5},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25631977},
  url          = {https://doi.org/10.5281/zenodo.25631977}
}
```

</details>

### [openssh-codecert](https://github.com/inSeas0n/openssh-codecert) (`v1.0.0` · `2026-12-23` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25631989`](https://doi.org/10.5281/zenodo.25631989) · **Concept DOI:** [`10.5281/zenodo.25631988`](https://doi.org/10.5281/zenodo.25631988) · **Licenses:** `MIT` · **Showcase:** [/systems#openssh-codecert](https://jordanendres.com/systems#openssh-codecert)

C11 Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 12/12 CVE BugInjection disproof suite targeting openssh/openssh-portable V_10_6_P2 (OpenSSH_10.6p2) across Terrapin strict KEX, pre-auth ping-pong, auth-options/servconf/tun restriction enforcement, hostkey verification, urldecode NUL & ruser injection, certificate authority checks, and locked ssh-agent extensions. Consumes ConstellationCore v1.4.0 across 136 owned public theorems (132 zero-axiom; 329 public total; 5/5 Palomar kernels), paired with 12/12 isolated TempDir C11 ASan+UBSan CVE-reintroduction PASS_BUG_CAUGHT catches, 110/110 live libssh.a golden vectors (r = 1.0), 12/12 failing neg controls, and a 1.6099% project-owned Tier-1 TCB (0 unpatched defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `38` axiom-pinned theorems (`38` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/openssh-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/openssh-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`valkey-codecert`](https://github.com/inSeas0n/valkey-codecert), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert), [`etcd-codecert`](https://github.com/inSeas0n/etcd-codecert)

<details>
<summary>BibTeX (openssh-codecert v1.0.0)</summary>

```bibtex
@software{endres2026opensshcodecert,
  author       = {Jordan D. Endres},
  title        = {OpenSSHCodeCert: Pure-Init Lean 4.37.0 \\& C11 ASan/UBSan Real-Code Formal Verification Suite for openssh/openssh-portable (V\\_10\\_6\\_P2)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25631989},
  url          = {https://doi.org/10.5281/zenodo.25631989}
}
```

</details>

### [containerd-codecert](https://github.com/inSeas0n/containerd-codecert) (`v1.0.0` · `2026-12-23` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25631987`](https://doi.org/10.5281/zenodo.25631987) · **Concept DOI:** [`10.5281/zenodo.25631986`](https://doi.org/10.5281/zenodo.25631986) · **Licenses:** `MIT` · **Showcase:** [/systems#containerd-codecert](https://jordanendres.com/systems#containerd-codecert)

Go-native Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 13/13 advisory/mutant BugInjection suite targeting CNCF Graduated containerd/containerd v2.4.4 (CGO_ENABLED=0) across image walk reference caps, label/header/content-copy bounds, tar whiteout/unpacker isolation, OCI UID/GID & user-file limits, reserved label firewalls, and GC lease liveness. Consumes ConstellationCore v1.4.0 across 113 owned public theorems (104 zero-axiom; 352 repo-wide; 5/5 Palomar kernels), paired with 13/13 isolated TempDir Go CVE-reintroduction PASS_BUG_CAUGHT catches, 176/176 live Pure-Go golden vectors (r = 1.0), 10/10 failing neg controls, and a 0.7171% project-owned Tier-1 TCB (0 unpatched defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `59` axiom-pinned theorems (`59` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/containerd-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/containerd-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 uv run --no-project --with pytest --with pyyaml pytest tests/ -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`etcd-codecert`](https://github.com/inSeas0n/etcd-codecert), [`coredns-codecert`](https://github.com/inSeas0n/coredns-codecert), [`argocd-codecert`](https://github.com/inSeas0n/argocd-codecert)

<details>
<summary>BibTeX (containerd-codecert v1.0.0)</summary>

```bibtex
@software{endres2026containerdcodecert,
  author       = {Jordan D. Endres},
  title        = {ContainerdCodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of containerd v2.4.4},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25631987},
  url          = {https://doi.org/10.5281/zenodo.25631987}
}
```

</details>

### [vite-codecert](https://github.com/inSeas0n/vite-codecert) (`v1.0.0` · `2026-12-21` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25552910`](https://doi.org/10.5281/zenodo.25552910) · **Concept DOI:** [`10.5281/zenodo.25552909`](https://doi.org/10.5281/zenodo.25552909) · **Licenses:** `MIT` · **Showcase:** [/systems#vite-codecert](https://jordanendres.com/systems#vite-codecert)

First TypeScript T2 Pure-Init Lean 4.37.0 real-code formal verification and 12/12 CVE BugInjection suite targeting vitejs/vite v8.4.5 across dev-server filesystem confinement, WebSocket/HTTP origin firewalls, and raw-query bypass prevention. Ships 195 public Lean 4.37.0 theorems (25 zero-axiom Challenge.lean pins passing 5/5 Palomar kernels), 12/12 isolated TempDir CVE-reintroduction catches, and 144/144 live Node 26 + esbuild golden parity vectors (r = 1.0; CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `25` axiom-pinned theorems (`25` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/vite-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/vite-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/ -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`urllib3-codecert`](https://github.com/inSeas0n/urllib3-codecert), [`aiohttp-codecert`](https://github.com/inSeas0n/aiohttp-codecert), [`traefik-codecert`](https://github.com/inSeas0n/traefik-codecert)

<details>
<summary>BibTeX (vite-codecert v1.0.0)</summary>

```bibtex
@software{endres2026vitecodecert,
  author       = {Jordan D. Endres},
  title        = {ViteCodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of Vite v8.4.5 TypeScript Dev-Server Security Invariants},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25552910},
  url          = {https://doi.org/10.5281/zenodo.25552910}
}
```

</details>

### [curl-codecert](https://github.com/inSeas0n/curl-codecert) (`v1.0.0` · `2026-12-22` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25552916`](https://doi.org/10.5281/zenodo.25552916) · **Concept DOI:** [`10.5281/zenodo.25552915`](https://doi.org/10.5281/zenodo.25552915) · **Licenses:** `MIT` · **Showcase:** [/systems#curl-codecert](https://jordanendres.com/systems#curl-codecert)

C11 Pure-Init Lean 4.37.0 real-code formal verification and 12/12 CVE BugInjection suite targeting curl/curl (curl-8_24_0) across URL/redirect credential isolation, cookie/HSTS/proxy boundaries, and wire framing bounds. Ships 211 public Lean 4.37.0 theorems (36 Palomar Challenge pins passing 5/5 kernels), 12/12 isolated TempDir C11 ASan+UBSan CVE-reintroduction catches, and 144/144 live libcurl golden parity vectors (r = 1.0; CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `36` axiom-pinned theorems (`36` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/curl-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/curl-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/ -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`valkey-codecert`](https://github.com/inSeas0n/valkey-codecert), [`openssl-codecert`](https://github.com/inSeas0n/openssl-codecert), [`urllib3-codecert`](https://github.com/inSeas0n/urllib3-codecert)

<details>
<summary>BibTeX (curl-codecert v1.0.0)</summary>

```bibtex
@software{endres2026curlcodecert,
  author       = {Jordan D. Endres},
  title        = {CurlCodeCert: Pure-Init Lean 4.37.0 \\& C11 ASan/UBSan Real-Code Formal Verification Suite for curl/curl (curl-8\\_24\\_0)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25552916},
  url          = {https://doi.org/10.5281/zenodo.25552916}
}
```

</details>

### [llama-cpp-codecert](https://github.com/inSeas0n/llama-cpp-codecert) (`v1.0.0` · `2026-12-22` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25552920`](https://doi.org/10.5281/zenodo.25552920) · **Concept DOI:** [`10.5281/zenodo.25552919`](https://doi.org/10.5281/zenodo.25552919) · **Licenses:** `MIT` · **Showcase:** [/systems#llama-cpp-codecert](https://jordanendres.com/systems#llama-cpp-codecert)

First C++20 Hexa-Lingual T2 Pure-Init Lean 4.37.0 real-code formal verification and 12/12 CVE BugInjection suite targeting ggml-org/llama.cpp (GGUF parser, tensor shape/bounds, tokenizer/vocabulary, and server endpoints). Ships 219 public Lean 4.37.0 theorems (39 Palomar Challenge pins passing 5/5 kernels), 12/12 isolated TempDir C++20 ASan+UBSan CVE-reintroduction catches, and 144/144 live parity vectors (r = 1.0; CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `39` axiom-pinned theorems (`39` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/llama-cpp-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/llama-cpp-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/ -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`SphereLUT`](https://github.com/inSeas0n/SphereLUT), [`curl-codecert`](https://github.com/inSeas0n/curl-codecert), [`sqlite-codecert`](https://github.com/inSeas0n/sqlite-codecert)

<details>
<summary>BibTeX (llama-cpp-codecert v1.0.0)</summary>

```bibtex
@software{endres2026llamacppcodecert,
  author       = {Jordan D. Endres},
  title        = {LlamaCppCodeCert: Pure-Init Lean 4.37.0 \\& C++20 ASan/UBSan Real-Code Formal Verification Suite for ggml-org/llama.cpp},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25552920},
  url          = {https://doi.org/10.5281/zenodo.25552920}
}
```

</details>

### [openssl-codecert](https://github.com/inSeas0n/openssl-codecert) (`v1.0.0` · `2026-12-22` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25552947`](https://doi.org/10.5281/zenodo.25552947) · **Concept DOI:** [`10.5281/zenodo.25552946`](https://doi.org/10.5281/zenodo.25552946) · **Licenses:** `MIT` · **Showcase:** [/systems#openssl-codecert](https://jordanendres.com/systems#openssl-codecert)

C11 Pure-Init Lean 4.37.0 real-code formal verification and 12/12 CVE BugInjection suite targeting openssl/openssl (openssl-4.1.1) across ASN.1/X.509 certificate verification, CMS/PKCS#7 parsing, and TLS 1.3 record/handshake bounds. Consumes ConstellationCore v1.2.0 across 103 owned / 233 combined public theorems (34 Palomar pins passing 5/5 kernels), 12/12 isolated TempDir C11 ASan+UBSan CVE-reintroduction catches, 166/166 live parity vectors (r = 1.0), and a 1.2202% project-owned Tier-1 TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `34` axiom-pinned theorems (`34` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/openssl-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/openssl-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/ -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert), [`openssh-codecert`](https://github.com/inSeas0n/openssh-codecert), [`curl-codecert`](https://github.com/inSeas0n/curl-codecert)

<details>
<summary>BibTeX (openssl-codecert v1.0.0)</summary>

```bibtex
@software{endres2026opensslcodecert,
  author       = {Jordan D. Endres},
  title        = {OpenSSLCodeCert: Pure-Init Lean 4.37.0 \\& C11 ASan/UBSan Real-Code Formal Verification Suite for openssl/openssl (openssl-4.1.1)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25552947},
  url          = {https://doi.org/10.5281/zenodo.25552947}
}
```

</details>

### [sqlite-codecert](https://github.com/inSeas0n/sqlite-codecert) (`v1.0.0` · `2026-12-22` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25552956`](https://doi.org/10.5281/zenodo.25552956) · **Concept DOI:** [`10.5281/zenodo.25552955`](https://doi.org/10.5281/zenodo.25552955) · **Licenses:** `MIT` · **Showcase:** [/systems#sqlite-codecert](https://jordanendres.com/systems#sqlite-codecert)

C11 Pure-Init Lean 4.37.0 (0 Classical.choice) real-code formal verification and 12/12 CVE BugInjection suite targeting sqlite/sqlite (post-version-3.55.0, b44d57ea) across B-tree page layout, varint/cell bounds, FTS/JSON/SQL parser limits, and memory alignment. First consumer of ConstellationCore v1.3.0 Pillar 8 MemLayout across 80 owned / 243 combined public theorems (39 Palomar pins passing 5/5 kernels), 12/12 isolated TempDir C11 ASan+UBSan CVE-reintroduction catches, 152/152 live libsqlite3.a vectors (r = 1.0), and a 1.1865% project-owned Tier-1 TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `39` axiom-pinned theorems (`39` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/sqlite-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/sqlite-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 pytest tests/ -v`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`sqlcert-frontier`](https://github.com/inSeas0n/sqlcert-frontier), [`valkey-codecert`](https://github.com/inSeas0n/valkey-codecert), [`curl-codecert`](https://github.com/inSeas0n/curl-codecert)

<details>
<summary>BibTeX (sqlite-codecert v1.0.0)</summary>

```bibtex
@software{endres2026sqlitecodecert,
  author       = {Jordan D. Endres},
  title        = {SQLiteCodeCert: Pure-Init Lean 4.37.0 \\& C11 ASan/UBSan Real-Code Formal Verification Suite for sqlite/sqlite (post-version-3.55.0)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25552956},
  url          = {https://doi.org/10.5281/zenodo.25552956}
}
```

</details>

### [russh-codecert](https://github.com/inSeas0n/russh-codecert) (`v1.0.1` · `2026-12-26` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25647563`](https://doi.org/10.5281/zenodo.25647563) · **Concept DOI:** [`10.5281/zenodo.25631992`](https://doi.org/10.5281/zenodo.25631992) · **Licenses:** `MIT` · **Showcase:** [/systems#russh-codecert](https://jordanendres.com/systems#russh-codecert)

Pure-Rust (#![forbid(unsafe_code)]) & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 12/12 historical CVE BugInjection suite targeting Eugeny/russh v0.67.1 (Apache-2.0) across agent confirm/lock/expiry isolation, CTR/CBC MAC negotiation, Pageant BE32 framing & MemoryMap bounds, hybrid ML-KEM/X25519 zero-point sanitization, channel-ID guards, zero max_packet_size stalls, and pty-req caps. Consumes ConstellationCore v1.5.0 across 7 pillars (WireJson, ByteSec, Protocol, CryptoPrim, MemLayout, CertComb, Consensus) with 153 owned public theorems (149 zero-axiom; 407 public total; 49 Palomar Challenge pins across 5/5 kernels), 12/12 isolated TempDir Rust CVE-reintroduction PASS_BUG_CAUGHT catches, 112/112 live russh golden vectors (r = 1.0), 12/12 failing neg controls, and a 1.3567% project-owned Tier-1 TCB (0 unpatched defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `49` axiom-pinned theorems (`49` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/russh-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/russh-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`openssh-codecert`](https://github.com/inSeas0n/openssh-codecert), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert), [`iroh-codecert`](https://github.com/inSeas0n/iroh-codecert)

<details>
<summary>BibTeX (russh-codecert v1.0.1)</summary>

```bibtex
@software{endres2026russhcodecert,
  author       = {Jordan D. Endres},
  title        = {RusshCodeCert: Pure-Init Lean 4.37.0 \\& Safe Rust Real-Code Formal Verification Suite for Eugeny/russh (v0.67.1)},
  year         = {2026},
  month        = dec,
  version      = {1.0.1},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647563},
  url          = {https://doi.org/10.5281/zenodo.25647563}
}
```

</details>

### [undici-codecert](https://github.com/inSeas0n/undici-codecert) (`v1.0.0` · `2026-12-24` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25631995`](https://doi.org/10.5281/zenodo.25631995) · **Concept DOI:** [`10.5281/zenodo.25631994`](https://doi.org/10.5281/zenodo.25631994) · **Licenses:** `MIT` · **Showcase:** [/systems#undici-codecert](https://jordanendres.com/systems#undici-codecert)

Zero-dependency Node.js (0 node_modules) & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 12/12 historical CVE BugInjection suite targeting OpenJS nodejs/undici v8.14.1 (MIT) across CRLF/CTL header smuggling, cross-origin redirect credential stripping, HTTP/2 frame & cache-control bounds, cookie/proxy isolation, and ReDoS parser hardening. Consumes ConstellationCore v1.5.0 across 6 pillars (ByteSec, CertComb, MemLayout, PairwiseWitness, Protocol, WireJson) with 145 owned public theorems (131 zero-axiom; 399 public total; 49 Palomar Challenge pins across 5/5 kernels), 12/12 isolated TempDir Node.js CVE-reintroduction PASS_BUG_CAUGHT catches, 144/144 live undici golden vectors (r = 1.0), 12/12 failing neg controls, and a 1.6407% project-owned Tier-1 TCB (0 unpatched defects).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `49` axiom-pinned theorems (`49` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/undici-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/undici-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`urllib3-codecert`](https://github.com/inSeas0n/urllib3-codecert), [`curl-codecert`](https://github.com/inSeas0n/curl-codecert), [`vite-codecert`](https://github.com/inSeas0n/vite-codecert)

<details>
<summary>BibTeX (undici-codecert v1.0.0)</summary>

```bibtex
@software{endres2026undicicodecert,
  author       = {Jordan D. Endres},
  title        = {UndiciCodeCert: Pure-Init Lean 4.37.0 \\& Zero-Dependency Node.js Real-Code Formal Verification Suite for nodejs/undici (v8.14.1)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25631995},
  url          = {https://doi.org/10.5281/zenodo.25631995}
}
```

</details>

### [hazardcert-frontier](https://github.com/inSeas0n/hazardcert-frontier) (`v1.0.0` · `2026-12-24` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25632000`](https://doi.org/10.5281/zenodo.25632000) · **Concept DOI:** [`10.5281/zenodo.25631999`](https://doi.org/10.5281/zenodo.25631999) · **Licenses:** `MIT` · **Showcase:** [/systems#hazardcert-frontier](https://jordanendres.com/systems#hazardcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) 5-pillar formal identifiability, distribution-free ageing, and repeated-run confounder certifier for within-task AI agent hazards (arXiv:2611.32415), consuming ConstellationCore v1.5.0 (RatQ, LinAlg, CertComb, WireJson; 43 refs) across 148 owned public theorems (93 domain + 55 RatQBridge; 402 public total; 48 Palomar Challenge pins across 5/5 kernels). Paired with 104/104 Lean-emitted exact Python fractions.Fraction golden vectors (552 scalar checks, r = 1.0, max_abs_drift = 0.0), two-step IRLS fractional-logit + 6-clause Appendix B Status Gate + cross-batch rho_ex / critical rho* diagnostics, 12/12 failing neg controls, and a 0.8156% project-owned Tier-1 TCB (56 / 6,866 LOC).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `48` axiom-pinned theorems (`48` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/hazardcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/hazardcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`statcert-frontier`](https://github.com/inSeas0n/statcert-frontier), [`fdrcert-frontier`](https://github.com/inSeas0n/fdrcert-frontier), [`probcert-frontier`](https://github.com/inSeas0n/probcert-frontier)

<details>
<summary>BibTeX (hazardcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026hazardcert,
  author       = {Jordan D. Endres},
  title        = {HazardCert: Pure-Init Lean 4.37.0 Certification \\& Repeated-Run Confounder Diagnostics for Within-Task AI Agent Hazards (arXiv:2611.32415)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25632000},
  url          = {https://doi.org/10.5281/zenodo.25632000}
}
```

</details>

### [actioncert-frontier](https://github.com/inSeas0n/actioncert-frontier) (`v1.0.1` · `2026-12-25` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25638097`](https://doi.org/10.5281/zenodo.25638097) · **Concept DOI:** [`10.5281/zenodo.25635929`](https://doi.org/10.5281/zenodo.25635929) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#actioncert-frontier](https://jordanendres.com/systems#actioncert-frontier)

Pure-Init Lean 4.37.0 (0 Mathlib, 0 Classical.choice, 0 Quot.sound) verification tower and zero-dependency Python reference evaluator for Reconfigurable Action Theories (arXiv:2611.12300), consuming ConstellationCore v1.5.0 across 4 pillars (CertComb, PairwiseWitness, Protocol, WireJson) with 127 public theorems, 37 Palomar 5/5 Challenge pins, 128/128 golden parity vectors (r = 1.0, 0.0 drift), 12/12 failing neg controls, and a 0.3847% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `39` axiom-pinned theorems (`39` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/actioncert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/actioncert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`hazardcert-frontier`](https://github.com/inSeas0n/hazardcert-frontier), [`probcert-frontier`](https://github.com/inSeas0n/probcert-frontier)

<details>
<summary>BibTeX (actioncert-frontier v1.0.1)</summary>

```bibtex
@software{endres2026actioncert,
  author       = {Jordan D. Endres},
  title        = {ActionCert: Pure-Init Lean 4.37.0 Verification of Reconfigurable Action Theories for Dynamically Composable Agent Harnesses (arXiv:2611.12300)},
  year         = {2026},
  month        = dec,
  version      = {1.0.1},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25638097},
  url          = {https://doi.org/10.5281/zenodo.25638097}
}
```

</details>

### [grpc-go-codecert](https://github.com/inSeas0n/grpc-go-codecert) (`v1.0.1` · `2026-12-25` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25638100`](https://doi.org/10.5281/zenodo.25638100) · **Concept DOI:** [`10.5281/zenodo.25635935`](https://doi.org/10.5281/zenodo.25635935) · **Licenses:** `MIT` · **Showcase:** [/systems#grpc-go-codecert](https://jordanendres.com/systems#grpc-go-codecert)

Go-native Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 8/8 BugInjection suite targeting grpc/grpc-go v1.86.0 across 6 historical CVEs/GHSAs (H01-H06) and 2 message/metadata boundary mutants (M01-M02). Consumes ConstellationCore v1.5.0 with 74 audited public theorems (71 zero-axiom + 3 propext-only; 43 Palomar 5/5 Challenge pins), 112/112 live Pure-Go (CGO_ENABLED=0) parity vectors (r = 1.0), 8/8 isolated TempDir CVE-reintroduction catches, 10/10 failing neg controls, and a 0.5533% project-owned Tier-1 Dual-TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `43` axiom-pinned theorems (`43` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/grpc-go-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/grpc-go-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`etcd-codecert`](https://github.com/inSeas0n/etcd-codecert), [`containerd-codecert`](https://github.com/inSeas0n/containerd-codecert), [`traefik-codecert`](https://github.com/inSeas0n/traefik-codecert)

<details>
<summary>BibTeX (grpc-go-codecert v1.0.1)</summary>

```bibtex
@software{endres2026grpcgocodecert,
  author       = {Jordan D. Endres},
  title        = {GrpcGoCodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of grpc-go v1.86.0},
  year         = {2026},
  month        = dec,
  version      = {1.0.1},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25638100},
  url          = {https://doi.org/10.5281/zenodo.25638100}
}
```

</details>

### [pyca-crypto-codecert](https://github.com/inSeas0n/pyca-crypto-codecert) (`v1.0.1` · `2026-12-26` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25647551`](https://doi.org/10.5281/zenodo.25647551) · **Concept DOI:** [`10.5281/zenodo.25635939`](https://doi.org/10.5281/zenodo.25635939) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#pyca-crypto-codecert](https://jordanendres.com/systems#pyca-crypto-codecert)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) & Rust+Python real-code formal verification and 8/8 BugInjection suite targeting pyca/cryptography 51.0.1 across X.509 NameConstraints, X.509 path budgets, PKCS#7 Bleichenbacher uniform errors, and ECC subgroup/buffer bounds. Consumes ConstellationCore v1.5.0 with 73 audited public theorems (65 zero-axiom + 8 propext-only; 39 Palomar 5/5 Challenge pins), 176/176 live Rust+Python parity vectors (r = 1.0), 8/8 isolated TempDir CVE-reintroduction catches, 8/8 failing neg controls, and a 1.0410% project-owned Tier-1 Dual-TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `39` axiom-pinned theorems (`39` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/pyca-crypto-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/pyca-crypto-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`openssl-codecert`](https://github.com/inSeas0n/openssl-codecert), [`aiohttp-codecert`](https://github.com/inSeas0n/aiohttp-codecert), [`libcrux-codecert`](https://github.com/inSeas0n/libcrux-codecert)

<details>
<summary>BibTeX (pyca-crypto-codecert v1.0.1)</summary>

```bibtex
@software{endres2026pycacryptocodecert,
  author       = {Jordan D. Endres},
  title        = {PycaCryptoCodeCert: Pure-Init Lean 4.37.0 \\& Rust+Python Real-Code Formal Verification Suite for pyca/cryptography v51.0.1},
  year         = {2026},
  month        = dec,
  version      = {1.0.1},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647551},
  url          = {https://doi.org/10.5281/zenodo.25647551}
}
```

</details>

### [causalsynthcert-frontier](https://github.com/inSeas0n/causalsynthcert-frontier) (`v1.0.0` · `2026-12-25` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25635942`](https://doi.org/10.5281/zenodo.25635942) · **Concept DOI:** [`10.5281/zenodo.25635941`](https://doi.org/10.5281/zenodo.25635941) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#causalsynthcert-frontier](https://jordanendres.com/systems#causalsynthcert-frontier)

Pure-Init Lean 4.37.0 (0 Mathlib, 0 Classical.choice, 0 Quot.sound) 5-pillar certification tower, stdlib-only cross-fitted local-polynomial DiD-SC engine (Eqs. 6, 9-13), 4-class Monte Carlo red-team stress suite, and strictly read-only Channel-1 causal audit for doubly robust Difference-in-Differences with Synthetic Control (arXiv:2503.11375). Consumes ConstellationCore v1.5.0 (RatQ, LinAlg, WireJson) across 122 public theorems (57 Palomar 5/5 Challenge pins), 132/132 exact Python Fraction golden vectors (738 scalar checks, r = 1.0, 0.0 drift), 14/14 failing neg controls, and a 0.6316% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `57` axiom-pinned theorems (`57` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/causalsynthcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/causalsynthcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`hazardcert-frontier`](https://github.com/inSeas0n/hazardcert-frontier), [`statcert-frontier`](https://github.com/inSeas0n/statcert-frontier), [`fdrcert-frontier`](https://github.com/inSeas0n/fdrcert-frontier)

<details>
<summary>BibTeX (causalsynthcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026causalsynthcert,
  author       = {Jordan D. Endres},
  title        = {CausalSynthCert: Pure-Init Lean 4.37.0 Certification \\& Cross-Fitted Semiparametric Engine for Doubly Robust DiD-SC (arXiv:2503.11375)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25635942},
  url          = {https://doi.org/10.5281/zenodo.25635942}
}
```

</details>

### [latecert-frontier](https://github.com/inSeas0n/latecert-frontier) (`v1.0.0` · `2026-12-25` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25638110`](https://doi.org/10.5281/zenodo.25638110) · **Concept DOI:** [`10.5281/zenodo.25638109`](https://doi.org/10.5281/zenodo.25638109) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#latecert-frontier](https://jordanendres.com/systems#latecert-frontier)

Pure-Init Lean 4.37.0 (0 Mathlib, 0 Classical.choice, 0 Quot.sound) 5-pillar Kitagawa polyhedron, weak-IV linear null, bilinear Schur sufficient statistic, constrained LR/CI certification tower, and stdlib zero-Monte-Carlo 4-QP CLR inference engine for D'Haultfoeuille, Hazard & Ketz (arXiv:2611.21496v1). Consumes ConstellationCore v1.5.0 across 4 pillars (RatQ, LinAlg, CertComb, WireJson) with 108 project public theorems (54 Palomar 5/5 Challenge pins), 144/144 exact Fraction golden vectors (744 checks, r = 1.0, 0.0 drift), 8/8 failing neg controls, and a 0.8024% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `54` axiom-pinned theorems (`54` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/latecert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/latecert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`causalsynthcert-frontier`](https://github.com/inSeas0n/causalsynthcert-frontier), [`hazardcert-frontier`](https://github.com/inSeas0n/hazardcert-frontier), [`statcert-frontier`](https://github.com/inSeas0n/statcert-frontier)

<details>
<summary>BibTeX (latecert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026latecert,
  author       = {Jordan D. Endres},
  title        = {LateCert: Pure-Init Lean 4.37.0 Polyhedral LATE Restrictions \\& Weak-IV-Safe Zero-MC CLR Inference (arXiv:2611.21496)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25638110},
  url          = {https://doi.org/10.5281/zenodo.25638110}
}
```

</details>

### [cbffiltercert-frontier](https://github.com/inSeas0n/cbffiltercert-frontier) (`v1.0.0` · `2026-12-25` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25638119`](https://doi.org/10.5281/zenodo.25638119) · **Concept DOI:** [`10.5281/zenodo.25638118`](https://doi.org/10.5281/zenodo.25638118) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#cbffiltercert-frontier](https://jordanendres.com/systems#cbffiltercert-frontier)

Pure-Init Lean 4.37.0 (0 Mathlib, 0 Classical.choice, 0 Quot.sound) 5-pillar certification tower and zero-dependency Python exact-rational / outward-interval reference engine for finite-step input-constrained Control Barrier Function safety filters (arXiv:2611.21075v1). Consumes ConstellationCore v1.5.0 (RatQ, LinAlg, WireJson) across 166 project public theorems (36 Palomar 5/5 Challenge pins), 128/128 exact rational golden vectors (r = 1.0, 0.0 drift), 4/4 red-team classes, 8/8 failing neg controls, and a 0.4781% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `36` axiom-pinned theorems (`36` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/cbffiltercert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/cbffiltercert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`safebarrier-av`](https://github.com/inSeas0n/safebarrier-av), [`reltaylor-fp`](https://github.com/inSeas0n/reltaylor-fp), [`certflow-frontier`](https://github.com/inSeas0n/certflow-frontier)

<details>
<summary>BibTeX (cbffiltercert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026cbffiltercert,
  author       = {Jordan D. Endres},
  title        = {CbfFilterCert: Pure-Init Lean 4.37.0 Verification of Finite-Step Input-Constrained CBF Safety Filters (arXiv:2611.21075v1)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25638119},
  url          = {https://doi.org/10.5281/zenodo.25638119}
}
```

</details>

### [hyper-codecert](https://github.com/inSeas0n/hyper-codecert) (`v1.0.0` · `2026-12-25` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25638132`](https://doi.org/10.5281/zenodo.25638132) · **Concept DOI:** [`10.5281/zenodo.25638131`](https://doi.org/10.5281/zenodo.25638131) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#hyper-codecert](https://jordanendres.com/systems#hyper-codecert)

Safe Rust (#![forbid(unsafe_code)]) & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 12/12 historical CVE/GHSA BugInjection suite targeting hyperium/hyper v1.13.1, hyperium/h2 v0.4.21, and hyperium/http v1.6.0. Consumes ConstellationCore v1.5.0 across 6 pillars with 136 audited project public theorems (114 zero-axiom + 22 propext-only; 57 Palomar 5/5 Challenge pins), 156/156 live safe Rust parity vectors (r = 1.0), 12/12 isolated TempDir CVE-reintroduction catches, 12/12 failing neg controls, and a 1.2969% project-owned Tier-1 Dual-TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `57` axiom-pinned theorems (`57` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/hyper-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/hyper-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`pingora-codecert`](https://github.com/inSeas0n/pingora-codecert), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert), [`undici-codecert`](https://github.com/inSeas0n/undici-codecert), [`russh-codecert`](https://github.com/inSeas0n/russh-codecert)

<details>
<summary>BibTeX (hyper-codecert v1.0.0)</summary>

```bibtex
@software{endres2026hypercodecert,
  author       = {Jordan D. Endres},
  title        = {HyperCodeCert: Pure-Init Lean 4.37.0 \\& Safe Rust Real-Code Formal Verification Suite for hyperium/hyper (v1.13.1), h2 (v0.4.21), and http (v1.6.0)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25638132},
  url          = {https://doi.org/10.5281/zenodo.25638132}
}
```

</details>

### [quiche-codecert](https://github.com/inSeas0n/quiche-codecert) (`v1.0.0` · `2026-12-25` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25638771`](https://doi.org/10.5281/zenodo.25638771) · **Concept DOI:** [`10.5281/zenodo.25638770`](https://doi.org/10.5281/zenodo.25638770) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#quiche-codecert](https://jordanendres.com/systems#quiche-codecert)

Rust+C-FFI & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 8/8 historical CVE/mutant BugInjection suite targeting cloudflare/quiche 0.30.2 across RETIRE_CONNECTION_ID loops, PathEvent queues, HTTP/3 datagram buffers, QPACK field budgets, optimistic-ACK recovery, and C-FFI ConnectionIdIter lifetimes. Consumes ConstellationCore v1.5.0 across 5 pillars with 98 audited project public theorems (90 zero-axiom + 8 propext-only; 36 Palomar 5/5 Challenge pins), 160/160 live Rust+C-FFI parity vectors (r = 1.0), 8/8 isolated TempDir CVE-reintroduction catches, 8/8 failing neg controls, and a 0.9524% project-owned Tier-1 Dual-TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `36` axiom-pinned theorems (`36` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/quiche-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/quiche-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert), [`curl-codecert`](https://github.com/inSeas0n/curl-codecert), [`openssl-codecert`](https://github.com/inSeas0n/openssl-codecert), [`hyper-codecert`](https://github.com/inSeas0n/hyper-codecert)

<details>
<summary>BibTeX (quiche-codecert v1.0.0)</summary>

```bibtex
@software{endres2026quichecodecert,
  author       = {Jordan D. Endres},
  title        = {QuicheCodeCert: Pure-Init Lean 4.37.0 \\& Rust+C-FFI Real-Code Formal Verification Suite for cloudflare/quiche (0.30.2)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25638771},
  url          = {https://doi.org/10.5281/zenodo.25638771}
}
```

</details>

### [postgres-codecert](https://github.com/inSeas0n/postgres-codecert) (`v1.0.0` · `2026-12-25` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25640240`](https://doi.org/10.5281/zenodo.25640240) · **Concept DOI:** [`10.5281/zenodo.25640239`](https://doi.org/10.5281/zenodo.25640239) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#postgres-codecert](https://jordanendres.com/systems#postgres-codecert)

C11 ASan+UBSan & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 10/10 historical CVE/mutant BugInjection suite targeting postgres/postgres REL_19_0 across libpq memory/quoting, psql variable/meta-command safety, pg_dump SQL injection guards, Row-Level Security bypass prevention, and backend protocol invariants. Consumes ConstellationCore v1.5.0 across 6 pillars with 91 audited project public theorems (78 zero-axiom + 13 propext-only; 71 Palomar 5/5 Challenge pins), 160/160 live clang 18.1.3 ASan+UBSan C11 parity vectors (r = 1.0), 10/10 isolated TempDir CVE-reintroduction catches, 10/10 failing neg controls, and a 0.3774% project-owned Tier-1 Dual-TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `71` axiom-pinned theorems (`71` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/postgres-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/postgres-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`sqlite-codecert`](https://github.com/inSeas0n/sqlite-codecert), [`valkey-codecert`](https://github.com/inSeas0n/valkey-codecert), [`openssl-codecert`](https://github.com/inSeas0n/openssl-codecert), [`curl-codecert`](https://github.com/inSeas0n/curl-codecert)

<details>
<summary>BibTeX (postgres-codecert v1.0.0)</summary>

```bibtex
@software{endres2026postgrescodecert,
  author       = {Jordan D. Endres},
  title        = {PostgresCodeCert: Pure-Init Lean 4.37.0 \\& C11 ASan/UBSan Real-Code Formal Verification Suite for postgres/postgres (REL_19_0)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25640240},
  url          = {https://doi.org/10.5281/zenodo.25640240}
}
```

</details>

### [django-codecert](https://github.com/inSeas0n/django-codecert) (`v1.0.0` · `2026-12-25` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25641137`](https://doi.org/10.5281/zenodo.25641137) · **Concept DOI:** [`10.5281/zenodo.25641136`](https://doi.org/10.5281/zenodo.25641136) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#django-codecert](https://jordanendres.com/systems#django-codecert)

CPython 3.14 & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 10/10 historical CVE/mutant BugInjection suite targeting django/django@6.1.4 across ORM SQL injection guards, HTTP dot-segment cache poisoning, ModelFormSet editable-PK IDOR, HTML boundary XSS, quadratic header-parameter DoS, multipart base64 memory bounds, and mod_wsgi constant-work auth. Consumes ConstellationCore v1.6.0 across 7 pillars with 95 audited project public theorems (93 zero-axiom + 2 propext-only; 41 Palomar 5/5 Challenge pins), 160/160 live CPython 3.14 + Django 6.1.4 parity vectors (r = 1.0), 10/10 isolated TempDir CVE-reintroduction catches, 10/10 failing neg controls, and a 0.6775% project-owned Tier-1 Dual-TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `41` axiom-pinned theorems (`41` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/django-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/django-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --no-write`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`aiohttp-codecert`](https://github.com/inSeas0n/aiohttp-codecert), [`urllib3-codecert`](https://github.com/inSeas0n/urllib3-codecert), [`pyca-crypto-codecert`](https://github.com/inSeas0n/pyca-crypto-codecert), [`postgres-codecert`](https://github.com/inSeas0n/postgres-codecert)

<details>
<summary>BibTeX (django-codecert v1.0.0)</summary>

```bibtex
@software{endres2026djangocodecert,
  author       = {Jordan D. Endres},
  title        = {DjangoCodeCert: Pure-Init Lean 4.37.0 \\& CPython 3.14 Real-Code Formal Verification Suite for django/django v6.1.4},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25641137},
  url          = {https://doi.org/10.5281/zenodo.25641137}
}
```

</details>

### [eclosurecert-frontier](https://github.com/inSeas0n/eclosurecert-frontier) (`v1.0.0` · `2026-12-25` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25641149`](https://doi.org/10.5281/zenodo.25641149) · **Concept DOI:** [`10.5281/zenodo.25641148`](https://doi.org/10.5281/zenodo.25641148) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#eclosurecert-frontier](https://jordanendres.com/systems#eclosurecert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and stdlib-only Python exact-rational / outward-interval engine for Tian Bai and Aaditya Ramdas (arXiv:2610.35821), unifying generalized e-closure, leave-one-out recertified Conformal Risk Control (convex n/(n+1) contraction and nonconvex sweep), and closed-form randomized e-BH (RU-eBH and O(K) convex-minorant RC-eBH with LP-duality optimality). Consumes ConstellationCore v1.6.0 across 6 pillars with 198 audited project public theorems (42 Palomar 5/5 Challenge pins), 128/128 golden parity vectors (r = 1.0, 0.0 LP gap), 8/8 BugCert assumption-violation disproofs, 8/8 failing neg controls, 4/4 red-team suites (10k paired trials), dual read-only Channel-1 Connectome audits, and a 0.5412% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `42` axiom-pinned theorems (`42` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/eclosurecert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/eclosurecert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`conformalpidcert-frontier`](https://github.com/inSeas0n/conformalpidcert-frontier), [`latecert-frontier`](https://github.com/inSeas0n/latecert-frontier), [`causalsynthcert-frontier`](https://github.com/inSeas0n/causalsynthcert-frontier), [`hazardcert-frontier`](https://github.com/inSeas0n/hazardcert-frontier)

<details>
<summary>BibTeX (eclosurecert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026eclosurecert,
  author       = {Jordan D. Endres},
  title        = {EClosureCert: Pure-Init Lean 4.37.0 Verification of Generalized e-Closure, Recertified Conformal Risk Control \\& Randomized e-BH (arXiv:2610.35821)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25641149},
  url          = {https://doi.org/10.5281/zenodo.25641149}
}
```

</details>

### [conformalpidcert-frontier](https://github.com/inSeas0n/conformalpidcert-frontier) (`v1.0.0` · `2026-12-25` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25641189`](https://doi.org/10.5281/zenodo.25641189) · **Concept DOI:** [`10.5281/zenodo.25641188`](https://doi.org/10.5281/zenodo.25641188) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#conformalpidcert-frontier](https://jordanendres.com/systems#conformalpidcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and zero-dependency Python exact-rational / outward-interval reference engine for Anastasios N. Angelopoulos, Emmanuel J. Candes, and Ryan J. Tibshirani (NeurIPS 2023, arXiv:2307.16895), certifying Propositions 1-3, Theorem 1 scorecaster shift-invariance, constructive o(1) long-run coverage sublinearity, Gibbs-Candes ACI isomorphism, zero-float rational-pole saturating integrators, and online Conformal Risk Control. Consumes ConstellationCore v1.6.0 across 6 pillars with 170 audited project public theorems (54 Palomar 5/5 Challenge pins), 128/128 golden parity vectors (r = 1.0), 8/8 BugCert failure disproofs, 9/9 failing neg controls, 4/4 adversarial red-team classes, a read-only Channel-1 Connectome wave-drift audit, and a 0.5950% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `55` axiom-pinned theorems (`55` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/conformalpidcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/conformalpidcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`eclosurecert-frontier`](https://github.com/inSeas0n/eclosurecert-frontier), [`cbffiltercert-frontier`](https://github.com/inSeas0n/cbffiltercert-frontier), [`latecert-frontier`](https://github.com/inSeas0n/latecert-frontier), [`hazardcert-frontier`](https://github.com/inSeas0n/hazardcert-frontier)

<details>
<summary>BibTeX (conformalpidcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026conformalpidcert,
  author       = {Jordan D. Endres},
  title        = {ConformalPidCert: Pure-Init Lean 4.37.0 Verification of Conformal PID Control for Time Series Prediction (arXiv:2307.16895)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25641189},
  url          = {https://doi.org/10.5281/zenodo.25641189}
}
```

</details>

### [hono-codecert](https://github.com/inSeas0n/hono-codecert) (`v1.0.0` · `2026-12-25` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25642334`](https://doi.org/10.5281/zenodo.25642334) · **Concept DOI:** [`10.5281/zenodo.25642333`](https://doi.org/10.5281/zenodo.25642333) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#hono-codecert](https://jordanendres.com/systems#hono-codecert)

Native Node TypeScript & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 10/10 historical CVE/mutant BugInjection suite targeting honojs/hono@v5.0.5 across router boundary parsing, cross-router static path confinement, validator/BodyLimit bounds, and HTTP semantics/signed cookies/JSX safety. Consumes ConstellationCore v1.6.0 across 7 pillars with 103 audited project public theorems (94 zero-axiom + 9 propext-only; 52 Palomar 5/5 Challenge pins), 160/160 live origin-locked Node TS parity vectors across 64 bundled Hono source files (r = 1.0), 10/10 isolated TempDir CVE-reintroduction catches, 10/10 failing neg controls, and a 1.0637% project-owned Tier-1 Dual-TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `52` axiom-pinned theorems (`52` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/hono-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/hono-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`undici-codecert`](https://github.com/inSeas0n/undici-codecert), [`vite-codecert`](https://github.com/inSeas0n/vite-codecert), [`django-codecert`](https://github.com/inSeas0n/django-codecert), [`hyper-codecert`](https://github.com/inSeas0n/hyper-codecert)

<details>
<summary>BibTeX (hono-codecert v1.0.0)</summary>

```bibtex
@software{endres2026honocodecert,
  author       = {Jordan D. Endres},
  title        = {HonoCodeCert: Pure-Init Lean 4.37.0 \\& Native Node TypeScript Real-Code Formal Verification Suite for honojs/hono v5.0.5},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25642334},
  url          = {https://doi.org/10.5281/zenodo.25642334}
}
```

</details>

### [flatbuffers-codecert](https://github.com/inSeas0n/flatbuffers-codecert) (`v1.0.0` · `2026-12-25` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25642343`](https://doi.org/10.5281/zenodo.25642343) · **Concept DOI:** [`10.5281/zenodo.25642342`](https://doi.org/10.5281/zenodo.25642342) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#flatbuffers-codecert](https://jordanendres.com/systems#flatbuffers-codecert)

Header-only C++17 ASan+UBSan & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 10/10 historical bug/mutant BugInjection suite targeting google/flatbuffers@v26.12.11 across vtable bounds, uoffset wrap-around, verifier complexity ceilings, vector multiplication overflow, FlexBuffers key NUL/reuse-depth/FBT_STRING terminator guards, and root prefix builder bounds. Consumes ConstellationCore v1.7.0 across 7/13 pillars with 102 audited project public theorems (44 Palomar 5/5 Challenge pins), 200/200 live C++17 ASan+UBSan parity vectors (r = 1.0), 10/10 isolated TempDir CVE-reintroduction catches, 8/8 failing neg controls, and a 2.1470% project-owned Tier-1 Dual-TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `44` axiom-pinned theorems (`44` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/flatbuffers-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/flatbuffers-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`llama-cpp-codecert`](https://github.com/inSeas0n/llama-cpp-codecert), [`quiche-codecert`](https://github.com/inSeas0n/quiche-codecert), [`postgres-codecert`](https://github.com/inSeas0n/postgres-codecert), [`sqlite-codecert`](https://github.com/inSeas0n/sqlite-codecert)

<details>
<summary>BibTeX (flatbuffers-codecert v1.0.0)</summary>

```bibtex
@software{endres2026flatbufferscodecert,
  author       = {Jordan D. Endres},
  title        = {FlatBuffersCodeCert: Pure-Init Lean 4.37.0 \\& C++17 ASan+UBSan Real-Code Formal Verification Suite for google/flatbuffers v26.12.11},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25642343},
  url          = {https://doi.org/10.5281/zenodo.25642343}
}
```

</details>

### [ecoccert-frontier](https://github.com/inSeas0n/ecoccert-frontier) (`v1.0.0` · `2026-12-25` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25642358`](https://doi.org/10.5281/zenodo.25642358) · **Concept DOI:** [`10.5281/zenodo.25642357`](https://doi.org/10.5281/zenodo.25642357) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#ecoccert-frontier](https://jordanendres.com/systems#ecoccert-frontier)

First Frontier flagship consuming ConstellationCore v1.7.0 Pillar 13 RatInterval and zero-axiom RatQ.mkNorm across 7/13 shared pillars, certifying Shijie Liu, Tansu Alpcan, Christopher Leckie, and Sarah Erfani (arXiv:2612.21457) on certified robustness for Error-Correcting Output Codes (ECOC-HD Hamming radius, ECOC-SD soft-over-hard margin dominance, Hadamard-7/8 & BCH-(7,4,3) pairwise code separation, and outward IEEE-754 interval gating). Establishes 73 audited project public theorems (34 Palomar 5/5 Challenge pins), 8/8 BugCert disproofs, 8/8 failing neg controls, 128/128 golden parity vectors (r = 1.0), a read-only Channel-1 audit, and a 0.6405% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `34` axiom-pinned theorems (`34` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/ecoccert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/ecoccert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build --no-write`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`cbffiltercert-frontier`](https://github.com/inSeas0n/cbffiltercert-frontier), [`fdrcert-frontier`](https://github.com/inSeas0n/fdrcert-frontier), [`certflow-frontier`](https://github.com/inSeas0n/certflow-frontier), [`eclosurecert-frontier`](https://github.com/inSeas0n/eclosurecert-frontier)

<details>
<summary>BibTeX (ecoccert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026ecoccert,
  author       = {Jordan D. Endres},
  title        = {EcocCert-Frontier: Pure-Init Lean 4.37.0 Verification of Certified Robustness for Error-Correcting Output Codes (arXiv:2612.21457)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25642358},
  url          = {https://doi.org/10.5281/zenodo.25642358}
}
```

</details>

### [causalrepaircert-frontier](https://github.com/inSeas0n/causalrepaircert-frontier) (`v1.0.0` · `2026-12-25` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25642391`](https://doi.org/10.5281/zenodo.25642391) · **Concept DOI:** [`10.5281/zenodo.25642390`](https://doi.org/10.5281/zenodo.25642390) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#causalrepaircert-frontier](https://jordanendres.com/systems#causalrepaircert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and stdlib-only exact rational Python suite grounded in Singh, Ganguly, Chen, Goel, Zhang, Hariri et al. (arXiv:2612.00565), certifying multi-step decision-tree repair contracts and longitudinal g-formula causal risk (Theorem 1), arbitrary-dimension exact greedy-sorting LP over simplex-box RatInterval uncertainty sets, selection-valid interval-MDP bounds and exact edit-distance minimality (Theorem 2, Prop. 1), and ConstellationCore.Protocol.TransSys runtime enforcement with inherited risk budgets (Theorem 3). Proves 115 audited project public theorems (62 Palomar 5/5 Challenge pins), 8/8 BugCert disproofs, 8/8 failing neg controls, 144/144 golden parity vectors (600 scalar checks, r = 1.0), a read-only Channel-1 audit (5/5 scenarios), and a 0.4610% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `63` axiom-pinned theorems (`63` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/causalrepaircert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/causalrepaircert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`ecoccert-frontier`](https://github.com/inSeas0n/ecoccert-frontier), [`causalsynthcert-frontier`](https://github.com/inSeas0n/causalsynthcert-frontier), [`conformalpidcert-frontier`](https://github.com/inSeas0n/conformalpidcert-frontier), [`eclosurecert-frontier`](https://github.com/inSeas0n/eclosurecert-frontier)

<details>
<summary>BibTeX (causalrepaircert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026causalrepaircert,
  author       = {Jordan D. Endres},
  title        = {CausalRepairCert: Pure-Init Lean 4.37.0 Policy-Constrained Causal Repair for Tool-Using Agents (arXiv:2612.00565)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25642391},
  url          = {https://doi.org/10.5281/zenodo.25642391}
}
```

</details>

### [bloomoverlapcert-frontier](https://github.com/inSeas0n/bloomoverlapcert-frontier) (`v1.0.0` · `2026-12-25` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25642382`](https://doi.org/10.5281/zenodo.25642382) · **Concept DOI:** [`10.5281/zenodo.25642381`](https://doi.org/10.5281/zenodo.25642381) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#bloomoverlapcert-frontier](https://jordanendres.com/systems#bloomoverlapcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and stdlib-only exact rational Python engine grounded in Evfimievski, Rao, Vijayakumar, and Mai (arXiv:2611.40431), certifying truncated Bloom filter membership/union exactness and arbitrary-L Mobius inversion, arbitrary-d covariance PSD and algebraic Theta-sketch lower bounds, multi-block Bloom filter variance scaling and rANS Kraft rate bijection, and three-phase accuracy-limited stopping rules with fail-closed RatInterval stop-gates. Consumes ConstellationCore v1.7.0 across 7/13 pillars with 186 audited project public theorems (45 Palomar 5/5 Challenge pins), 8/8 BugCert disproofs, 8/8 failing neg controls, 128/128 golden parity vectors (1,008 scalar checks, r = 1.0), 4/4 red-team suites (1,200 3-phase trials, 7.95x block speedup), and a 0.7057% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `45` axiom-pinned theorems (`45` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/bloomoverlapcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/bloomoverlapcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`eclosurecert-frontier`](https://github.com/inSeas0n/eclosurecert-frontier), [`statcert-frontier`](https://github.com/inSeas0n/statcert-frontier), [`probcert-frontier`](https://github.com/inSeas0n/probcert-frontier), [`ecoccert-frontier`](https://github.com/inSeas0n/ecoccert-frontier)

<details>
<summary>BibTeX (bloomoverlapcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026bloomoverlapcert,
  author       = {Jordan D. Endres},
  title        = {BloomOverlapCert: Pure-Init Lean 4.37.0 Verification of Blocked Bloom Filters for Overlap Estimation (arXiv:2611.40431)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25642382},
  url          = {https://doi.org/10.5281/zenodo.25642382}
}
```

</details>

### [helm-codecert](https://github.com/inSeas0n/helm-codecert) (`v1.0.0` · `2026-12-26` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25647582`](https://doi.org/10.5281/zenodo.25647582) · **Concept DOI:** [`10.5281/zenodo.25647581`](https://doi.org/10.5281/zenodo.25647581) · **Licenses:** `MIT` · **Showcase:** [/systems#helm-codecert](https://jordanendres.com/systems#helm-codecert)

Pure-Go (CGO_ENABLED=0) & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 10/10 BugInjection suite targeting helm/helm v4.3.3 (Apache-2.0) across 8 live 2026 security advisories (H01-H08, incl. CVE-2026-35205 Critical, CVE-2026-35204/35206, GHSA-7jrj-346p-74mh) and 2 structural mutants (M01-M02). Consumes ConstellationCore v1.7.0 across 7/13 pillars with 114 audited public theorems (113 zero-axiom + 1 propext; 61 Palomar 5/5 Challenge pins), 200/200 live Pure-Go parity vectors (r = 1.0, max_abs_drift = 0.0), 10/10 isolated TempDir CVE-reintro catches, 10/10 failing neg controls, and a 0.6596% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `61` axiom-pinned theorems (`61` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/helm-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/helm-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --pretty`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`argocd-codecert`](https://github.com/inSeas0n/argocd-codecert), [`containerd-codecert`](https://github.com/inSeas0n/containerd-codecert), [`etcd-codecert`](https://github.com/inSeas0n/etcd-codecert), [`coredns-codecert`](https://github.com/inSeas0n/coredns-codecert)

<details>
<summary>BibTeX (helm-codecert v1.0.0)</summary>

```bibtex
@software{endres2026helmcodecert,
  author       = {Jordan D. Endres},
  title        = {HelmCodeCert: Pure-Init Lean 4.37.0 \& Pure-Go Real-Code Formal Verification Suite for helm/helm (v4.3.3)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647582},
  url          = {https://doi.org/10.5281/zenodo.25647582}
}
```

</details>

### [ratchetcert-frontier](https://github.com/inSeas0n/ratchetcert-frontier) (`v1.0.0` · `2026-12-26` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25647603`](https://doi.org/10.5281/zenodo.25647603) · **Concept DOI:** [`10.5281/zenodo.25647602`](https://doi.org/10.5281/zenodo.25647602) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#ratchetcert-frontier](https://jordanendres.com/systems#ratchetcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification, stdlib Python engine, and zero-dependency C11 ASan/UBSan constant-time & explicit-zeroize kernel grounded in Chaudhuri et al. (arXiv:2612.26424), certifying Signal PQXDH hybrid DH+ML-KEM, monotonic u32 chain counters, skipped-key DoS caps, aligned buffer erasure, Protocol.TransSys PCS healing, and branchless ctBytesEq_iff. First Frontier flagship on ConstellationCore v1.8.0 (8/13 pillars) with 66 audited public theorems (34 zero-axiom + 32 propext; 42 Palomar 5/5 pins), 10/10 BugCert disproofs, 160/160 3-way Lean/Python/C11 golden vectors (r = 1.0), 8/8 neg controls, and a 0.6391% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `42` axiom-pinned theorems (`42` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/ratchetcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/ratchetcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build --require-c11`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`libcrux-codecert`](https://github.com/inSeas0n/libcrux-codecert), [`russh-codecert`](https://github.com/inSeas0n/russh-codecert), [`openssh-codecert`](https://github.com/inSeas0n/openssh-codecert), [`pyca-crypto-codecert`](https://github.com/inSeas0n/pyca-crypto-codecert)

<details>
<summary>BibTeX (ratchetcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026ratchetcert,
  author       = {Jordan D. Endres},
  title        = {RatchetCert-Frontier: Pure-Init Lean 4.37.0 Verification of Signal PQXDH, Double Ratchet \& Machine-Code Key Erasure (arXiv:2612.26424)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647603},
  url          = {https://doi.org/10.5281/zenodo.25647603}
}
```

</details>

### [fastify-codecert](https://github.com/inSeas0n/fastify-codecert) (`v1.0.0` · `2026-12-26` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25647627`](https://doi.org/10.5281/zenodo.25647627) · **Concept DOI:** [`10.5281/zenodo.25647626`](https://doi.org/10.5281/zenodo.25647626) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#fastify-codecert](https://jordanendres.com/systems#fastify-codecert)

Native Node.js & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 10/10 BugInjection suite targeting fastify/fastify v5.12.10 (MIT, 0 node_modules in third_party/) across 8 historical advisories (H1-H8) and 2 mutants (M1-M2). Consumes ConstellationCore v1.7.0 across 7/13 pillars with 120 audited public theorems (119 zero-axiom + 1 propext; 66 Palomar 5/5 Challenge pins), 160/160 live origin-locked Node.js parity vectors across 33 Fastify files (r = 1.0), 10/10 isolated TempDir CVE-reintro catches, 10/10 failing neg controls, and a 0.8219% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `66` axiom-pinned theorems (`66` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/fastify-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/fastify-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build --pretty`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`hono-codecert`](https://github.com/inSeas0n/hono-codecert), [`undici-codecert`](https://github.com/inSeas0n/undici-codecert), [`vite-codecert`](https://github.com/inSeas0n/vite-codecert), [`hyper-codecert`](https://github.com/inSeas0n/hyper-codecert)

<details>
<summary>BibTeX (fastify-codecert v1.0.0)</summary>

```bibtex
@software{endres2026fastifycodecert,
  author       = {Jordan D. Endres},
  title        = {FastifyCodeCert: Pure-Init Lean 4.37.0 \& Native Node.js Real-Code Formal Verification Suite for fastify/fastify (v5.12.10)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647627},
  url          = {https://doi.org/10.5281/zenodo.25647627}
}
```

</details>

### [lttriskcert-frontier](https://github.com/inSeas0n/lttriskcert-frontier) (`v1.0.0` · `2026-12-26` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25647648`](https://doi.org/10.5281/zenodo.25647648) · **Concept DOI:** [`10.5281/zenodo.25647647`](https://doi.org/10.5281/zenodo.25647647) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#lttriskcert-frontier](https://jordanendres.com/systems#lttriskcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and zero-dependency exact-rational / outward-interval Python engine grounded in Angelopoulos, Bates, Candes, Jordan & Lei (arXiv:2110.01052 / AoAS 2025), certifying Learn then Test FWER-to-risk-control reduction, Hoeffding-Bentkus p-value validity, Bretz Sequential Graphical Testing Protocol.TransSys reachability, and universal 2D Hamming SGT balanced inflow. Consumes ConstellationCore v1.7.0 across 8/13 pillars with 129 audited public theorems (60 Palomar 5/5 Challenge pins), 8/8 BugCert disproofs, 144/144 balanced golden vectors (306 scalars, r = 1.0), 4/4 red-team classes, 9/9 neg controls, and a 0.6999% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `60` axiom-pinned theorems (`60` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/lttriskcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/lttriskcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`eclosurecert-frontier`](https://github.com/inSeas0n/eclosurecert-frontier), [`conformalpidcert-frontier`](https://github.com/inSeas0n/conformalpidcert-frontier), [`fdrcert-frontier`](https://github.com/inSeas0n/fdrcert-frontier), [`hardconformalcert-frontier`](https://github.com/inSeas0n/hardconformalcert-frontier)

<details>
<summary>BibTeX (lttriskcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026lttriskcert,
  author       = {Jordan D. Endres},
  title        = {LttRiskCert: Pure-Init Lean 4.37.0 Verification of Learn then Test Risk Control (arXiv:2110.01052)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647648},
  url          = {https://doi.org/10.5281/zenodo.25647648}
}
```

</details>

### [capnproto-codecert](https://github.com/inSeas0n/capnproto-codecert) (`v1.0.0` · `2026-12-26` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25647688`](https://doi.org/10.5281/zenodo.25647688) · **Concept DOI:** [`10.5281/zenodo.25647687`](https://doi.org/10.5281/zenodo.25647687) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#capnproto-codecert](https://jordanendres.com/systems#capnproto-codecert)

C++17 ASan+UBSan & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 10/10 BugInjection suite targeting capnproto/capnproto v1.6.1 (MIT) across KJ HTTP/WebSocket framing, list/pointer traversal amplification, and segment bounds (H1-H8 + M1-M2). Consumes ConstellationCore v1.8.0 across 8/13 pillars with 120 audited public theorems (104 zero-axiom + 16 propext; 56 Palomar 5/5 Challenge pins), 200/200 live 45-TU C++17 ASan+UBSan parity vectors (r = 1.0, 0 extern "C"), 10/10 isolated TempDir CVE-reintro catches, 10/10 failing neg controls, and a 2.0572% Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `56` axiom-pinned theorems (`56` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/capnproto-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/capnproto-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`flatbuffers-codecert`](https://github.com/inSeas0n/flatbuffers-codecert), [`llama-cpp-codecert`](https://github.com/inSeas0n/llama-cpp-codecert), [`nghttp2-codecert`](https://github.com/inSeas0n/nghttp2-codecert), [`postgres-codecert`](https://github.com/inSeas0n/postgres-codecert)

<details>
<summary>BibTeX (capnproto-codecert v1.0.0)</summary>

```bibtex
@software{endres2026capnprotocodecert,
  author       = {Jordan D. Endres},
  title        = {CapnProtoCodeCert: Pure-Init Lean 4.37.0 \& C++17 ASan+UBSan Real-Code Formal Verification Suite for capnproto/capnproto (v1.6.1)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647688},
  url          = {https://doi.org/10.5281/zenodo.25647688}
}
```

</details>

### [pydantic-codecert](https://github.com/inSeas0n/pydantic-codecert) (`v1.0.0` · `2026-12-26` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25647698`](https://doi.org/10.5281/zenodo.25647698) · **Concept DOI:** [`10.5281/zenodo.25647697`](https://doi.org/10.5281/zenodo.25647697) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#pydantic-codecert](https://jordanendres.com/systems#pydantic-codecert)

Native CPython & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 10/10 BugInjection suite targeting pydantic/pydantic v2.14.4 (MIT, pydantic-core 2.50.5) across 8 historical advisories (H1-H8) and 2 mutants (M1-M2). Consumes ConstellationCore v1.8.0 across 8/13 pillars with 144 audited public theorems (133 zero-axiom + 11 propext; 94 Palomar 5/5 Challenge pins), 160/160 live origin-locked CPython parity vectors (r = 1.0), 10/10 isolated TempDir CVE-reintro catches, 10/10 failing neg controls, and a 1.3711% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `94` axiom-pinned theorems (`94` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/pydantic-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/pydantic-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build --pretty`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`starlette-codecert`](https://github.com/inSeas0n/starlette-codecert), [`django-codecert`](https://github.com/inSeas0n/django-codecert), [`aiohttp-codecert`](https://github.com/inSeas0n/aiohttp-codecert), [`urllib3-codecert`](https://github.com/inSeas0n/urllib3-codecert)

<details>
<summary>BibTeX (pydantic-codecert v1.0.0)</summary>

```bibtex
@software{endres2026pydanticcodecert,
  author       = {Jordan D. Endres},
  title        = {PydanticCodeCert: Pure-Init Lean 4.37.0 \& Native CPython Real-Code Formal Verification Suite for pydantic/pydantic (v2.14.4)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647698},
  url          = {https://doi.org/10.5281/zenodo.25647698}
}
```

</details>

### [starlette-codecert](https://github.com/inSeas0n/starlette-codecert) (`v1.0.0` · `2026-12-26` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25647706`](https://doi.org/10.5281/zenodo.25647706) · **Concept DOI:** [`10.5281/zenodo.25647705`](https://doi.org/10.5281/zenodo.25647705) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#starlette-codecert](https://jordanendres.com/systems#starlette-codecert)

CPython 3.14 & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 10/10 BugInjection suite targeting Kludex/starlette v1.11.2 (BSD-3-Clause) across 8 live 2026 CVEs (H1-H8: multipart charset DoS, ReDoS, NTFS ADS, Host header poisoning, HTTPEndpoint guards) and 2 mutants (M1-M2). Consumes ConstellationCore v1.8.0 across 8/13 pillars with 66 audited public theorems (41 zero-axiom + 25 propext; 48 Palomar 5/5 pins), 160/160 strictly unique live CPython 3.14 parity vectors (r = 1.0), 10/10 isolated TempDir CVE-reintro catches, 8/8 neg controls, and a 0.6960% Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `48` axiom-pinned theorems (`48` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/starlette-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/starlette-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build --pretty`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`pydantic-codecert`](https://github.com/inSeas0n/pydantic-codecert), [`django-codecert`](https://github.com/inSeas0n/django-codecert), [`aiohttp-codecert`](https://github.com/inSeas0n/aiohttp-codecert), [`urllib3-codecert`](https://github.com/inSeas0n/urllib3-codecert)

<details>
<summary>BibTeX (starlette-codecert v1.0.0)</summary>

```bibtex
@software{endres2026starlettecodecert,
  author       = {Jordan D. Endres},
  title        = {StarletteCodeCert: Pure-Init Lean 4.37.0 \& CPython 3.14 Real-Code Formal Verification Suite for Kludex/starlette (v1.11.2)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647706},
  url          = {https://doi.org/10.5281/zenodo.25647706}
}
```

</details>

### [dispersedbftcert-frontier](https://github.com/inSeas0n/dispersedbftcert-frontier) (`v1.0.0` · `2026-12-26` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25647730`](https://doi.org/10.5281/zenodo.25647730) · **Concept DOI:** [`10.5281/zenodo.25647729`](https://doi.org/10.5281/zenodo.25647729) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#dispersedbftcert-frontier](https://jordanendres.com/systems#dispersedbftcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and stdlib-only exact-rational Python engine grounded in Kansal, Sana & Hellings (arXiv:2611.24833), certifying DispersedBFT quorum intersection, Reed-Solomon information dispersal reconstruction, view-change safety, and primary egress bandwidth scaling (27.95x reduction vs PBFT at n = 43). Consumes ConstellationCore v1.8.0 across 8/13 pillars with 125 audited public theorems (76 zero-axiom + 49 propext; 48 Palomar 5/5 pins), 8/8 BugCert disproofs, 128/128 golden parity vectors (816 checks, r = 1.0), 4/4 red-team classes, 8/8 neg controls, and a 1.0430% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `48` axiom-pinned theorems (`48` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/dispersedbftcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/dispersedbftcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`etcd-codecert`](https://github.com/inSeas0n/etcd-codecert), [`timevaultcert-frontier`](https://github.com/inSeas0n/timevaultcert-frontier), [`chopcert-frontier`](https://github.com/inSeas0n/chopcert-frontier), [`weakmemcert-frontier`](https://github.com/inSeas0n/weakmemcert-frontier)

<details>
<summary>BibTeX (dispersedbftcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026dispersedbftcert,
  author       = {Jordan D. Endres},
  title        = {DispersedBftCert: Pure-Init Lean 4.37.0 Verification of DispersedBFT Primary-Backup Consensus (arXiv:2611.24833)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647730},
  url          = {https://doi.org/10.5281/zenodo.25647730}
}
```

</details>

### [drootcert-frontier](https://github.com/inSeas0n/drootcert-frontier) (`v1.0.0` · `2026-12-26` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25647767`](https://doi.org/10.5281/zenodo.25647767) · **Concept DOI:** [`10.5281/zenodo.25647766`](https://doi.org/10.5281/zenodo.25647766) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#drootcert-frontier](https://jordanendres.com/systems#drootcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and zero-dependency exact-rational Python engine unifying Chen, Fattahi & Shafiee (arXiv:2608.03075) with Mohajerin Esfahani & Kuhn (arXiv:1505.05116 / Math. Prog. 2018), certifying Oracle-based OT-DRO duality, corrected piecewise Theorem 6 bounds with printed-min counterexample, exact-rational Pythagorean n=2, N=3 (6 > 4 atoms) dual support tightness, fractional-knapsack compression, and Wasserstein Mean-CVaR. Consumes ConstellationCore v1.9.0 across 6/14 pillars with 135 audited public theorems (54 Palomar 5/5 pins), 144/144 balanced golden vectors (531 scalars, r = 1.0), 17/17 neg controls, and a 1.1912% transitive Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `55` axiom-pinned theorems (`55` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/drootcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/drootcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`fdrcert-frontier`](https://github.com/inSeas0n/fdrcert-frontier), [`statcert-frontier`](https://github.com/inSeas0n/statcert-frontier), [`costcert-frontier`](https://github.com/inSeas0n/costcert-frontier), [`lttriskcert-frontier`](https://github.com/inSeas0n/lttriskcert-frontier)

<details>
<summary>BibTeX (drootcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026drootcert,
  author       = {Jordan D. Endres},
  title        = {DroOtCert: Pure-Init Lean 4.37.0 Verification of Oracle-Based Optimal Transport DRO, Fractional-Knapsack Compression \& Wasserstein Mean-CVaR (arXiv:2608.03075 + arXiv:1505.05116)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647767},
  url          = {https://doi.org/10.5281/zenodo.25647767}
}
```

</details>

### [skillcert-frontier](https://github.com/inSeas0n/skillcert-frontier) (`v1.0.0` · `2026-12-26` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25647805`](https://doi.org/10.5281/zenodo.25647805) · **Concept DOI:** [`10.5281/zenodo.25647804`](https://doi.org/10.5281/zenodo.25647804) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#skillcert-frontier](https://jordanendres.com/systems#skillcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and stdlib exact-rational Python suite for Chettupalli & Dingari (arXiv:2611.40028), organizing R1-R4 and Section 5 sample-complexity bounds across 5 pillars: paired betting & Ville's inequality, stopped e-BH collapse counterexamples, lineage alpha-spending & e-LOND online FDR, carrier-free RatInterval KL/Gibbs & Oresme divergence, and SHA-256 commit-reveal admission. Consumes ConstellationCore v1.8.0 (8/13 pillars) with 170 audited public theorems (111 Palomar 5/5 pins), 8/8 BugCert disproofs, 144/144 exact rational & SHA-256 golden vectors (369 checks, r = 1.0), 8/8 neg controls, and a 0.5684% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `111` axiom-pinned theorems (`111` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/skillcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/skillcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`eclosurecert-frontier`](https://github.com/inSeas0n/eclosurecert-frontier), [`statcert-frontier`](https://github.com/inSeas0n/statcert-frontier), [`fdrcert-frontier`](https://github.com/inSeas0n/fdrcert-frontier), [`camelcert-frontier`](https://github.com/inSeas0n/camelcert-frontier)

<details>
<summary>BibTeX (skillcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026skillcert,
  author       = {Jordan D. Endres},
  title        = {SkillCert-Frontier: Pure-Init Lean 4.37.0 Anytime-Valid, Resubmission-Proof and Verifiable Admission for Skill Registries (arXiv:2611.40028)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647805},
  url          = {https://doi.org/10.5281/zenodo.25647805}
}
```

</details>

### [timevaultcert-frontier](https://github.com/inSeas0n/timevaultcert-frontier) (`v1.0.0` · `2026-12-26` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25647813`](https://doi.org/10.5281/zenodo.25647813) · **Concept DOI:** [`10.5281/zenodo.25647812`](https://doi.org/10.5281/zenodo.25647812) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#timevaultcert-frontier](https://jordanendres.com/systems#timevaultcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and stdlib exact-rational Python engine grounded in Pestka & Paradies (arXiv:2611.41404), certifying Timevault B+-tree multi-version RCU grace-period reclamation, speculative traversal locking under TSO, snapshot isolation for time-travel queries, and zero use-after-free invariants. Consumes ConstellationCore v1.8.0 across 7/13 pillars with 156 audited public theorems (76 zero-axiom + 80 propext; 45 Palomar 5/5 pins), 8/8 BugCert disproofs, 128/128 balanced golden vectors (868 checks, r = 1.0), 4/4 red-team classes (4,000 MV-RCU steps, 0 UAF), 8/8 neg controls, and a 0.7605% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `45` axiom-pinned theorems (`45` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/timevaultcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/timevaultcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`postgres-codecert`](https://github.com/inSeas0n/postgres-codecert), [`sqlite-codecert`](https://github.com/inSeas0n/sqlite-codecert), [`chopcert-frontier`](https://github.com/inSeas0n/chopcert-frontier), [`weakmemcert-frontier`](https://github.com/inSeas0n/weakmemcert-frontier)

<details>
<summary>BibTeX (timevaultcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026timevaultcert,
  author       = {Jordan D. Endres},
  title        = {TimevaultCert: Pure-Init Lean 4.37.0 Verification of Timevault B+-Tree and Multi-Version RCU (arXiv:2611.41404)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647813},
  url          = {https://doi.org/10.5281/zenodo.25647813}
}
```

</details>

### [hardconformalcert-frontier](https://github.com/inSeas0n/hardconformalcert-frontier) (`v1.0.0` · `2026-12-26` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25647821`](https://doi.org/10.5281/zenodo.25647821) · **Concept DOI:** [`10.5281/zenodo.25647820`](https://doi.org/10.5281/zenodo.25647820) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#hardconformalcert-frontier](https://jordanendres.com/systems#hardconformalcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and zero-dependency exact-rational Python engine grounded in Mingrui Liu (arXiv:2611.22646), certifying minimax regret lower bounds under hard online conformal coverage constraints, sharpness witnesses (W1-W3), and Control Barrier Function / Ville calibration invariants. Consumes verbatim ConstellationCore v2.0.0 across 6/14 pillars with 74 audited public theorems (37 Palomar 5/5 pins), 128/128 balanced golden vectors (r = 1.0), 4/4 red-team classes, 9/9 neg controls, and a 0.8270% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `37` axiom-pinned theorems (`37` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/hardconformalcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/hardconformalcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build --no-write`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`conformalpidcert-frontier`](https://github.com/inSeas0n/conformalpidcert-frontier), [`cbffiltercert-frontier`](https://github.com/inSeas0n/cbffiltercert-frontier), [`lttriskcert-frontier`](https://github.com/inSeas0n/lttriskcert-frontier), [`eclosurecert-frontier`](https://github.com/inSeas0n/eclosurecert-frontier)

<details>
<summary>BibTeX (hardconformalcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026hardconformalcert,
  author       = {Jordan D. Endres},
  title        = {HardConformalCert: Pure-Init Lean 4.37.0 Verification of the Minimax Price of Hard Coverage Constraints in Online Conformal Prediction (arXiv:2611.22646)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647821},
  url          = {https://doi.org/10.5281/zenodo.25647821}
}
```

</details>

### [nghttp2-codecert](https://github.com/inSeas0n/nghttp2-codecert) (`v1.0.0` · `2026-12-26` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25647830`](https://doi.org/10.5281/zenodo.25647830) · **Concept DOI:** [`10.5281/zenodo.25647829`](https://doi.org/10.5281/zenodo.25647829) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#nghttp2-codecert](https://jordanendres.com/systems#nghttp2-codecert)

C11 ASan+UBSan & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 8/8 BugInjection suite targeting nghttp2/nghttp2 v1.72.0 (MIT) across 6 historical HTTP/2 RFC 9113 CVEs (H01-H06) and 2 mutants (M01-M02). Consumes verbatim ConstellationCore v2.0.0 across 7/14 pillars with 73 audited public theorems (60 zero-axiom + 13 propext; 73 Palomar 5/5 Challenge pins), 160/160 live C11 ASan+UBSan libnghttp2/llhttp parity vectors (r = 1.0, 0 sanitizer errors, 0 .c TU includes), 8/8 isolated TempDir CVE-reintro catches, 8/8 neg controls, and a 0.6090% Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `73` axiom-pinned theorems (`73` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/nghttp2-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/nghttp2-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --no-write`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`hyper-codecert`](https://github.com/inSeas0n/hyper-codecert), [`quiche-codecert`](https://github.com/inSeas0n/quiche-codecert), [`curl-codecert`](https://github.com/inSeas0n/curl-codecert), [`pingora-codecert`](https://github.com/inSeas0n/pingora-codecert)

<details>
<summary>BibTeX (nghttp2-codecert v1.0.0)</summary>

```bibtex
@software{endres2026nghttp2codecert,
  author       = {Jordan D. Endres},
  title        = {Nghttp2CodeCert: Pure-Init Lean 4.37.0 \& C11 ASan/UBSan Real-Code Formal Verification Suite for nghttp2/nghttp2 (v1.72.0)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647830},
  url          = {https://doi.org/10.5281/zenodo.25647830}
}
```

</details>

### [camelcert-frontier](https://github.com/inSeas0n/camelcert-frontier) (`v1.0.0` · `2026-12-26` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25647833`](https://doi.org/10.5281/zenodo.25647833) · **Concept DOI:** [`10.5281/zenodo.25647832`](https://doi.org/10.5281/zenodo.25647832) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#camelcert-frontier](https://jordanendres.com/systems#camelcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and zero-dependency Python CaMeL+ reference interpreter grounded in Debenedetti et al. (arXiv:2503.18813), Hou et al. (arXiv:2503.23278), and Zhou & Sehwag (arXiv:2610.27735), proving BASE branch & NotEnoughInformationError side-channel counterexamples + STRICT_PC 0-bit noninterference cure, zero-axiom NIST FIPS 180-4 SHA-256 MCP manifest pinning & non-shadowing, and multi-turn covert-sabotage unreachability. First consumer pinning ConstellationCore v2.0.0 (8/14 pillars) with 81 audited public theorems (67 zero-axiom + 14 propext; 59 Palomar 5/5 pins), 144/144 golden vectors (612 checks, r = 1.0), 17/17 neg controls, and a 2.6409% Tier-1 TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `59` axiom-pinned theorems (`59` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/camelcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/camelcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`infoflowcert-frontier`](https://github.com/inSeas0n/infoflowcert-frontier), [`typeconfguard-frontier`](https://github.com/inSeas0n/typeconfguard-frontier), [`actioncert-frontier`](https://github.com/inSeas0n/actioncert-frontier), [`purplecontrolcert-frontier`](https://github.com/inSeas0n/purplecontrolcert-frontier)

<details>
<summary>BibTeX (camelcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026camelcert,
  author       = {Jordan D. Endres},
  title        = {CaMeLCert: Pure-Init Lean 4.37.0 Verification of Dual-LLM Capability Noninterference, Strict pc Side-Channel Elimination, Hash-Pinned MCP Dispatch \& Covert-Sabotage Impossibility},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647833},
  url          = {https://doi.org/10.5281/zenodo.25647833}
}
```

</details>

### [purplecontrolcert-frontier](https://github.com/inSeas0n/purplecontrolcert-frontier) (`v1.0.0` · `2026-12-26` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25647839`](https://doi.org/10.5281/zenodo.25647839) · **Concept DOI:** [`10.5281/zenodo.25647838`](https://doi.org/10.5281/zenodo.25647838) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#purplecontrolcert-frontier](https://jordanendres.com/systems#purplecontrolcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification and zero-dependency exact-rational Python engine certifying all 14 quantitative closed-loop adaptive security and AI control laws (P5-P18) across five pillars plus a compositional crown (purple_control_five_pillar_crown): Stackelberg adaptive purple games, anytime-valid calibration, 24-threat CTCM-v2 Galois coverage, immune equilibrium, and RSI sabotage decorrelation. Consumes verbatim ConstellationCore v2.0.0 (4/14 pillars) with 113 audited public theorems (51 Palomar 5/5 pins), 160/160 balanced accept+reject golden vectors (r = 1.0), 5/5 isolated BugInjection mutants (M01-M05), 12/12 neg controls, and a 1.6523% project-owned Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_RATIONAL, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `51` axiom-pinned theorems (`51` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/purplecontrolcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/purplecontrolcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python scripts/verify_all.py --strict --skip-lean-build --no-write`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`camelcert-frontier`](https://github.com/inSeas0n/camelcert-frontier), [`skillcert-frontier`](https://github.com/inSeas0n/skillcert-frontier), [`statcert-frontier`](https://github.com/inSeas0n/statcert-frontier), [`hardconformalcert-frontier`](https://github.com/inSeas0n/hardconformalcert-frontier)

<details>
<summary>BibTeX (purplecontrolcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026purplecontrolcert,
  author       = {Jordan D. Endres},
  title        = {PurpleControlCert: Pure-Init Lean 4.37.0 Certification of Stackelberg Adaptive Purple Games, Anytime Calibration, 24-Threat CTCM-v2 Galois Coverage, Immune Equilibrium, and RSI Sabotage Decorrelation},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25647839},
  url          = {https://doi.org/10.5281/zenodo.25647839}
}
```

</details>

### [argon2-codecert](https://github.com/inSeas0n/argon2-codecert) (`v1.0.1` · `2026-12-30` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25784076`](https://doi.org/10.5281/zenodo.25784076) · **Concept DOI:** [`10.5281/zenodo.25783479`](https://doi.org/10.5281/zenodo.25783479) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#argon2-codecert](https://jordanendres.com/systems#argon2-codecert)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification, live #![forbid(unsafe_code)] RustCrypto argon2 (v0.6.0, RFC 9106) differential parity (160/160 balanced vectors, r = 1.0), and 4/4 isolated TemporaryDirectory mutant reintroduction suite (M01-M04). Consumes verbatim ConstellationCore v3.0.0 with 79 audited public theorems (46 zero-axiom + 33 propext; 79 Palomar 7/7 Challenge pins), 6/6 failing negative controls, and a 1.58% ex-vendor Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `79` axiom-pinned theorems (`79` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/argon2-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/argon2-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python -B scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`libcrux-codecert`](https://github.com/inSeas0n/libcrux-codecert), [`pyca-crypto-codecert`](https://github.com/inSeas0n/pyca-crypto-codecert), [`openssl-codecert`](https://github.com/inSeas0n/openssl-codecert), [`mbedtls-codecert`](https://github.com/inSeas0n/mbedtls-codecert)

<details>
<summary>BibTeX (argon2-codecert v1.0.1)</summary>

```bibtex
@software{endres2026argon2codecert,
  author       = {Jordan D. Endres},
  title        = {Argon2CodeCert: Pure-Init Lean 4.37.0 Formal Verification and Live Safe-Rust Parity for RustCrypto argon2 (RFC 9106)},
  year         = {2026},
  month        = dec,
  version      = {1.0.1},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25784076},
  url          = {https://doi.org/10.5281/zenodo.25784076}
}
```

</details>

### [gvisor-codecert](https://github.com/inSeas0n/gvisor-codecert) (`v1.0.0` · `2026-12-29` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25783361`](https://doi.org/10.5281/zenodo.25783361) · **Concept DOI:** [`10.5281/zenodo.25783360`](https://doi.org/10.5281/zenodo.25783360) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#gvisor-codecert](https://jordanendres.com/systems#gvisor-codecert)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification of google/gvisor release-20261229.0 (Apache-2.0) across cBPF (pkg/bpf), Seccomp-BPF (pkg/seccomp), and VFS/Gofer confinement (CVE-2026-95702, CVE-2026-96812), consuming ConstellationCore v2.10.0. Delivers 70 audited public project theorems (49 zero-axiom + 21 propext; 46 Palomar Challenge pins, K6+K7 QED_LEAF clean), 160/160 live Go 1.27.4 -race parity vectors (r = 1.0, 0 data races), 8/8 isolated TempDir CVE/mutant catches, 8/8 neg controls, 12/12 Z3 pre-lock laws, and a 1.38% ex-vendor Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `46` axiom-pinned theorems (`46` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/gvisor-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/gvisor-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python3 scripts/trust_audit.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`bpfcert-frontier`](https://github.com/inSeas0n/bpfcert-frontier), [`containerd-codecert`](https://github.com/inSeas0n/containerd-codecert), [`wasmtime-codecert`](https://github.com/inSeas0n/wasmtime-codecert), [`etcd-codecert`](https://github.com/inSeas0n/etcd-codecert)

<details>
<summary>BibTeX (gvisor-codecert v1.0.0)</summary>

```bibtex
@software{endres2026gvisorcodecert,
  author       = {Jordan D. Endres},
  title        = {GvisorCodeCert: Pure-Init Lean 4.37.0 Real-Code Formal Verification of gVisor release-20261229.0},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25783361},
  url          = {https://doi.org/10.5281/zenodo.25783361}
}
```

</details>

### [mbedtls-codecert](https://github.com/inSeas0n/mbedtls-codecert) (`v1.0.0` · `2026-12-25` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25783389`](https://doi.org/10.5281/zenodo.25783389) · **Concept DOI:** [`10.5281/zenodo.25783388`](https://doi.org/10.5281/zenodo.25783388) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#mbedtls-codecert](https://jordanendres.com/systems#mbedtls-codecert)

C11 ASan+UBSan & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 8/8 BugInjection suite targeting Mbed-TLS/mbedtls@mbedtls-3.6.7 across 6 historical CVEs (H01-H06) and 2 DER/TLS 1.3 mutants (M01-M02). Consumes verbatim ConstellationCore v2.0.0 across 7 pillars with 74 audited public project theorems (69 zero-axiom + 5 propext; 74 Palomar 7/7 Challenge pins), 160/160 live clang ASan+UBSan parity vectors (r = 1.0, 0 sanitizer errors), 8/8 isolated TempDir CVE-reintro catches, 8/8 neg controls, and a 0.57% ex-vendor Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `74` axiom-pinned theorems (`74` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/mbedtls-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/mbedtls-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python -B scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`openssl-codecert`](https://github.com/inSeas0n/openssl-codecert), [`rustls-codecert`](https://github.com/inSeas0n/rustls-codecert), [`libcrux-codecert`](https://github.com/inSeas0n/libcrux-codecert), [`argon2-codecert`](https://github.com/inSeas0n/argon2-codecert)

<details>
<summary>BibTeX (mbedtls-codecert v1.0.0)</summary>

```bibtex
@software{endres2026mbedtlscodecert,
  author       = {Jordan D. Endres},
  title        = {MbedTlsCodeCert: Pure-Init Lean 4.37.0 \\& C11 ASan/UBSan Real-Code Formal Verification Suite for Mbed-TLS/mbedtls (mbedtls-3.6.7)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25783389},
  url          = {https://doi.org/10.5281/zenodo.25783389}
}
```

</details>

### [safetensors-codecert](https://github.com/inSeas0n/safetensors-codecert) (`v1.0.0` · `2026-12-25` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25783440`](https://doi.org/10.5281/zenodo.25783440) · **Concept DOI:** [`10.5281/zenodo.25783439`](https://doi.org/10.5281/zenodo.25783439) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#safetensors-codecert](https://jordanendres.com/systems#safetensors-codecert)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 5/5 BugInjection mutant campaign targeting huggingface/safetensors v0.8.0 (Apache-2.0), consuming verbatim ConstellationCore v2.0.0 across 6 pillars (MemLayout, ByteSec, FinSum, WireJson, CertComb, BugCert). Delivers 95 audited public project theorems (65 zero-axiom + 30 propext; 30 Palomar 7/7 Challenge pins), 144/144 live #![forbid(unsafe_code)] Rust parity vectors across all 22 dtypes (r = 1.0), 5/5 TempDir mutant catches, 10/10 neg controls, and a 1.01% ex-vendor Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `30` axiom-pinned theorems (`30` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/safetensors-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/safetensors-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python -B scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`flatbuffers-codecert`](https://github.com/inSeas0n/flatbuffers-codecert), [`capnproto-codecert`](https://github.com/inSeas0n/capnproto-codecert), [`llama-cpp-codecert`](https://github.com/inSeas0n/llama-cpp-codecert), [`pydantic-codecert`](https://github.com/inSeas0n/pydantic-codecert)

<details>
<summary>BibTeX (safetensors-codecert v1.0.0)</summary>

```bibtex
@software{endres2026safetensorscodecert,
  author       = {Jordan D. Endres},
  title        = {SafetensorsCodeCert: Pure-Init Lean 4.37.0 \\& Safe Rust Formal Verification Suite for huggingface/safetensors (v0.8.0)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25783440},
  url          = {https://doi.org/10.5281/zenodo.25783440}
}
```

</details>

### [ssz-codecert](https://github.com/inSeas0n/ssz-codecert) (`v1.0.0` · `2026-12-29` · `math-crypto-numeric`)

**Version DOI:** [`10.5281/zenodo.25783505`](https://doi.org/10.5281/zenodo.25783505) · **Concept DOI:** [`10.5281/zenodo.25783504`](https://doi.org/10.5281/zenodo.25783504) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#ssz-codecert](https://jordanendres.com/systems#ssz-codecert)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) formal verification, live #![forbid(unsafe_code)] Rust differential parity (128/128 balanced vectors, r = 1.0), and 4/4 isolated TemporaryDirectory mutant reintroduction suite (M01-M04) for Sigma Prime's Ethereum SSZ & Merkleization stack (sigp/ethereum_ssz v0.10.4, tree_hash v0.12.1, ssz_types v0.14.1). Consumes verbatim ConstellationCore v3.0.0 with 93 audited public theorems (69 zero-axiom + 24 propext; 84 Palomar 7/7 Challenge pins), 6/6 failing negative controls, and a 1.63% ex-vendor Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `84` axiom-pinned theorems (`84` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/ssz-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/ssz-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python -B scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`flatbuffers-codecert`](https://github.com/inSeas0n/flatbuffers-codecert), [`capnproto-codecert`](https://github.com/inSeas0n/capnproto-codecert), [`argon2-codecert`](https://github.com/inSeas0n/argon2-codecert), [`dispersedbftcert-frontier`](https://github.com/inSeas0n/dispersedbftcert-frontier)

<details>
<summary>BibTeX (ssz-codecert v1.0.0)</summary>

```bibtex
@software{endres2026sszcodecert,
  author       = {Jordan D. Endres},
  title        = {SszMerkleCodeCert: Pure-Init Lean 4.37.0 Formal Verification and Live Safe-Rust Parity for Sigma Prime's Ethereum SSZ \\& Merkleization Stack},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25783505},
  url          = {https://doi.org/10.5281/zenodo.25783505}
}
```

</details>

### [unisonbftcert-frontier](https://github.com/inSeas0n/unisonbftcert-frontier) (`v1.0.0` · `2026-12-25` · `egraphs-data-prob-tools`)

**Version DOI:** [`10.5281/zenodo.25783522`](https://doi.org/10.5281/zenodo.25783522) · **Concept DOI:** [`10.5281/zenodo.25783521`](https://doi.org/10.5281/zenodo.25783521) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#unisonbftcert-frontier](https://jordanendres.com/systems#unisonbftcert-frontier)

Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) 5-pillar formal verification, separation witnesses (W1-W3), zero-dependency exact-integer Python verifier, and red-team suite (RT1-RT4) for Byzantine fault-tolerant canonical-integer LLM inference (arXiv:2612.08359), consuming verbatim ConstellationCore v2.0.0 across 7 pillars (49 canon refs, 0 duplicates). Delivers 61 project public theorems (20 zero-axiom + 41 propext; 60 Palomar 7/7 paranoid checks), 128/128 balanced golden vectors across 8 families (811 scalars + live SHA-256 digests, r = 1.0), 13 failing negative controls, and a 1.14% ex-vendor Tier-1 Dual-TCB.

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `60` axiom-pinned theorems (`60` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/unisonbftcert-frontier/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/unisonbftcert-frontier/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python -B scripts/verify_all.py --strict`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`dispersedbftcert-frontier`](https://github.com/inSeas0n/dispersedbftcert-frontier), [`SphereLUT`](https://github.com/inSeas0n/SphereLUT), [`purplecontrolcert-frontier`](https://github.com/inSeas0n/purplecontrolcert-frontier), [`camelcert-frontier`](https://github.com/inSeas0n/camelcert-frontier)

<details>
<summary>BibTeX (unisonbftcert-frontier v1.0.0)</summary>

```bibtex
@software{endres2026unisonbftcert,
  author       = {Jordan D. Endres},
  title        = {UnisonBftCert: Pure-Init Lean 4.37.0 Verification of Byzantine Fault-Tolerant Canonical-Integer LLM Inference (arXiv:2612.08359)},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25783522},
  url          = {https://doi.org/10.5281/zenodo.25783522}
}
```

</details>

### [palomar-verify](https://github.com/inSeas0n/palomar-verify) (`v1.3.0` · `2026-12-30` · `egraphs-data-prob-tools` · Flagship)

**Version DOI:** [`10.5281/zenodo.25817798`](https://doi.org/10.5281/zenodo.25817798) · **Concept DOI:** [`10.5281/zenodo.25817797`](https://doi.org/10.5281/zenodo.25817797) · **Licenses:** `MIT` · **Showcase:** [/systems#palomar-verify](https://jordanendres.com/systems#palomar-verify)

Standalone, zero-dependency Go 1.24 CLI and reusable GitHub Action auditing Lean 4 repositories across all 8 Palomar verification kernels (K1–K5 multi-kernel replay with 5-state KernelVerdict attribution and MIMALLOC_GENERIC_COLLECT, K6 #trusted_closure, K7 QED_LEAF isolated multi-root main inspection, and compiled-.olean K8 Refuto with BigNat >= 2^64 and Z3 QF_LIA escalation). Ships a bounded-RAM 3-pass reverse-scan succinct rank1 NDJSON v3.1.0 dependency-cone slicer (~70 MiB peak RSS on MIT's 1.08 GB / 19.0M-expr Results-challenge.ndjson export), SpecConeAudit v2, and offline-verifiable in-toto v1 DSSE Ed25519 + RFC 6962 + 3f+1 BFT attestations self-certified by Pure-Init Lean 4.37.0 proofs (64 positive theorems, 8/8 negative controls, Diffo C3/A golden parity) and 16/16 live self-test escapes.

- **Epistemic Tiers:** `LEAN_KERNEL, Z3_SMT, EMPIRICAL_BENCH, SYSTEM_SOFTWARE`
- **Primary Verification:** `CGO_ENABLED=0 go test -count=1 ./...`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`dred-egglog`](https://github.com/inSeas0n/dred-egglog), [`proofindexcert-frontier`](https://github.com/inSeas0n/proofindexcert-frontier)

<details>
<summary>BibTeX (palomar-verify v1.3.0)</summary>

```bibtex
@software{endres2026palomarverify,
  author       = {Jordan D. Endres},
  title        = {palomar-verify: Standalone Zero-Dependency Go 8-Kernel Lean 4 Formal Verification Auditor, Megascale Streaming NDJSON Cone Slicer, Proof-Carrying Attestation Engine, and GitHub Action},
  year         = {2026},
  month        = dec,
  version      = {1.3.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25817798},
  url          = {https://doi.org/10.5281/zenodo.25817798}
}
```

</details>

### [opencollective-codecert](https://github.com/inSeas0n/opencollective-codecert) (`v1.0.0` · `2026-12-31` · `systems-hardware-verifiers`)

**Version DOI:** [`10.5281/zenodo.25855163`](https://doi.org/10.5281/zenodo.25855163) · **Concept DOI:** [`10.5281/zenodo.25855162`](https://doi.org/10.5281/zenodo.25855162) · **Licenses:** `MIT` / `CC0-1.0` · **Showcase:** [/systems#opencollective-codecert](https://jordanendres.com/systems#opencollective-codecert)

Origin-locked native Node TypeScript & Pure-Init Lean 4.37.0 (0 Classical.choice, 0 Quot.sound) real-code formal verification and 10/10 BugInjection suite targeting opencollective/opencollective-api (main@6268b4e1, MIT, 0 third_party node_modules) across double-entry accounting & zero-decimal FX rounding, Stripe FX scaling, tax-refund polarity, balance-transfer serialization, OAuth 2.0 redirect/grant validation, and 2FA/scope lattice soundness. Consumes verbatim ConstellationCore v2.2.0 with 57 audited project public theorems (43 zero-axiom + 14 propext-only; 39 Palomar 7/7 C3/A Challenge pins), 140/140 live origin-locked TypeScript parity vectors across 30 verbatim upstream .ts files (r = 1.0, max_abs_drift = 0.0), 10/10 isolated TempDir CVE-reintroduction catches (H1–H8 2026 fixes + M1–M2 mutants), 10/10 failing neg controls, and a 0.8562% project-owned Tier-1 Dual-TCB (CLEAR_PUBLIC_PATCHED_UPSTREAM).

- **Epistemic Tiers:** `LEAN_KERNEL, EXACT_INTEGER, EMPIRICAL_BENCH`
- **Palomar Audit:** `5/5` kernels (`Init`, `formalization.yaml` `v0.4`) · `2` axiom-pinned theorems (`2` zero-choice) · [Challenge.lean](https://github.com/inSeas0n/opencollective-codecert/blob/main/lean/Challenge.lean) · [comparator.json](https://github.com/inSeas0n/opencollective-codecert/blob/main/comparator.json)
- **Primary Verification:** `CUDA_VISIBLE_DEVICES=-1 python -B scripts/verify_all.py --strict --check-sha256`
- **Related:** [`constellation-core`](https://github.com/inSeas0n/constellation-core), [`hono-codecert`](https://github.com/inSeas0n/hono-codecert), [`undici-codecert`](https://github.com/inSeas0n/undici-codecert), [`vite-codecert`](https://github.com/inSeas0n/vite-codecert), [`fastify-codecert`](https://github.com/inSeas0n/fastify-codecert)

<details>
<summary>BibTeX (opencollective-codecert v1.0.0)</summary>

```bibtex
@software{endres2026opencollectivecodecert,
  author       = {Jordan D. Endres},
  title        = {OpenCollectiveCodeCert: Pure-Init Lean 4.37.0 \\& Origin-Locked TypeScript Real-Code Formal Verification Suite for opencollective/opencollective-api},
  year         = {2026},
  month        = dec,
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25855163},
  url          = {https://doi.org/10.5281/zenodo.25855163}
}
```

</details>

---

*Author: Jordan D. Endres (https://orcid.org/0009-0007-1081-324X)*

*Research tooling, formalization scripts, and manuscript drafts are developed with AI assistance (Gemini 4 Neon xHigh); all mathematical statements, Lean 4 / Z3 proofs, and empirical benchmarks are independently machine-verified and human-reviewed.*

*Affiliation Disclaimer: This work is independent research by Jordan D. Endres and is not affiliated with, endorsed by, sponsored by, or officially connected to Google LLC, Google DeepMind, Alphabet Inc., or Springer Nature / Nature Portfolio. Preprints are self-published independent technical reports; any references to Gemini or Google products denote third-party tools used or evaluated, and all trademarks belong to their respective owners.*
