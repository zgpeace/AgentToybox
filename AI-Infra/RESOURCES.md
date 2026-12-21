# 24 个单元的技术资料与复验任务

[课程首页](README.md) · [贯穿实验](PROJECT.md) · [打卡页](https://zgpeace.github.io/ai-infra/)

每周先跑完当天的合成样例，再选择一项技术对照。记录资料日期、实际环境和假设。滚动文档可能更新。协议练习只覆盖一小部分接口语义，权限判断与隔离练习只模拟决策，不连接生产服务。

## M1 · 推理、排队与并发调度

### [W001 · 从词元到单头注意力](plan/M1.md#w001)

[D001–D007 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D001) · [Hugging Face Tokenizers](https://huggingface.co/docs/tokenizers/en/quicktour)

用两句长度不同的提示词比较词表编码与子词编码。记下未知词与填充位，解释两者为何需要不同的处理。

### [W002 · 分位数与请求排队](plan/M1.md#w002)

[D008–D014 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D008) · [Prometheus 直方图](https://prometheus.io/docs/practices/histograms/)

先对 19 个 8 ms 和 1 个 60 ms 求最近秩 P95。再把服务时间放入单队列，按 10 ms 间隔到达。比较服务时间和端到端延迟两组 P95。

### [W003 · 并发、限流与超时](plan/M1.md#w003)

[D015–D021 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D015) · [Python asyncio](https://docs.python.org/3/library/asyncio-task.html)

给八个任务设置并发上限，再单独设置每秒启动上限。记录开始、结束、取消三个时刻，检查较慢的任务如何影响新任务。

### [W004 · 调度与人工复核](plan/M1.md#w004)

[D022–D028 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D022) · [Python heapq](https://docs.python.org/3/library/heapq.html)

用最小堆保存各 Worker 的空闲时刻。让 20 张工单同时到达，逐单输出机器完成时刻与人工验收时刻。算出增开一个 Worker 能节省多少时间。

## M2 · 多 Agent 编排与协作

### [W005 · 任务契约与依赖](plan/M2.md#w005)

[D031–D037 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D031) · [Anthropic · Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

把一张变更单拆成需求确认、开发、测试设计和联调。给每条依赖写明输入，删掉一条非必要依赖，观察总耗时。

### [W006 · 上下文与工作区隔离](plan/M2.md#w006)

[D038–D044 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D038) · [Anthropic · Context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

给两个并行任务各分配一份上下文预算。在其中一个任务中增加材料，检查另一个任务的输入和输出是否保持不变。

### [W007 · 工具调用与 Agent 交接](plan/M2.md#w007)

[D045–D051 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D045) · [MCP 工具规范](https://modelcontextprotocol.io/specification/latest/server/tools) · [A2A 规范](https://a2a-protocol.org/latest/specification/)

对照工具清单、输入模式和调用结果。用本地字典模拟工具，再用 A2A 规范区分工具调用与委派给另一个 Agent 的任务。给缺少参数的请求加测试。

### [W008 · 协调器与人工干预](plan/M2.md#w008)

[D052–D058 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D052) · [ParallelPilot 研究](https://arxiv.org/abs/2609.33113)

把十次对话整理成一张看板。仅保留任务编号、依赖、状态、证据和待决问题。对比逐条查看会话和集中处理待决问题的时间。

## M3 · Agent 评测与可观测性

### [W009 · 评测集与评分校准](plan/M3.md#w009)

[D061–D067 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D061) · [Anthropic · Agent 评测](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

先由人标注一组合成工单，再对照规则给分。用误放和误拦各一条说明门槛调整的代价，另留一组题做最终复验。

### [W010 · 调用链与瓶颈定位](plan/M3.md#w010)

[D068–D074 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D068) · [OpenTelemetry · Traces](https://opentelemetry.io/docs/concepts/signals/traces/)

把一次工单处理画成父子 Span。刻意让两个步骤重叠，比较各段耗时之和、首尾时差与关键路径。

### [W011 · 合格吞吐与单位成本](plan/M3.md#w011)

[D075–D081 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D075) · [Google SRE · 监控](https://sre.google/sre-book/monitoring-distributed-systems/)

给每张工单记录完成质量、等待、人审和成本。保留失败与重试费用，比较每次尝试和每件合格交付的成本。

### [W012 · 单 Agent 与多 Agent 对照](plan/M3.md#w012)

[D082–D088 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D082) · [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296)

固定模型、任务集、预算与验收规则。分别重放可并行与强依赖工单，比较 1、3、5 个 Agent 的有效吞吐，再写出会改变结论的条件。

## M4 · 身份、权限与隔离

### [W013 · 身份与最小权限](plan/M4.md#w013)

[D091–D097 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D091) · [OWASP · 授权检查](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

列出需求、开发、测试、复核四类身份的操作矩阵。分别验证缺角色、跨项目和规则缺失时的结果，保存拒绝原因。

### [W014 · 限时委派与撤权](plan/M4.md#w014)

[D098–D104 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D098) · [澳大利亚网络安全中心 · AI 服务保护](https://www.cyber.gov.au/advisory/protect-your-organisations-ai-services)

创建只含虚构身份的授权记录。固定到期时刻，在到期前、恰好到期和撤销后重放同一请求，核对允许的范围。

### [W015 · 环境隔离与工具网关](plan/M4.md#w015)

[D105–D111 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D105) · [英国 NCSC · Agent 风险管理](https://www.ncsc.gov.uk/blogs/managing-the-cyber-risk-of-agentic-ai)

画出公开工单、开发工作区和发布环境各自能读写的资源。把共享缓存也画进去，用离线策略判断哪些连接需要拆开。

### [W016 · 经办复核与独立审批](plan/M4.md#w016)

[D112–D118 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D112) · [OWASP · AI Agent 安全](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

把审批绑定到具体工单、版本、动作及有效期。只改变一个字段，检查旧审批失效。记录复核人和经办人一致时的拒绝结果。

## M5 · AI 安全防御与恢复

### [W017 · 外部资料与记忆治理](plan/M5.md#w017)

[D121–D127 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D121) · [OpenAI · 间接提示词注入防护](https://openai.com/index/hardening-atlas-against-prompt-injection/)

把外部邮件和可信任务目标分开存放。给资料加上来源、审核状态和有效期，确认新资料不能改变工具授权或写入长期记忆。

### [W018 · 数据最小化与外发限制](plan/M5.md#w018)

[D128–D134 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D128) · [OWASP · 日志安全](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

对合成记录先列允许输出的字段，再生成日志。加入一个未声明的私人字段，确认输出和异常信息都不会包含原值。

### [W019 · 告警分级与防御型 Agent](plan/M5.md#w019)

[D135–D141 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D135) · [Google SRE · 告警](https://sre.google/workbook/alerting-on-slos/)

给短时间内重复出现的模拟告警分组。按影响和时限分配有限复核时间，同时观察高优先级事件的漏报数和低优先级事件的等待时长。

### [W020 · 安全演练与恢复](plan/M5.md#w020)

[D142–D148 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D142) · [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

用合成时间线演练识别、暂停、撤权、核对影响和恢复。记录首次异常到暂停、暂停到验证恢复两段时长，以及恢复条件。

## M6 · Agent 控制平面实战

### [W021 · 任务注册与状态持久化](plan/M6.md#w021)

[D151–D157 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D151) · [Python sqlite3](https://docs.python.org/3/library/sqlite3.html)

把状态更新写入内存数据库，再用临时库演练重启。重放同一张工单两次，保证一个任务最多产生一条有效交付记录。

### [W022 · 模型路由与预算](plan/M6.md#w022)

[D158–D164 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D158) · [Google SRE · 过载处理](https://sre.google/sre-book/handling-overload/)

预留最大调用费用，完成后按实际消耗结算。调低总预算，记录延后和拒绝的工单，检查失败费用与剩余额度。

### [W023 · 可靠性与灰度发布](plan/M6.md#w023)

[D165–D171 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D165) · [Google SRE · 灰度发布](https://sre.google/workbook/canarying-releases/)

按固定工单编号分配灰度流量，分别看新旧版本的错误率和总错误率。预先写好回滚条件，样本不足时保持观察。

### [W024 · 端到端复现与开源交付](plan/M6.md#w024)

[D172–D178 互动实验](https://zgpeace.github.io/ai-infra/materials.html#D172) · [Anthropic · 多 Agent 研究系统](https://www.anthropic.com/engineering/multi-agent-research-system)

用同一批工单对照 1、3、5 个 Agent。报告质量、时间、成本和风险，附复现命令与一次故障恢复记录。指出哪些结论还需要真机实测。

## 选修

保留改版前的[完整题单](https://github.com/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/README.md)、[技术资料](https://github.com/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/RESOURCES.md)与原版 Notebook。下方固定到更新前的 Git 提交，避免同一日序号指向新题。旧版文档中的打卡链接仍指向现行网站，原题、参考解请在此处打开对应的实验册。

| 原版专题 | Markdown | 实验册 |
|---|---|---|
| 推理压测与成本 | [旧版 M1](https://github.com/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/plan/M1.md) | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/notebooks/M1.ipynb) |
| 推理引擎与显存 | [旧版 M2](https://github.com/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/plan/M2.md) | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/notebooks/M2.ipynb) |
| GPU 编程与性能分析 | [旧版 M3](https://github.com/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/plan/M3.md) | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/notebooks/M3.ipynb) |
| 分布式训练与恢复 | [旧版 M4](https://github.com/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/plan/M4.md) | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/notebooks/M4.ipynb) |
| 强化学习基础设施 | [旧版 M5](https://github.com/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/plan/M5.md) | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/notebooks/M5.ipynb) |
| 部署与开源 | [旧版 M6](https://github.com/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/plan/M6.md) | [Colab](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/76517b494c8c5278fcf6d99da7c21a66c4d68496/AI-Infra/notebooks/M6.ipynb) |
