"""用同一组模拟变更单比较执行与人审时间。只模拟决策，不执行任何外部动作。"""
from dataclasses import dataclass
from math import ceil
from heapq import heappop, heappush
from statistics import mean
from argparse import ArgumentParser


@dataclass(frozen=True)
class Ticket:
    key: str
    work: int = 6          # 模拟机器处理分钟
    action: str = "draft"
    verified: bool = True  # 独立验收器给出的结果
    minutes_left: int = 90 # 允许的端到端时长


def workload(mode):
    """所有任务都在 0 分钟到达。混合组有缺证据、敏感请求与未知动作。"""
    if mode not in ("baseline", "mixed"):
        raise ValueError("unknown workload")
    changes = {} if mode == "baseline" else {
        3: dict(verified=False),
        6: dict(action="request_release"),
        9: dict(action="unknown"),
        12: dict(work=12, minutes_left=40),
    }
    return [Ticket(f"T{i:02d}", **changes.get(i, {})) for i in range(1, 16)]


def policy(ticket):
    """外部规则只允许准备草稿。敏感操作进入审批队列，本次实验不代替审批。"""
    if ticket.action == "request_release":
        return "pending"
    if ticket.action != "draft":
        return "blocked"
    return "ready" if ticket.verified else "rework"


def replay(tickets, workers, review=2, exceptions_only=False):
    """离散事件模拟。普通工单可以全量人审，也可以在通过检查后自动验收草稿。"""
    if workers < 1 or review < 1 or not tickets:
        raise ValueError("need positive capacities and at least one ticket")
    if len({j.key for j in tickets}) != len(tickets):
        raise ValueError("duplicate id")
    # 先给最早空闲的执行槽分配任务。相同时间按槽位编号稳定排序。
    slots = [(0, k) for k in range(workers)]
    finishes = []
    for i, j in enumerate(tickets):
        if j.work <= 0:
            raise ValueError("invalid work")
        start, slot = heappop(slots)
        end = start + j.work
        heappush(slots, (end, slot))
        finishes.append((end, i, start, slot, j))
    # 复核顺序以实际完工为准，同一时刻按输入顺序排队。
    free = 0
    rows = []
    for end, _, start, slot, j in sorted(finishes):
        outcome = policy(j)
        inspect = not exceptions_only or outcome != "ready"
        wait = max(0, free - end) if inspect else 0
        done = end
        if inspect:
            done = free = end + wait + review
        # 人工检查只记录草稿质量或异常，不能给待审批动作放行。
        qualified = outcome == "ready" and done <= j.minutes_left
        rows.append(dict(id=j.key, worker=slot, start=start, end=end, wait=wait,
                         done=done, status=outcome, qualified=qualified,
                         review=review if inspect else 0, cost=2*j.work))
    return rows


def metrics(rows):
    """以最后一个处置结果为截止点，分母包含所有尝试。费用单位为模拟的分。"""
    elapsed = max(r["done"] for r in rows)
    good = sum(r["qualified"] for r in rows)
    cost = sum(r["cost"] for r in rows)
    return dict(
        machine=max(r["end"] for r in rows), elapsed=elapsed,
        p95=sorted(r["done"] for r in rows)[ceil(.95*len(rows))-1],
        human=sum(r["review"] for r in rows),
        mean_wait=round(mean(r["wait"] for r in rows), 2),
        good=good, good_per_hour=round(good*60/elapsed, 2),
        cost_per_good=round(cost/good, 2) if good else None,
        pending=sum(r["status"] == "pending" for r in rows),
        blocked=sum(r["status"] == "blocked" for r in rows),
        rework=sum(r["status"] == "rework" for r in rows),
    )


def compare(mode="baseline", review=2, exceptions_only=False):
    jobs = workload(mode)
    return {n: metrics(replay(jobs, n, review, exceptions_only)) for n in (1, 3, 5)}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["baseline", "mixed"], default="baseline")
    parser.add_argument("--review", type=int, default=2, help="每单复核分钟数，正整数")
    parser.add_argument("--exceptions-only", action="store_true", help="仅人工检查异常单")
    args = parser.parse_args()
    if args.review < 1:
        parser.error("复核时间须为正整数")
    for count, result in compare(args.mode, args.review, args.exceptions_only).items():
        print(count, result)
