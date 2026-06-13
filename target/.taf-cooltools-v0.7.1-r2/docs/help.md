cooltools 0.7.1-r2 - TAFFISH tool app

Usage:
  taf-cooltools --help
  taf-cooltools -- --help
  taf-cooltools -- --version
  taf-cooltools cooltools coverage --ignore-diags 0 sample.cool -o coverage.tsv
  taf-cooltools cooltools expected-cis sample.mcool::resolutions/10000 -o expected.tsv
  taf-cooltools cooltools insulation sample.cool 100000 -o insulation.tsv

Command mode:
  taf-cooltools cooltools <subcommand> ...
  taf-cooltools cooler <subcommand> ...
  taf-cooltools python -c '"import cooltools; print(cooltools.__version__)"'

The wrapper default command is upstream cooltools. Use -- before option-leading
default-command arguments, for example taf-cooltools -- --help. For cooltools
subcommands, prefer taf-cooltools cooltools <subcommand> ... so the subcommand
is passed to the upstream CLI inside the container.

Included command surface:
  cooltools coverage
  cooltools expected-cis
  cooltools expected-trans
  cooltools insulation
  cooltools eigs-cis
  cooltools eigs-trans
  cooltools saddle
  cooltools dots
  cooltools pileup
  cooltools virtual4c
  cooltools random-sample
  cooltools rearrange
  cooltools genome binnify|digest|gc|fetch-chromsizes|genecov

Inputs:
  cooltools analyzes Hi-C or Micro-C contact maps stored as .cool or .mcool
  files. Some subcommands also need BED/view files, expected tables, phasing
  tracks, chrom sizes, FASTA files, or feature tables.

Outputs:
  Outputs are subcommand-specific TSV, BED-like, BEDPE-like, bigWig, or cooler
  tables. The app also exposes the cooler CLI and Python runtime for inspection
  and small helper operations.

Boundaries:
  This app does not map reads, create pairs files, convert .hic files, or host a
  visualization service. Use separate tools such as pairtools, cooler, Juicer,
  HiCExplorer, or HiGlass where appropriate.

  Normal analysis is offline once input files exist. The upstream genome
  fetch-chromsizes and genecov helpers may contact public genome resources; do
  not rely on those in offline or index smoke contexts unless the needed files
  are already provided.

  Some analyses require balanced coolers and a weight column. For raw or tiny
  unbalanced coolers, pass explicit upstream options such as --ignore-diags for
  coverage.

Docs:
  Official docs: https://cooltools.readthedocs.io/
  CLI reference: https://cooltools.readthedocs.io/en/latest/cli.html
