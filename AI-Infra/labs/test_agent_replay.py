"""回放实验的验收样例，使用 python3 -m unittest discover -s labs 运行。"""
import unittest
from agent_replay import Ticket, compare, metrics, policy, replay, workload


class ReplayTests(unittest.TestCase):
    def test_human_bottleneck(self):
        results = compare()
        self.assertEqual([r["elapsed"] for r in results.values()], [92, 36, 36])
        self.assertEqual([r["machine"] for r in results.values()], [90, 30, 18])
        self.assertEqual([r["good"] for r in results.values()], [14, 15, 15])
        self.assertEqual([r["human"] for r in results.values()], [30, 30, 30])

    def test_default_deny(self):
        self.assertEqual(policy(Ticket("u", action="other")), "blocked")
        self.assertEqual(policy(Ticket("p", action="request_release")), "pending")
        self.assertEqual(policy(Ticket("t", verified=False)), "rework")

    def test_mixed_flow(self):
        rows = replay(workload("mixed"), 5, exceptions_only=True)
        self.assertTrue(all(not r["qualified"] for r in rows if r["status"] != "ready"))
        summary = metrics(rows)
        self.assertEqual(summary["blocked"], 1)
        self.assertEqual(summary["pending"], 1)
        self.assertEqual(summary["rework"], 1)
        self.assertEqual(summary["human"], 6)

    def test_zero_good(self):
        self.assertIsNone(metrics(replay([Ticket("x", verified=False)], 1))["cost_per_good"])

    def test_invalid(self):
        for jobs in ([], [Ticket("a"), Ticket("a")], [Ticket("x", work=0)]):
            with self.assertRaises(ValueError):
                replay(jobs, 1)

    def test_finish_order(self):
        rows = replay([Ticket("slow", 8), Ticket("fast", 2)], 2)
        self.assertEqual([r["id"] for r in rows], ["fast", "slow"])
        self.assertEqual([r["done"] for r in rows], [4, 10])
