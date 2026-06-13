#!/usr/bin/env python3
from pathlib import Path
import sys

import cooler
import pandas as pd


def main() -> None:
    outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    outdir.mkdir(parents=True, exist_ok=True)

    bins = pd.DataFrame(
        {
            "chrom": ["chr1", "chr1", "chr1", "chr1", "chr2", "chr2"],
            "start": [0, 1000, 2000, 3000, 0, 1000],
            "end": [1000, 2000, 3000, 4000, 1000, 2000],
        }
    )
    pixels = pd.DataFrame(
        {
            "bin1_id": [0, 0, 0, 1, 1, 2, 4, 4],
            "bin2_id": [0, 1, 4, 1, 2, 3, 4, 5],
            "count": [5, 2, 1, 4, 1, 3, 7, 2],
        }
    )
    chromsizes = pd.DataFrame(
        {
            "chrom": ["chr1", "chr2"],
            "length": [4000, 2000],
        }
    )

    cooler.create_cooler(
        str(outdir / "tiny.cool"),
        bins=bins,
        pixels=pixels,
        ordered=True,
        dtypes={"count": "int32"},
    )
    chromsizes.to_csv(outdir / "chrom.sizes", sep="\t", header=False, index=False)


if __name__ == "__main__":
    main()
