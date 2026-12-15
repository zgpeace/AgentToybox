# W001 · 为什么服务只花 8 ms，请求却等了 58 ms？

一个请求每 10 ms 到达一次。20 个请求里，第一个耗时 60 ms，其他只需 8 ms。每个 worker 一次只能处理一个请求。先猜第二条请求什么时候完成，再看输出。

## 第一天的 60 分钟

- 0–10 分钟。给 arrival、wait、service、finish、latency 各写一个定义。预先猜 P95 会不会接近 8 毫秒。
- 10–25 分钟。在 AgentToybox/AI-Infra 目录运行下面的第一条命令。圈出第二条请求的到达、开始与完成时刻。
- 25–45 分钟。读 [simulate](queue_lab.py)。找到决定开始时间的那一行。手算第一条请求的等待时间和服务时间，再检查程序输出。
- 45–55 分钟。用不同语言复述“一个慢请求为什么可能拖慢后续请求”。写出等待时间为零的条件。
- 55–60 分钟。按 [打卡模板](../CHECKIN.md) 写一句证据。明天核对前三条请求的完成时刻。

## 四个固定实验

在 AI-Infra 下使用 Python 3.10+。不需要 GPU、API 密钥或第三方包。

```bash
<!-- 先运行单个 worker 的基准实验。 -->
python3 labs/queue_lab.py
<!-- 增加一个 worker，对比排队时间。 -->
python3 labs/queue_lab.py --workers 2
<!-- 保持两个 worker，把请求间隔缩短到 5 毫秒。 -->
python3 labs/queue_lab.py --workers 2 --interval 5
<!-- 恢复默认并发和到达间隔，仅把慢请求移到队尾。 -->
python3 labs/queue_lab.py --slow-last
<!-- 运行实验目录中的单元测试。 -->
python3 -m unittest discover -s labs -v
```

<details>
<summary>展开核对模拟结果与手算</summary>

| 变体 | P50 ms | P95 ms | 最大值 ms |
|---|---:|---:|---:|
| 单 worker，间隔 10 ms | 40 | 58 | 60 |
| 双 worker，间隔 10 ms | 8 | 8 | 60 |
| 双 worker，间隔 5 ms | 20 | 28 | 60 |
| 单 worker，慢请求移到最后 | 8 | 8 | 60 |

默认第 2 条请求在 10 ms 到达，60 ms 才开始，68 ms 完成，延迟为 50 + 8 = 58 ms。第 3 条在 76 ms 完成。这里的 P95 取排序后第 ⌈0.95 × 20⌉ 个，即第 19 个值。

把慢请求移到最后，P95 降到 8 ms，最大值仍然是 60 ms。小样本分位数会掩盖极端情况。请同时报告样本数、最大值和失败数。

</details>

本实验是确定性、先来先服务的排队模拟。没有真实模型、网络、抢占、批处理或 GPU 争用。不能据此预测真实服务加卡收益。

[返回第一周](../plan/Q1.md#w001) · [下一周](../plan/Q1.md#w002)
