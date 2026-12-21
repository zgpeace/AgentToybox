# AI Infra 180 天 · 多 Agent 协作与安全

**一个人能复核多少个 Agent 的工作？** 从一次请求的等待时间出发，编排多个角色，用真实测试验收结果，再逐步加入权限、审批、监控和恢复。每天 60 分钟，180 道独立编程题、24 个互动实验和 6 件阶段作品。

用同一批 15 张模拟工单，比较 1、3、5 个 Agent。最后交付一个可复现的 Agent Control Plane 教学原型，说明什么时候应该增加并发，什么时候应该先减少人审积压。[查看项目与验收标准](PROJECT.md) · [直接运行回放实验](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M1.ipynb#scrollTo=project-replay)

[打开动态打卡页](https://zgpeace.github.io/ai-infra/) · [第一周](plan/M1.md#w001) · [首个 AI 实验](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M1.ipynb#scrollTo=D001-lesson) · [资源导航](RESOURCES.md) · [行业周报](radar/README.md) · [参与共建](CONTRIBUTING.md) · [English](EN.md)

## 2026 年 12 月 22 日课程更新

D001–D010 沿用原题，D011 起按新路线学习。原有打卡和笔记按编号保留。已学过旧版后续内容的同学，可以在原记录下追加本次结果。原版 GPU、推理引擎、分布式训练和强化学习的实验仍可从[选修目录](RESOURCES.md#选修)进入。

## 共学博客

- 2026-12-17 · [我把 P95 从 58ms 降到 8ms，怎么反而更晚跑完了？](articles/2026-12-17-ai-infra-p95/README.md) · [动手试一试](https://zgpeace.github.io/ai-infra/#D008)
- 2026-12-15 · [旧版路线与打卡指南](articles/2026-12-15-ai-infra-180/AI-Infra-180-Guide.md)

## 从哪一天开始

- **第一次学**　从 [D001 · 把提示词变成编号](https://zgpeace.github.io/ai-infra/materials.html#D001) 开始。主线仅需 Python 3.10+ 标准库，无需显卡、模型下载或 API 密钥。
- **已经做过排队实验**　直接做 [D008 · 同一组延迟为何有两个 P95](https://zgpeace.github.io/ai-infra/materials.html#D008)。先预测 20 条请求中只有一条很慢时的 P95，再把下图中的慢请求数调到 2。原来的 [排队模拟器](labs/README.md) 仍可复跑。
- **想训练一个模型**　先跑 [169 个参数的语言模型](labs/tiny_lm.md)。在 CPU 上训练、恢复、评估困惑度、测量生成延迟，再把这个负载放入后续实验。

[![把慢请求从一条改为两条，观察 P95](figures/W002.svg)](https://zgpeace.github.io/ai-infra/materials.html#D008)

图中直接给定的是延迟样本，19 条 8 ms、1 条 60 ms。按最近秩法 P95 为 8 ms，按线性插值为 10.6 ms。若慢请求排在单个 worker 的队首，后面的请求也会等待，延迟分布会改变。

- **想先体验新的方向**　从 [D011 · 重建等待队列](https://zgpeace.github.io/ai-infra/#D011)、[D031 · 定义工单](https://zgpeace.github.io/ai-infra/#D031) 或 [D121 · 分开内容和指令](https://zgpeace.github.io/ai-infra/#D121) 进入，再回到个人进度。

## 六个阶段，六件作品

公开日历从 2026-12-14 到 2027-06-11。每阶段包含四个 7 天单元和 2 天作品验收。日期与任务编号固定，进度可以自由安排。

| 阶段 | 任务 | 日期 | 作品 | 实验册 |
|---|---|---|---|---|
| [M1 · 推理、排队与并发调度](plan/M1.md) | D001–D030 | 2026-12-14 至 2027-01-12 | 工单调度器 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M1.ipynb) |
| [M2 · 多 Agent 编排与协作](plan/M2.md) | D031–D060 | 2027-01-13 至 2027-02-11 | 多 Agent 协调器 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M2.ipynb) |
| [M3 · Agent 评测与可观测性](plan/M3.md) | D061–D090 | 2027-02-12 至 2027-03-13 | 评测与成本看板 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M3.ipynb) |
| [M4 · 身份、权限与隔离](plan/M4.md) | D091–D120 | 2027-03-14 至 2027-04-12 | 权限决策与审计报告 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M4.ipynb) |
| [M5 · AI 安全防御与恢复](plan/M5.md) | D121–D150 | 2027-04-13 至 2027-05-12 | 工单防御演练报告 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M5.ipynb) |
| [M6 · Agent 控制平面实战](plan/M6.md) | D151–D180 | 2027-05-13 至 2027-06-11 | 控制平面原型与复现报告 | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M6.ipynb) |

## 每天一小时

| 时间 | 做什么 | 留下什么 |
|---|---|---|
| 0–10 分钟 | 看当天图解，拖动本周实验的参数 | 一句带方向或数字的预测 |
| 10–45 分钟 | 在 Colab 或下载的 .py 中实现一个函数 | 一段可独立运行的代码 |
| 45–55 分钟 | 跑基础断言，增加一个失败用例，时间充裕再做进阶 | 实际输出、差异和原因 |
| 55–60 分钟 | 填写打卡，区分队列模拟、模型实测与人工计时 | 一条可复查的证据 |

在 Colab 保存副本，按 D 编号搜索。每天有练习、测试、参考解三格，可以独立运行。请先替换练习里的 `raise NotImplementedError`。参考解单独运行，不会覆盖作业。每册末尾有同一份工单回放器与不同的观察任务。另有可选的 Hugging Face Transformers 小模型实验，需另装依赖。

**用 AI 辅助练习**　把题目和自己的代码交给助手，要求它先给一个能暴露错误的最小输入。自己预测结果、修复并复跑后，再让它解释复杂度和适用边界。不要提交密钥或私有日志。

## 本地练习与打卡

```bash
git clone https://github.com/zgpeace/AgentToybox.git
cd AgentToybox/AI-Infra
python3 study.py next
python3 study.py show 4
python3 labs/course.py start 4
python3 labs/course.py demo 4
python3 labs/agent_replay.py
python3 labs/tiny_lm.py
```

`start` 将骨架和测试打印到终端，可复制到新文件。`demo` 打印并运行参考解。查看日历用 `python3 study.py today`，学习后用 `python3 study.py done 4 "写下自己的预测、结果与反例"`。本地脚本和[网页打卡](https://zgpeace.github.io/ai-infra/)各自保存记录，换设备前导出备份。详见[打卡说明](CHECKIN.md)。

## 每次交付都回答三个问题

1. **并发是否值得增加？** 用同一批工单作对照，计算单位时间通过验收的件数，记录重试、等待和人类复核分钟。
2. **哪条决策必须留给人？** 草稿可自动检查，涉及发布、外发或权限变更的模拟请求转独立审批，未知操作默认拒绝。
3. **出现问题如何恢复？** 保留最少必要的审计证据，演练暂停、撤权与恢复。模拟通过只代表练习条件成立。

## 跟进上游变化

[技术对照与复验](RESOURCES.md)按 24 个单元提供资料，每次只改变一项设置。先锁定版本、模型、硬件与负载，再决定是否采纳[行业周报](radar/README.md)里的优化。图表使用教学参数。容量估算、CPU 模拟和上游发布的结果不能代替真机基准。

[改版前的完整课程](https://github.com/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/README.md)、[更早的课程与示例](https://github.com/zgpeace/AgentToybox/tree/6031aff02a0be3bf9a2f67cafe84741c9625600c/AI-Infra)以及[原版专题库](https://github.com/zgpeace/AgentToybox/tree/2c7f617eb1feefd20b6fa92fef3e7cddca0784a8/AI-Infra/plan)仍可查阅。历史笔记按编号保留，建议在原记录中另起一段写新版实验。欢迎[贡献](CONTRIBUTING.md)真机数据、反例和翻译。课程由 AI 辅助编写。
