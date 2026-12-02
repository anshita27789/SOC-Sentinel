import unittest
from app import analyse

class SocSentinelTests(unittest.TestCase):
    def test_repeated_failures_create_alert(self):
        sample = "\n".join([
            "Nov 30 09:12:01 host sshd: Failed password for root from 203.0.113.20 port 1 ssh2",
            "Nov 30 09:12:08 host sshd: Failed password for root from 203.0.113.20 port 2 ssh2",
        ])
        total, failures, successes, rows, alerts = analyse(sample, threshold=2)
        self.assertEqual((total, failures, successes), (2, 2, 0))
        self.assertEqual(len(alerts), 1)
        self.assertTrue(rows[0]["alert"])

    def test_success_after_failure_is_flagged(self):
        sample = "\n".join([
            "Nov 30 09:12:01 host sshd: Failed password for root from 203.0.113.20 port 1 ssh2",
            "Nov 30 09:13:01 host sshd: Accepted publickey for analyst from 203.0.113.20 port 2 ssh2",
        ])
        _, failures, successes, rows, alerts = analyse(sample, threshold=5)
        self.assertEqual((failures, successes), (1, 1))
        self.assertTrue(rows[0]["alert"])
        self.assertEqual(len(alerts), 1)

    def test_unrelated_lines_are_counted_but_not_attributed(self):
        total, failures, successes, rows, alerts = analyse("system started\nno ssh event", threshold=3)
        self.assertEqual(total, 2)
        self.assertEqual((failures, successes, rows, alerts), (0, 0, [], []))

    def test_threshold_is_respected(self):
        sample = "\n".join([
            "Nov 30 09:12:01 host sshd: Failed password for root from 203.0.113.20 port 1 ssh2",
            "Nov 30 09:12:08 host sshd: Failed password for root from 203.0.113.20 port 2 ssh2",
        ])
        self.assertEqual(analyse(sample, threshold=3)[4], [])

if __name__ == "__main__":
    unittest.main()
