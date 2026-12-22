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
See [Migrating to Glassure 3](docs/migration-3.md) for compatibility details.

## 2.4.0 (2026/07/13)

### New features
- Added DAC Soller-slit correction for diamond Compton scattering in the normalization
  pipeline. The new `DACConfig` in `FitNormalization` accepts the initial and compressed
  sample-chamber thicknesses and applies the transfer function to the affected diamond
  container scattering.
- `normalize_fit()` now includes the least-squares residual in the returned parameter
  dictionary.

### Bug fixes
- Corrected the residual function in `normalize_fit_lmfit()`, which previously squared
  residuals before passing them to lmfit.
- Fixed the Lorch modification function at exactly $Q=0$ by evaluating its analytic
  limit, $M(0)=1$, preventing `NaN` values in Fourier transforms.
- Raised the minimum `urllib3` version to 2.6.3 to include the fix for the
  decompression-bomb safeguard bypass.

### Documentation
- Expanded and corrected the theoretical background, including an explicit description
  of the Faber--Ziman structure-factor convention used by Glassure.
- Standardized the reduced pair-distribution function notation as $F(r)$.

### Dependencies
- Refreshed the runtime dependency lock for NumPy, SciPy, Pydantic, urllib3, and xraylib.

## 2.3.3 (2025/01/24)

### New features
- added example scripts to the examples folder demonstrating different usage scenarios of the glassure package

## 2.3.2 (2025/01/22)

### New features

- OptimizeConfig now has two modes "iterative" (which is standard Kaplow optimization method) 
  and "fit" using the adhoc method described in Juhás et al. 2013

## 2.3.1 (2026/01/17)

### Bugfixes

- fixed an issue with pydantic serialization and deserialization of the Pattern class

## 2.3.0 (2025/12/11)

### New features

- added calculate_rdf and calculate_tr functions to the transform module
- added optimize_sq_fit function which uses the adhoc method for which pdfgetx3 is known
- added gaussian t_r function with correct x-weighting factors for estimating coordination numbers
- added support for numpy >= 2.0

### Bugfixes

- fixed typing isses in several parts of the codebase

## 2.2.1 (2025/07/21)

### Bugfixes

- when optimizing the density, the lorch modififcation function is applied in accordance with the calculation configuration. This means, that it is applied before the chi-square calculation.

## 2.2.0 (2025/07/21)

### New features

- added xraylib scattering factor calculator, which can be used as an alternative to the Hajdu and Brown-Hubbell calculators - choose it by setting sf_source to 'xraylib' in the corresponding functions or in the configuration
- optimize_density was reworked and extended. It now supports optimizing the density and background scaling at the same time. The "fr" method was added
  and is the default method, since it the method described in Eggert et al. 2002 and other similar following publications.

### Bugfixes

- fixed an issue with the integral normalization method (normalize), which caused the normalization factor to be too high for most patterns
- calculate_pdf now also applies the correct r_step and fourier_transform method to the optimize function
- fixed a bug in the extrapolation functions (utility module), which was causing the a double point at min(x) of the extrapolated data (the one from the original data and one from the extrapolation)

## 2.1.0 (2025/07/12)

### New features

- calculate_fr now rounds to a power of 2 number of points for padding when doing fft - improving the speed
- calculate_sq_from_fr is now working correctly with using fft
- calculate_sq_from_fr can also inverse apply the modification function

## 2.0.0 (2025/07/10)

### New features

- complete rework of the codebase
- removed the GUI from the glassure package
- removed the Ashcroft-Langreth structure factor calculation method - which was not implemented correctly before
- added configurations which contain all the information for a single data analysis
- added more in depth API documentation
- the normalize_fit method now uses the normal equations to solve the least squares problem, which is much faster and more accurate. The output is now a dictionary with the parameters and the normalized pattern. This will break existing code. In case you need the old result and output of the function the normalize_fit_lmfit function can be used.

## 1.4.5 (2023/06/20)

### Bugfixes

- fixes an issue which caused glassure not to start with some pyqt6 versions

## 1.4.4 (2023/11/14)

### Bugfixes

- subtraction and addition of patterns works now correctly when both have different x values

## 1.4.3 (2023/11/02)

### Bugfixes

- fix recursion error due to recent extrapolation gui changes

## 1.4.2 (2023/10/31)

### Bug fixes:

- not specifically dependent on pyside anymore, glassure should now also work with pyqt6, pyqt5 or pyside2, default
  is still pyside6

## 1.4.1 (2023/10/27)

### Bug fixes:

- fix error with s0 auto calculation when using brown hubbell form factors.
- fix python compatibility for 3.9 and 3.10

## 1.4.0 (2023/09/03)

### New features:

- the chosen scattering factor source can now be applied per configuration and are not global anymore
- added support for ionic scattering factors when using the brown et al. 2006 scattering factors
- calculations now also work correctly without specifying a background pattern
- added typehints to the core calculation functions
- the normalization method can now be chosen in the GUI - previously only integral was available and now also
  fitting can be chosen
- the Structure Factor calculation method can be chosen in the GUI - now Faber-Ziman and Ashcroft-Langreth are
  available
- fft has been set to be default for the Fourier transform in the GUI and a checkbox has been added to also allow
  the usage of integration method when necessary
- the extrapolation of the S(Q) to zero in the GUI will now calculate the theoretical value for S(Q) at Q=0, using
  the form factors - the value can also be set manually (e.g. for data with very low compressibility)
- the current configurations can be saved as a json file and loaded later for continuing work on these data, or as
  documentation for the data processing
- created basic documentation for the core functions, available under (glassure.readthedocs.io)

### Bug fixes:

- consistent naming for patterns - file endings will now always be omitted
- removing a configuration now correctly switches to the correct configuration and updates the parameters in the gui
- renaming configurations is now persistent after removing a configuration
- visibility of configurations is now persistent after removing or freezing a configuration
- float numbers can now be entered with a comma as decimal separator, it will be converted to a dot automatically
- data and background patterns are correctly updated in the plot when switching between configurations

## 1.3.0 (2023/04/26)

### New features:

- changed to pyqt 6 which should reduce issues with high dpi screens
- added support for brown et al. 2006 scattering factors (from international tables of crystallography) and hubbell et
  al.1975 compton scattering intensities
