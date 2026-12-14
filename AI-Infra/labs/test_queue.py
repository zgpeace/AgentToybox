import unittest
from queue_lab import percentile, simulate


class QueueTest(unittest.TestCase):
    def test_hand_calculation(self):
        rows = simulate([60, 8, 8])
        self.assertEqual([r['finish'] for r in rows], [60, 68, 76])
        self.assertEqual([r['wait'] for r in rows], [0, 50, 48])

    def test_nearest_rank(self):
        self.assertEqual(percentile([1, 3, 2, 4], 50), 2)
        self.assertEqual(percentile([8]*19+[60], 95), 8)

    def test_reordering_matters(self):
        def p(service, workers):
            return percentile([r['latency'] for r in simulate(service,workers)],95)
        self.assertEqual(p([60]+[8]*19, 1), 58)
        self.assertEqual(p([60]+[8]*19, 2), 8)
        self.assertEqual(p([8]*19+[60], 1), 8)

    def test_invariants(self):
        for n in (1,2,5):
            for r in simulate([9,0,6,8,31,2],n,2):
                self.assertGreaterEqual(r['wait'],0)
                self.assertEqual(r['latency'], r['wait']+r['service'])

    def test_invalid_input(self):
        for args in [([],1,1),([1],0,1),([1],1,-1),([-5],1,1)]:
            with self.assertRaises(ValueError):
                simulate(*args)
        for values,p in [([],95),([1],0),([3],110)]:
            with self.assertRaises(ValueError):
                percentile(values,p)
