import csv
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.panelcheck_reports import export_sample_report


class PanelCheckReportTests(unittest.TestCase):
    def test_export_sample_report(self):
        with TemporaryDirectory() as temp_dir:
            output = export_sample_report(Path(temp_dir) / "panel.csv")
            with output.open(newline="", encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["overloaded_circuits"], "Compressor")


if __name__ == "__main__":
    unittest.main()
