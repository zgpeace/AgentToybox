# AI Infra 180 Days Challenge · 图解与编程实战

**用 Python 从一个词元写到一次模型发布。每天一小时，180 道独立编程题、24 个可调参数的图解实验，每 30 天交付一件作品。**

A community study track for systems engineers. Start with a tokenizer, then build inference benchmarks, profile GPU workloads, distribute training and operate serving systems. Join on any day. English and Chinese contributions are welcome.

[打开动态打卡页](https://zgpeace.github.io/ai-infra/) · [第一周](plan/M1.md#w001) · [首个 AI 实验](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M1.ipynb#scrollTo=D001-lesson) · [资源导航](RESOURCES.md) · [行业周报](radar/README.md) · [参与共建](CONTRIBUTING.md) · [English](EN.md)

## 共学博客

- 2026-12-17 · [我把 P95 从 58ms 降到 8ms，怎么反而更晚跑完了？](articles/2026-12-17-ai-infra-p95/README.md) · [动手试一试](https://zgpeace.github.io/ai-infra/#D008)
- 2026-12-15 · [180 天学习计划与打卡指南](articles/2026-12-15-ai-infra-180/AI-Infra-180-Guide.md)

## 从哪一天开始

- **第一次学**　从 [D001 · 把提示词变成编号](https://zgpeace.github.io/ai-infra/materials.html#D001) 开始。主线仅需 Python 3.10+ 标准库，无需显卡、模型下载或 API 密钥。
- **已经做过排队实验**　直接做 [D008 · 同一组延迟为何有两个 P95](https://zgpeace.github.io/ai-infra/materials.html#D008)。先预测 20 条请求中只有一条很慢时的 P95，再把下图中的慢请求数调到 2。原来的 [排队模拟器](labs/README.md) 仍可复跑。
- **想训练一个模型**　先跑 [169 个参数的语言模型](labs/tiny_lm.md)。在 CPU 上训练、恢复、评估困惑度、测量生成延迟，再把这个负载放入后续实验。

[![把慢请求从一条改为两条，观察 P95](figures/W002.svg)](https://zgpeace.github.io/ai-infra/materials.html#D008)

图中直接给定的是延迟样本，19 条 8 ms、1 条 60 ms。按最近秩法 P95 为 8 ms，按线性插值为 10.6 ms。若慢请求排在单个 worker 的队首，后面的请求也会等待，延迟分布会改变。

## 六个阶段，六件作品

公开日历从 2026-12-14 到 2027-06-11。每阶段依次练习读懂输入输出、独立实现、做对照实验、诊断与取舍，各 7 天。最后 2 天组合已有函数，交付可复现的作品。可按日历学习，也可从上一次进度继续。

| 阶段 | 任务 | 日期 | 作品 | 实验册 |
|---|---|---|---|---|
| [M1 · 推理压测、质量与成本](plan/M1.md) | D001–D030 | 2026-12-14 至 2027-01-12 | 单请求明细与模型选择报告 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M1.ipynb) |
| [M2 · 推理引擎与显存](plan/M2.md) | D031–D060 | 2027-01-13 至 2027-02-11 | KV 缓存估算器与推理引擎对照报告 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M2.ipynb) |
| [M3 · GPU 编程与性能分析](plan/M3.md) | D061–D090 | 2027-02-12 至 2027-03-13 | 带误差门槛和配对计时的算子报告 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M3.ipynb) |
| [M4 · 分布式训练与恢复](plan/M4.md) | D091–D120 | 2027-03-14 至 2027-04-12 | 双进程训练与断点恢复演示 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M4.ipynb) |
| [M5 · 强化学习基础设施](plan/M5.md) | D121–D150 | 2027-04-13 至 2027-05-12 | 组相对策略更新与采样审计 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M5.ipynb) |
| [M6 · 部署、可靠性与开源](plan/M6.md) | D151–D180 | 2027-05-13 至 2027-06-11 | 发布回滚演练与六项作品的复现索引 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M6.ipynb) |

## 每天一小时

| 时间 | 做什么 | 留下什么 |
|---|---|---|
| 0–10 分钟 | 看当天图解，拖动本周实验的参数 | 一句带方向或数字的预测 |
| 10–45 分钟 | 在 Colab 或下载的 .py 中实现一个函数 | 一段可独立运行的代码 |
| 45–55 分钟 | 跑基础断言，增加一个失败用例，时间充裕再做进阶 | 实际输出、差异和原因 |
| 55–60 分钟 | 填写打卡，区分模拟、CPU 实测与 GPU 实测 | 一条可复查的证据 |

在 Colab 保存副本，按 D 编号搜索。每天有练习、测试、参考解三格，可以独立运行。请先替换练习里的 `raise NotImplementedError`。参考解单独运行，不会覆盖作业。每册末尾保留可选的 Hugging Face Transformers 小模型实验，需另装依赖。

**用 AI 辅助练习**　把题目和自己的代码交给助手，要求它先给一个能暴露错误的最小输入。自己预测结果、修复并复跑后，再让它解释复杂度和适用边界。不要提交密钥或私有日志。

## 本地练习与打卡

```bash
git clone https://github.com/zgpeace/AgentToybox.git
cd AgentToybox/AI-Infra
python3 study.py next
python3 study.py show 4
python3 labs/course.py start 4
python3 labs/course.py demo 4
python3 labs/tiny_lm.py
```

`start` 将骨架和测试打印到终端，可复制到新文件。`demo` 打印并运行参考解。查看日历用 `python3 study.py today`，学习后用 `python3 study.py done 4 "写下自己的预测、结果与反例"`。本地脚本和[网页打卡](https://zgpeace.github.io/ai-infra/)各自保存记录，换设备前导出备份。详见[打卡说明](CHECKIN.md)。

## 跟进上游变化

[技术对照与复验](RESOURCES.md)按 24 个单元提供资料，每次只改变一项设置。先锁定版本、模型、硬件与负载，再决定是否采纳[行业周报](radar/README.md)里的优化。图表使用教学参数。容量估算、CPU 模拟和上游发布的结果不能代替真机基准。

上一版[课程与示例](https://github.com/zgpeace/AgentToybox/tree/6031aff02a0be3bf9a2f67cafe84741c9625600c/AI-Infra)以及[原版专题库](https://github.com/zgpeace/AgentToybox/tree/2c7f617eb1feefd20b6fa92fef3e7cddca0784a8/AI-Infra/plan)仍可查阅。历史笔记按编号保留，建议在原记录中另起一段写新版实验。欢迎[贡献](CONTRIBUTING.md)真机数据、反例和翻译。课程由 AI 辅助编写。
