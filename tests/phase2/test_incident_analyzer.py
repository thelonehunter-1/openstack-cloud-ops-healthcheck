import copy
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from diagnostics.incident_analyzer import load_incident, analyze_incident


class TestIncidentAnalyzer(unittest.TestCase):

    def setUp(self):
        self.incident = load_incident(
            PROJECT_ROOT / "scenarios" / "nova_vm_error.json"
        )

    def test_detects_unhealthy_incident(self):
        report = analyze_incident(self.incident)
        self.assertEqual(report["overall_status"], "UNHEALTHY")

    def test_detects_all_three_findings(self):
        report = analyze_incident(self.incident)
        self.assertEqual(len(report["findings"]), 3)

        components = {
            finding["component"]
            for finding in report["findings"]
        }

        self.assertIn("Nova Instance", components)
        self.assertIn("Nova Compute", components)
        self.assertIn("Neutron Port", components)

    def test_root_cause_remains_unconfirmed(self):
        report = analyze_incident(self.incident)
        self.assertIn("UNCONFIRMED", report["root_cause"])

    def test_healthy_scenario(self):
        healthy = copy.deepcopy(self.incident)
        resources = healthy["affected_resources"]

        resources["instance"]["status"] = "ACTIVE"
        resources["compute_service"]["status"] = "up"
        resources["network_port"]["status"] = "ACTIVE"

        report = analyze_incident(healthy)

        self.assertEqual(report["overall_status"], "HEALTHY")
        self.assertEqual(len(report["findings"]), 1)
        self.assertEqual(report["findings"][0]["severity"], "INFO")


if __name__ == "__main__":
    unittest.main(verbosity=2)
