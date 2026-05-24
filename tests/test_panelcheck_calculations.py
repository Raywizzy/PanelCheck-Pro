import unittest

from src.panelcheck_calculations import (
    Circuit,
    PanelInput,
    analyze_panel,
    circuit_current_a,
    sample_panel,
)


class PanelCheckCalculationTests(unittest.TestCase):
    def test_sample_panel_metrics(self):
        result = analyze_panel(sample_panel())

        self.assertEqual(result.total_connected_w, 22800)
        self.assertGreater(result.spare_capacity_a, 0)
        self.assertGreater(result.phase_imbalance_percent, 0)
        self.assertEqual(result.overloaded_circuits, ("Compressor",))

    def test_circuit_current(self):
        current = circuit_current_a(Circuit("Load", "L1", 10, 2300, 100), 230)

        self.assertEqual(current, 10)

    def test_invalid_phase_is_rejected(self):
        panel = PanelInput((Circuit("Bad", "L4", 10, 1000, 100),), 230, 63, 100)

        with self.assertRaisesRegex(ValueError, "phase"):
            analyze_panel(panel)

    def test_capacity_warning_when_overloaded(self):
        panel = PanelInput((Circuit("Heater", "L1", 40, 20000, 100),), 230, 40, 100)
        result = analyze_panel(panel)

        self.assertLess(result.spare_capacity_a, 0)
        self.assertTrue(any("main breaker" in warning for warning in result.warnings))


if __name__ == "__main__":
    unittest.main()
