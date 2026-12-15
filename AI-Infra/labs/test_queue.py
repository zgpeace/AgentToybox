# 排队模拟器的回归测试。先用手算结果校验，再检查不同负载下都应成立的关系。
import unittest
from queue_lab import percentile, simulate


class QueueTest(unittest.TestCase):
    # R1 在第 60 ms 完成，R2 和 R3 分别从第 60、68 ms 开始处理。
    def test_hand_calculation(self):
        rows = simulate([60, 8, 8])
        self.assertEqual([r['finish'] for r in rows], [60, 68, 76])
        self.assertEqual([r['wait'] for r in rows], [0, 50, 48])

    # 最近秩法直接选取样本值。四个数的 P50 取第 2 个，二十个数的 P95 取第 19 个。
    def test_nearest_rank(self):
        self.assertEqual(percentile([1, 3, 2, 4], 50), 2)
        self.assertEqual(percentile([8]*19+[60], 95), 8)

    # 以慢请求在队首的单 worker 为基准，分别增加 worker 和调整慢请求的位置。
    def test_reordering_matters(self):
        def p(service, workers):
            return percentile([r['latency'] for r in simulate(service,workers)],95)
        self.assertEqual(p([60]+[8]*19, 1), 58)
        self.assertEqual(p([60]+[8]*19, 2), 8)
        self.assertEqual(p([8]*19+[60], 1), 8)

    # 覆盖零耗时任务和多种 worker 数量。排队时长应非负，总延迟应等于等待加处理。
    def test_invariants(self):
        for n in (1,2,5):
            for r in simulate([9,0,6,8,31,2],n,2):
                self.assertGreaterEqual(r['wait'],0)
                self.assertEqual(r['latency'], r['wait']+r['service'])

    # 空样本、无可用 worker、负时间及越界百分位都应抛出 ValueError。
    def test_invalid_input(self):
        for args in [([],1,1),([1],0,1),([1],1,-1),([-5],1,1)]:
            with self.assertRaises(ValueError):
                simulate(*args)
        for values,p in [([],95),([1],0),([3],110)]:
            with self.assertRaises(ValueError):
                percentile(values,p)
