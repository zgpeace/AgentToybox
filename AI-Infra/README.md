# AI Infra 180 Days Challenge · 每天一小时

**每天 60 分钟，半年完成六件作品。先验证推理延迟、质量与成本，再做引擎优化、GPU 编程、分布式训练、GRPO 和服务部署。**

A community study track for systems engineers. Start with a CPU simulation, then build inference benchmarks, profile GPU workloads, distribute training and operate serving systems. Join on any day. English and Chinese contributions are welcome.

[打开动态打卡页](https://zgpeace.github.io/ai-infra/) · [第一周](plan/M1.md#w001) · [首个 AI 实验](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M1.ipynb#scrollTo=D001-lesson) · [资源导航](RESOURCES.md) · [行业周报](radar/README.md) · [参与共建](CONTRIBUTING.md) · [English](EN.md)

## 每日 AI 编程

[M1 在 Colab 打开](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M1.ipynb) · [M2 在 Colab 打开](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M2.ipynb) · [M3 在 Colab 打开](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M3.ipynb) · [M4 在 Colab 打开](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M4.ipynb) · [M5 在 Colab 打开](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M5.ipynb) · [M6 在 Colab 打开](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M6.ipynb)

在 Colab 保存副本，先运行顶部初始化格，再定位当天编号。若链接没有自动定位，用编号搜索。六本 notebook 的基础示例只需 Python 标准库，每天都包含模型代码、最小断言和独立编程题。每本末尾附 Hugging Face Transformers 选做实验，使用随机小模型，无需下载预训练权重。可下载到 Jupyter 使用。模拟、CPU 实测、GPU 实测请分列。原来的[排队实验](labs/README.md)保留作 D007 对照。

## 今天做什么？

公开日历从 2026-12-14 到 2027-06-11，共 180 天。每阶段 30 天，包含 4 个七天主题和 2 天作品验收。可按日期跟学，也可从 D001 自定进度。错过一天就接着做。

1. **10 分钟**　读本周资料中和今天有关的一段，写下预测。
2. **35 分钟**　只做当天的一件事，保存一条命令、一次测量或一张图。
3. **10 分钟**　复查结果，写出能推翻结论的一个条件。
4. **5 分钟**　用一句话打卡，记录证据和明天第一步。

### 用电脑打卡

在 Mac、Linux 或 Windows 的 Python 3.10+ 环境中运行，入门脚本只依赖标准库。

```bash
# 首次使用时下载仓库，再进入课程目录。
git clone https://github.com/zgpeace/AgentToybox.git
cd AgentToybox/AI-Infra
# 查看最早还没有完成的任务。
python3 study.py next
# 查看第一题及其 Colab 链接。
python3 study.py show 1
```

做完后用 `python3 study.py done 1 "我的实测或手算结论"` 记下证据。用 `python3 study.py today` 跟日历，用 `python3 study.py next` 续上未完成任务，用 `python3 study.py show 92` 跳到指定天。进度只保存在本机用户目录，不会自动上传。

### 用手机或团队打卡

直接使用 [打开动态打卡页](https://zgpeace.github.io/ai-infra/) 查看日历、计时、保存学习证据和累计进度。也可以打开下方阶段表，按日期查找。复制 [打卡模板](CHECKIN.md) 到自己的笔记或 Fork。共享计划里的复选框只作示例，个人进度不提交到主分支。团队可在自己的仓库每月建一条汇总 Issue，成员用评论记录，避免每天刷屏。

## 半年路线 · 每 30 天交付一件作品

D001 从词元编码开始，经过单头注意力、生成和计时，D007 接入排队模拟。D022 检查答案质量，D023 开始核算每次达标成本。D038 开始估算 KV 缓存。高阶算子、并行策略与面试专项可从[原版专题库](https://github.com/zgpeace/AgentToybox/tree/2c7f617eb1feefd20b6fa92fef3e7cddca0784a8/AI-Infra/plan)选修。

| 阶段 | 任务 | 日期 | 作品 |
|---|---|---|---|
| [M1 · 推理压测、质量与成本](plan/M1.md) | D001–D030 | 2026-12-14 至 2027-01-12 | 请求压测工具与每次达标成本表 |
| [M2 · 推理引擎与显存](plan/M2.md) | D031–D060 | 2027-01-13 至 2027-02-11 | KV 缓存估算器与推理引擎对照报告 |
| [M3 · GPU 编程与性能分析](plan/M3.md) | D061–D090 | 2027-02-12 至 2027-03-13 | 带正确性测试的算子优化实验 |
| [M4 · 分布式训练与恢复](plan/M4.md) | D091–D120 | 2027-03-14 至 2027-04-12 | 双进程训练与断点恢复演示 |
| [M5 · 强化学习基础设施](plan/M5.md) | D121–D150 | 2027-04-13 至 2027-05-12 | 最小 GRPO 采样与奖励核验流水线 |
| [M6 · 部署、可靠性与开源](plan/M6.md) | D151–D180 | 2027-05-13 至 2027-06-11 | 可复跑的服务演示、回滚手册与开源提案 |

W001–W024 是七天学习单元，阶段末另有两天验收。每周复核一项上游变化，记录来源、版本和复验结果。没有合适的硬件可先做 CPU 模拟或分析公开日志，明确标注测量条件。旧版进度按原题匹配，详见[迁移说明](CHECKIN.md)。

## 实验和协作

把原有的 RAG、Agent 和强化学习经验当作负载。用带证据的问答衡量质量，用 GRPO 采样观察不同长度的任务如何拖慢同步训练。每一阶段先做可质疑的基线，再做单变量对照。

- 公开基准要说明硬件、模型版本、负载、样本量和失败请求。明确区分模拟、论文引用和本机实测。
- 每周从 [行业周报](radar/README.md) 选至多一条新变化，判断它影响哪项已有结论。如果没有变化值得复跑，继续原计划。
- 贡献入口见 [共建说明](CONTRIBUTING.md)。欢迎实验、修订、翻译、实测和持续认领专题。首次内容由 AI 辅助编写，欢迎复核。
