# W001 排队实验。用毫秒表示模拟时刻，不需要等待真实时间，也不需要 GPU。
"""Deterministic FIFO simulation. Units: milliseconds. No network or GPU."""
import argparse
import heapq
import math


# 按最近秩法计算百分位数，p 的取值范围为 (0, 100]。
def percentile(values, p):
    if not values or not 0 < p <= 100:
        raise ValueError("need samples and 0 < p <= 100")
    # 先向上取整得到排名，再减 1 转成列表下标。20 条数据的 P95 取升序第 19 条。
    return sorted(values)[math.ceil(len(values) * p / 100) - 1]


# service 按到达顺序列出各请求的处理时长。每个 worker 同时只能处理一个请求。
# interval 是相邻请求的到达间隔，设为 0 表示所有请求同时到达。
def simulate(service, workers=1, interval=10):
    if workers < 1 or interval < 0 or not service or min(service) < 0:
        raise ValueError("need workers, nonempty durations and nonnegative times")
    # 最小堆按（下次空闲时刻，worker 编号）排序。初始时刻全为 0，编号递增，已满足堆序。
    free = [(0, i) for i in range(workers)]
    rows = []
    for i, duration in enumerate(service):
        # 请求按固定节奏到达，不因上一个请求尚未完成而推迟。
        arrival = i * interval
        # 取最早空闲的 worker。空闲时刻相同时，优先使用编号较小的 worker。
        ready, worker = heapq.heappop(free)
        # 请求已到达且 worker 已空闲才能开始。默认配置下，R2 从 max(10, 60) = 60 ms 开始。
        start = max(arrival, ready)
        end = start + duration
        # 本次完成时刻就是这个 worker 下次能接单的时刻。放回堆后再分配下一条请求。
        heapq.heappush(free, (end, worker))
        # arrival 和 finish 是时刻，wait、service 和 latency 是时长。
        # R2 等待 60 − 10 = 50 ms，处理 8 ms，完成于第 68 ms，总耗时 68 − 10 = 58 ms。
        rows.append(dict(request=i+1, worker=worker, arrival=arrival,
                         wait=start-arrival, service=duration,
                         finish=end, latency=end-arrival))
    return rows


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--workers', type=int, default=1)
    p.add_argument('--interval', type=int, default=10)
    p.add_argument('--slow-last', action='store_true')
    a = p.parse_args()
    if not 1 <= a.workers <= 1000 or a.interval < 0:
        p.error("workers must be 1..1000 and interval >= 0")
    # 固定 20 条请求和处理总量。--slow-last 只把慢请求从队首移到队尾，便于对照。
    durations = [8] * 20
    durations[-1 if a.slow_last else 0] = 60
    rows = simulate(durations, a.workers, a.interval)
    print("Simulation (ms)")
    print(" ".join(f"{v:>8}" for v in rows[0]))
    for row in rows:
        print(" ".join(f"{v:8}" for v in row.values()))
    # 对每个请求的总耗时做统计。按完成时刻排序无法得到延迟分位数。
    latency = [r['latency'] for r in rows]
    print(f"n={len(rows)}  p50={percentile(latency,50)}  p95={percentile(latency,95)}  max={max(latency)} ms")
