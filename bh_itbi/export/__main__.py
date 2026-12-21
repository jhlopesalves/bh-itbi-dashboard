"""Command line entry point: ``python -m bh_itbi.export``."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

from bh_itbi.config import AUDIT_EVIDENCE_DIR, ROOT
from bh_itbi.data import DataError, load_transactions
from bh_itbi.export.build import export_figures
from bh_itbi.models import load_models


def run_export_cli(argv: list[str] | None = None) -> int:
    """Export from the prepared cache and the committed audit evidence."""
    parser = argparse.ArgumentParser(prog="python -m bh_itbi.export", description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "web", help="output directory")
    arguments = parser.parse_args(argv)
    try:
        frame = load_transactions(allow_prepare=False)
    except DataError as error:
        parser.exit(1, f"{error}\nRun python main.py prepare first.\n")
    models = load_models()
    if models is None:
        parser.exit(1, "Prepared models are missing. Run python main.py prepare first.\n")
    index = pd.read_csv(AUDIT_EVIDENCE_DIR / "index_trajectories.csv")
    export_figures(frame, models, index, arguments.output)
    for path in sorted(arguments.output.iterdir()):
        print(f"{path.name}\t{path.stat().st_size}")
    return 0


if __name__ == "__main__":
    sys.exit(run_export_cli())
