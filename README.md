# cooltools

cooltools calculates coverage, expected contacts and insulation scores from Hi-C and Micro-C contact maps.

cooltools is developed by the [cooltools project](https://cooltools.readthedocs.io/). [TAFFISH](https://taffish.com) maintains this package and its container images.

> If you find TAFFISH useful in your research, please [cite our paper](https://doi.org/10.1093/bioinformatics/btag825).

**TAFFISH Tool** · `cooltools` · `0.7.1-r2`

📖 **Usage guide** — See how to install and use this version on [TAFFISH Hub](https://taffish.github.io/en/apps/cooltools/0.7.1-r2/).\
📦 **Container images** — Available on [Docker Hub](https://hub.docker.com/r/taffish/cooltools) and [GHCR](https://github.com/taffish/cooltools/pkgs/container/cooltools).

**[Installation](#installation) · [Quick Start](#quick-start) · [Usage](#usage) · [Inputs and Outputs](#inputs-and-outputs) · [Technical Details](#technical-details) · [Citation](#license-and-citation)**

## What's Included

**cooltools 0.7.1** provides `cooltools` for analysis and `cooler` for matrix files. Choose the executable after the launcher and follow it with a subcommand, such as `cooltools coverage`. Use `python` for **Python 3.10.20** scripts with `import cooltools`.

## Installation

New to TAFFISH? [Install TAFFISH](https://github.com/taffish/taffish-docs/blob/main/en/quick-start.en.md#install-taffish) and prepare a supported container backend first.

Container platforms: `linux/amd64`, `linux/arm64`.

```sh
taf update
taf install cooltools 0.7.1-r2
```

## Quick Start

Place the single-resolution Cooler contact matrix `sample.cool` in your working directory.

```sh
taf-cooltools-v0.7.1-r2 cooltools coverage --ignore-diags 0 sample.cool -o sample.coverage.tsv
```

Open `sample.coverage.tsv` to inspect raw contact coverage by bin.

## Usage

Show TAFFISH package help:

```sh
taf-cooltools --help
```

Show upstream cooltools help or version:

```sh
taf-cooltools -- --help
taf-cooltools -- --version
taf-cooltools cooltools coverage --help
```

Run the default upstream command:

```sh
taf-cooltools cooltools coverage --ignore-diags 0 sample.cool -o sample.coverage.tsv
```

Because TAFFISH command mode is enabled, commands inside the same container can
also be called directly:

```sh
taf-cooltools cooler info sample.cool
taf-cooltools python -c '"import cooltools; print(cooltools.__version__)"'
```

For cooltools subcommands, prefer `taf-cooltools cooltools <subcommand> ...`.
Do not write `taf-cooltools coverage ...`, because `coverage` is a cooltools
subcommand, not a standalone executable in the container. For default-command
options that begin with `-`, put `--` before them so the TAFFISH wrapper passes
the option to upstream `cooltools`.

### Common Workflows

Calculate raw bin coverage from a cooler:

```sh
taf-cooltools cooltools coverage --ignore-diags 0 sample.cool -o sample.coverage.tsv
```

Calculate cis expected contacts:

```sh
taf-cooltools cooltools expected-cis \
  sample.mcool::resolutions/10000 \
  -o sample.expected-cis.tsv
```

Calculate insulation scores:

```sh
taf-cooltools cooltools insulation \
  sample.cool \
  100000 \
  -o sample.insulation.tsv
```

Create fixed-width genome bins from chrom sizes:

```sh
taf-cooltools cooltools genome binnify --all-names chrom.sizes 10000 > bins.bed
```

Run a Python API check:

```sh
taf-cooltools python -c '"import cooltools, cooler; print(cooltools.__version__)"'
```

### Documentation

- Official documentation: <https://cooltools.readthedocs.io/>
- CLI reference: <https://cooltools.readthedocs.io/en/latest/cli.html>
- Upstream repository: <https://github.com/open2c/cooltools>

### TAFFISH help

```sh
taf-cooltools-v0.7.1-r2 --help
```

See [this release on TAFFISH Hub](https://taffish.github.io/en/apps/cooltools/0.7.1-r2/) for the original help and, where available, structured guides, parameters and command previews.

## Inputs and Outputs

Cooltools expects contact matrices in `.cool` or `.mcool` format. Multi-resolution
coolers use the standard cooler group syntax, for example
`sample.mcool::resolutions/10000`.

Depending on the subcommand, additional inputs may include BED/view files,
chrom-size tables, FASTA files, expected tables, phasing tracks, or feature
tables. Outputs are subcommand-specific TSV, BED-like, BEDPE-like, bigWig, or
cooler table updates.

## Technical Details

Release: [v0.7.1-r2](https://github.com/taffish/cooltools/tree/v0.7.1-r2) · [Package manifest](https://github.com/taffish/cooltools/blob/cd1bf704b121f500b27c4e04e04b8794b4198c66/taffish.toml) · Image: `ghcr.io/taffish/cooltools:0.7.1-r2`

<details>
<summary>Package overview</summary>

TAFFISH wrapper for [cooltools](https://github.com/open2c/cooltools) 0.7.1,
the Open2C command-line and Python toolkit for analyzing Hi-C and Micro-C
contact maps stored in `.cool` / `.mcool` format.

</details>

<details>
<summary>Package Identity</summary>

- name: `cooltools`
- command: `taf-cooltools`
- kind: `tool`
- TAFFISH version: `0.7.1-r2`
- container image: `ghcr.io/taffish/cooltools:0.7.1-r2`
- upstream: `open2c/cooltools` tag `v0.7.1`
- runtime: Python 3.10
- app license: Apache-2.0
- upstream license: MIT

</details>

<details>
<summary>What Is Included</summary>

The image installs cooltools 0.7.1 from the PyPI source distribution with a
verified SHA256 checksum. The runtime includes the upstream `cooltools` CLI,
the `cooler` CLI, and the Python libraries needed by cooltools, including
cooler, bioframe, NumPy, pandas, SciPy, scikit-learn, scikit-image, numba,
matplotlib, click, joblib, and multiprocess.

The packaged upstream command surface includes:

- `coverage`
- `expected-cis`, `expected-trans`
- `insulation`
- `eigs-cis`, `eigs-trans`
- `saddle`
- `dots`
- `pileup`
- `virtual4c`
- `random-sample`
- `rearrange`
- `genome binnify`, `genome digest`, `genome gc`, `genome fetch-chromsizes`,
  `genome genecov`

A tiny synthetic `.cool` generator is installed at
`/opt/cooltools/share/testdata/cooltools_smoke.py` for smoke validation and
debugging examples.

</details>

<details>
<summary>Boundaries</summary>

r2 is an offline cooltools analysis runtime once user input files exist. It
does not map sequencing reads, create `.pairs` files, build `.cool` files from
alignments, convert `.hic` files, call an end-to-end Hi-C pipeline, or provide
an interactive visualization service. Pair generation, matrix construction,
large workflow orchestration, and visualization remain separate tool apps or
flows.

The upstream `cooltools genome fetch-chromsizes` and `cooltools genome genecov`
helpers can fetch information from public genome resources. They are included
because they are part of the upstream CLI, but production workflows that must be
offline should pass already prepared chrom-size, BED, FASTA, and annotation
files instead.

Some analyses require balanced coolers and a `weight` column. The app does not
silently balance user data; prepare or balance coolers explicitly with cooler or
your chosen Hi-C workflow before running those subcommands. For raw/unbalanced
coverage calculations, pass an explicit upstream setting such as
`--ignore-diags 0`, as shown above.

The smoke tests generate a tiny synthetic `.cool` file and validate command
availability, Python imports, `cooler info`, `cooltools coverage`, and
`cooltools genome binnify`. They verify the packaged runtime and a minimal real
data path, not biological correctness on production Hi-C datasets.

</details>

<details>
<summary>Platform Notes</summary>

Native `linux/amd64` and `linux/arm64` builds are intended. The image uses a
Python 3.10 virtual environment and fixed major numerical dependencies to avoid
drift from future NumPy/pandas releases. No GPU, device, service, or special
container runtime arguments are required. Release `0.7.1-r2` keeps upstream
cooltools 0.7.1 unchanged and adds the missing TBB runtime library needed by
amd64 Python wheels during dynamic-library validation.

</details>

## License and Citation

TAFFISH packaging: `Apache-2.0`.

Upstream license information: MIT.

### Citation

Open2C, Abdennur N, Abraham S, Fudenberg G, Flyamer IM, Galitsyna AA,
Goloborodko A, Imakaev M, Oksuz BA, Venev SV. Cooltools: enabling
high-resolution Hi-C analysis in Python. bioRxiv (2022).
doi: `10.1101/2022.10.31.514564`.

### Citing TAFFISH

Han K et al. [TAFFISH: shell-native command-level reproducibility for bioinformatics](https://doi.org/10.1093/bioinformatics/btag825). *Bioinformatics*. 2026;42(12):btag825.
