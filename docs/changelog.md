# Changelog

## 3.1.0 (2026/12/22)

### New features
- Added optional energy-integrating detector Klein–Nishina correction
  (`kn_energy_integrating` / `klein_nishina_energy_integrating`, multiplying the
  photon-counting Klein–Nishina factor by `p = E'/E0`; Skinner et al. 2011, Eq. 11)
  in `glassure-core` `0.2.0`, `glassure-cli` `0.2.0`, `project` web-project parsing
  (`kleinNishimaEnergyIntegrating`), Rust/Python bindings, and the legacy Python backend.
  Bumps `glassure-core` to `0.2.0` because `Request` gains a public field.

## 3.0.0 (2026/10/20)

- Bundle the Rust numerical engine in the Python distribution. Standard installs
  run the native engine without a separate native package.
- Require only NumPy and Pydantic as direct runtime dependencies.
- Retain the Python reference backend, pandas table inspection, lmfit parameter
  objects and SciPy transfer splines through `glassure[legacy]`.
- Preserve the usual Python calculation imports, configurations and result types;
  expose native batches, sweeps and fitting through `glassure.rust`.
- Replace Python-only release packaging with maturin wheels and a rebuildable source
  archive. Test installed packages on Python 3.10–3.13 across Linux, macOS and
  Windows before publishing.
- Correct Gaussian pair-peak weighting and concentration normalization, and
  stabilize polynomial S(Q) optimization at high order and exactly Q=0. These
  numerical corrections can change results compared with Glassure 2.
- Include the Rust core's SciPy and Xraylib notices in Python distributions.

Promotes the tested 3.0.0rc1 release candidate without numerical or API changes.
See the [migration guide](migration-3.md) for compatibility details. Earlier
releases are recorded in the
[GitHub release history](https://github.com/CPrescher/Glassure/releases).
