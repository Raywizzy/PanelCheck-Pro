#!/usr/bin/env python3
"""Export sample PanelCheck report."""

from pathlib import Path

from src.panelcheck_reports import export_sample_report


def main() -> None:
    print(export_sample_report(Path("reports/sample_panel_report.csv")))


if __name__ == "__main__":
    main()
