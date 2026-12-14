"""Deterministic FIFO simulation. Units: milliseconds. No network or GPU."""
import argparse
import heapq
import math


def percentile(values, p):
    if not values or not 0 < p <= 100:
        raise ValueError("need samples and 0 < p <= 100")
    return sorted(values)[math.ceil(len(values) * p / 100) - 1]


def simulate(service, workers=1, interval=10):
    if workers < 1 or interval < 0 or not service or min(service) < 0:
        raise ValueError("need workers, nonempty durations and nonnegative times")
    free = [(0, i) for i in range(workers)]
    rows = []
    for i, duration in enumerate(service):
        arrival = i * interval
        ready, worker = heapq.heappop(free)
        start = max(arrival, ready)
        end = start + duration
        heapq.heappush(free, (end, worker))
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
    durations = [8] * 20
    durations[-1 if a.slow_last else 0] = 60
    rows = simulate(durations, a.workers, a.interval)
    print("Simulation (ms)")
    print(" ".join(f"{v:>8}" for v in rows[0]))
    for row in rows:
        print(" ".join(f"{v:8}" for v in row.values()))
    latency = [r['latency'] for r in rows]
    print(f"n={len(rows)}  p50={percentile(latency,50)}  p95={percentile(latency,95)}  max={max(latency)} ms")
