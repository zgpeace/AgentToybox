# AI Infrastructure · One Hour a Day

**每天 60 分钟，365 天完成四件作品。先测延迟、质量和成本，再优化推理、部署服务和验证训练恢复。**

A community study track for systems engineers. Start with a CPU simulation, then build inference benchmarks, profile GPU workloads, distribute training and operate serving systems. Join on any day. English and Chinese contributions are welcome.

[打开动态打卡页](https://zgpeace.github.io/ai-infra/) · [第一周](plan/Q1.md#w001) · [首个实验](labs/README.md) · [资源导航](RESOURCES.md) · [行业周报](radar/README.md) · [参与共建](CONTRIBUTING.md) · [English](EN.md)

## 今天做什么？

公开日历从 2026-12-14 到 2027-12-13，52 周加 1 天收尾，共 365 次。可按日期跟学，也可从 D001 自定进度。错过一天就接着做。

1. **10 分钟**　读本周资料中和今天有关的一段，写下预测。
2. **35 分钟**　只做当天的一件事，保存一条命令、一次测量或一张图。
3. **10 分钟**　复查结果，写出能推翻结论的一个条件。
4. **5 分钟**　用一句话打卡，记录证据和明天第一步。

### 用电脑打卡

在 Mac、Linux 或 Windows 的 Python 3.10+ 环境中运行，入门脚本只依赖标准库。

```bash
<!-- 首次使用时下载仓库，再进入课程目录。 -->
git clone https://github.com/zgpeace/AgentToybox.git
cd AgentToybox/AI-Infra
<!-- 查看最早还没有完成的任务。 -->
python3 study.py next
<!-- 先运行单个 worker 的基准实验。 -->
python3 labs/queue_lab.py
```

做完后用 `python3 study.py done 1 "我的实测或手算结论"` 记下证据。用 `python3 study.py today` 跟日历，用 `python3 study.py next` 续上未完成任务，用 `python3 study.py show 92` 跳到指定天。进度只保存在本机用户目录，不会自动上传。

### 用手机或团队打卡

直接使用 [打开动态打卡页](https://zgpeace.github.io/ai-infra/) 查看日历、计时、保存学习证据和累计进度。也可以打开下方阶段表，按日期查找。复制 [打卡模板](CHECKIN.md) 到自己的笔记或 Fork。共享计划里的复选框只作示例，个人进度不提交到主分支。团队可在自己的仓库每月建一条汇总 Issue，成员用评论记录，避免每天刷屏。

## 一年路线 · 先做能测量、能复用的实验

前四周从排队、尾延迟、并发走到流式响应。第 10 周检查答案质量，第 11 周算每次成功任务的成本。用同一组输入比较后续优化，记录速度、质量与成本的取舍。

| 阶段 | 起止日期 | 周次 | 阶段作品 |
|---|---|---|---|
| [Q1 · 推理压测、质量与成本](plan/Q1.md) | 2026-12-14 至 2027-03-14 | 1–13 | 一套可复跑的压测工具，附质量、延迟和单次成功任务成本对照表 |
| [Q2 · 推理引擎与 GPU 性能](plan/Q2.md) | 2027-03-15 至 2027-06-13 | 14–26 | 显存估算器和两套推理配置的基准报告 |
| [Q3 · 部署、监控与故障恢复](plan/Q3.md) | 2027-06-14 至 2027-09-12 | 27–39 | 一份经故障演练验证的部署与回滚手册 |
| [Q4 · 分布式训练、GRPO 与综合项目](plan/Q4.md) | 2027-09-13 至 2027-12-13 | 40–52 | 一套可复现的综合项目、技术报告与开源贡献提案 |

第 365 天集中复验。算子调优、并行策略与专项面试练习可按需从[原版专题库](https://github.com/zgpeace/AgentToybox/tree/2c7f617eb1feefd20b6fa92fef3e7cddca0784a8/AI-Infra/plan)选读。原有打卡按同一任务迁移，详见[记录说明](CHECKIN.md)。

## 实验和协作

把原有的 RAG、Agent 和强化学习经验当作负载。用带证据的问答衡量质量，用 GRPO 采样观察不同长度的任务如何拖慢同步训练。每一阶段先做可质疑的基线，再做单变量对照。

- 公开基准要说明硬件、模型版本、负载、样本量和失败请求。明确区分模拟、论文引用和本机实测。
- 每周从 [行业周报](radar/README.md) 选至多一条新变化，判断它影响哪项已有结论。如果没有变化值得复跑，继续原计划。
- 贡献入口见 [共建说明](CONTRIBUTING.md)。欢迎实验、修订、翻译、实测和持续认领专题。首次内容由 AI 辅助编写，欢迎复核。
