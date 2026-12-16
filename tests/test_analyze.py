import json
from pathlib import Path
import unittest
from tools.analyze_fixture import analyze

ROOT = Path(__file__).resolve().parents[1]

class AnalyzeTests(unittest.TestCase):
    def setUp(self):
        self.events = json.loads((ROOT / "fixtures/lab-events.json").read_text(encoding="utf-8"))

    def test_fixture(self):
        self.assertEqual({r["signal"] for r in analyze(self.events)}, {"unexpected_backup_access_check", "rc4_service_diversity", "failed_kerberos_logon"})

    def test_no_duplicate_service_inflation(self):
        self.assertEqual(analyze([self.events[1]] * 5), [])

    def test_aes_only(self):
        event = dict(self.events[1], encryption="0x12")
        self.assertEqual(analyze([event], 1), [])

    def test_reject_live_records(self):
        with self.assertRaises(ValueError):
            analyze([dict(self.events[0], synthetic=False)])

    def test_threshold(self):
        self.assertNotIn("rc4_service_diversity", [r["signal"] for r in analyze(self.events, 4)])

    def test_reject_naive_time(self):
        with self.assertRaises(ValueError):
            analyze([dict(self.events[0], timestamp="2026-01-01T00:00:00")])

    def test_failed_access(self):
        self.assertEqual(analyze([dict(self.events[0], result="denied")]), [])
