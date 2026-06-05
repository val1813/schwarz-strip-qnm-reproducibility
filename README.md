# PRD v2 Reproducibility Package

This repository contains the data and scripts used for the figures and numerical consistency checks in:

**The Schwarz strip: complex structure, boundary uniqueness, and quasinormal spectra**

Author: Zhongchang Huang

## Contents

- `data/prd_v2_data.json`: archived numerical inputs used by the manuscript figures and tables.
- `scripts/verify_prd_v2_numbers.py`: internal consistency checks for the archived numerical inputs.
- `scripts/generate_prd_v2_figures.py`: regenerates the four manuscript figure files.
- `figures/`: generated PDF and PNG figures.

## Quick Start

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

Run the numerical consistency checks:

```bash
python scripts/verify_prd_v2_numbers.py
```

Regenerate all figures:

```bash
python scripts/generate_prd_v2_figures.py
```

The generated files are written to `figures/`.

## Expected Check Output

The verification script should report:

```text
Fig.2 Schwarzschild C2~8 low-overtone errors n=1..3: [ 1.81   0.527 -1.938]
Fig.2 max |error| n=1..3: 1.938 %
Fig.3 log(1-lambda0) fit slope: -1.5054 R^2: 0.99974
Fig.4 uses RMS-optimal Schwarzschild nstar=5.07; Fig.2 uses C2~8.
Fig.4 max benchmark error: 3.66 %
LIGO ratio table is illustrative; no posterior recomputation is performed here.
All archived-number consistency checks passed.
```

Small differences in printed rounding may occur with different NumPy versions.

## Scope and Provenance Limits

This package verifies that the archived numbers are internally consistent with the interpolation formula, plotted Slepian condition numbers, and quoted summary errors.

It does **not** recompute:

- Leaver continued-fraction quasinormal-mode data from first principles.
- Kerr quasinormal-mode tables from the Teukolsky equation.
- Hardy-space concentration eigenvalues from a first-principles discretization.
- LIGO/Virgo/KAGRA posterior samples or event-specific remnant parameters.

Those external provenance limits are also stated in the manuscript and should be cited explicitly when the package is archived.

## Data Description

`data/prd_v2_data.json` contains:

- `fig2`: Schwarzschild `l=2` QNM imaginary parts, the rational interpolation predictions, and the parameters `kappa`, `Lambda`, and `nstar`.
- `fig3`: sampled Shannon numbers, residual energies `1 - lambda_0`, and corresponding condition numbers.
- `fig4`: Kerr `l=2, m=2` benchmark summary errors for representative spins.
- `ligo`: illustrative overtone lifetime ratios used in the manuscript table.

All quantities use the conventions stated in the manuscript. In particular, Schwarzschild QNM values are in `M=1` units and the fundamental damping rate calibrates `Lambda`.

## Figure Outputs

Running `scripts/generate_prd_v2_figures.py` writes:

- `figures/fig1_strip.pdf` and `.png`
- `figures/fig2_qnm.pdf` and `.png`
- `figures/fig3_slepian.pdf` and `.png`
- `figures/fig4_kerr.pdf` and `.png`

The PDF versions are the intended manuscript figures.

## Citation

If archived on Zenodo, cite the generated DOI in the manuscript Data availability and Code availability statements.

Suggested wording before DOI assignment:

```text
The data and scripts used to generate the manuscript figures are available at [repository URL]. A DOI will be provided upon publication/archive release.
```

Suggested wording after DOI assignment:

```text
The data and scripts used to generate the manuscript figures are available at [Zenodo DOI].
```

