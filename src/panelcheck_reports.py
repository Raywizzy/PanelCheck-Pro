"""CSV report helpers for PanelCheck Pro."""

from __future__ import annotations

import csv
from pathlib import Path

from .panelcheck_calculations import analyze_panel, result_as_dict, sample_panel


FIELDNAMES = [
    "total_connected_w",
    "demand_load_w",
    "total_demand_a",
    "spare_capacity_a",
    "panel_load_percent",
    "phase_imbalance_percent",
    "overloaded_circuits",
    "warnings",
]


def export_sample_report(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    row = result_as_dict(analyze_panel(sample_panel()))
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerow(row)
    return path
