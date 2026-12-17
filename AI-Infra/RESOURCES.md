# 学习资源 · Resources

每个链接后附适合动手的周次。优先阅读官方文档、论文和源码。提交新材料请附一小时内可以验证的任务，见 [共建说明](CONTRIBUTING.md)。

## 技术对照 · 2026-12-17

当前训练任务分为教学算例和可选的框架复验。滚动文档会更新，复验时记下实际版本、开关、设备和样本数。若文档只适用于特定环境，在报告中保留限制。

| 阅读入口 | 回到课程做一次对照 |
|---|---|
| [vLLM 0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) 与 [分离式预填充](https://docs.vllm.ai/en/latest/features/disagg_prefill/) | [D037](plan/M2.md#d037) 把传输与排队开销放回首词时间。分离式接口仍标为实验性。 |
| [SpecForge · EAGLE4](https://sgl-project.github.io/SpecForge/concepts/EAGLE4.html) | [D050](plan/M2.md#d050) 在草稿成本中加入检索和重评分。课程里的贪心前缀示例只覆盖验证机制的一部分。 |
| [Triton 融合注意力](https://triton-lang.org/main/getting-started/tutorials/06-fused-attention.html) 与 [FlexAttention](https://pytorch.org/blog/flexattention-for-inference/) | [D085](plan/M3.md#d085) 用分块输入先验证数学等价性，再考虑硬件计时。 |
| [PyTorch 2.15 发布说明](https://pytorch.org/blog/pytorch-2-15-release-blog/) 与 [FSDP2](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html) | [D110](plan/M4.md#d110) 给精度敏感的参数单列字节数，分别列出常驻与临时内存。 |
| [TRL 的 GRPO 损失](https://huggingface.co/docs/trl/grpo_trainer) 与 [异步训练器](https://huggingface.co/docs/trl/en/async_grpo_trainer) | [D140](plan/M5.md#d140) 比较三种分母。[D147](plan/M5.md#d147) 再引入版本差。实验性异步训练器的兼容范围请以实际版本为准。 |
| [llm-d 前缀路由](https://llm-d.ai/docs/well-lit-paths/foundations/precise-prefix-cache-routing) 与 [Kubernetes HPA](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) | [D162](plan/M6.md#d162) 先重放积压，再讨论热点副本与平均指标的差异。 |

## 24 个单元的动手任务

- [W001 · 从词元到单头注意力](plan/M1.md#w001) ｜ [Hugging Face Tokenizers](https://huggingface.co/docs/tokenizers/en/quicktour)　给词表加一个新词，比较按空格切词与子词编码的结果。再用同一段输入验证 padding 掩码。两种词表的 ID 不能直接混用。
- [W002 · 分位数与尾延迟](plan/M1.md#w002) ｜ [Prometheus 直方图](https://prometheus.io/docs/practices/histograms/)　让两台实例分别处理 10 条和 90 条请求。比较合并原始样本、合并兼容桶计数、直接平均两个 P95，找出后者失真的例子。
- [W003 · 流式响应与请求回放](plan/M1.md#w003) ｜ [MDN Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)　把一个 UTF-8 事件流分别切在汉字中间与空行中间。用增量解码重建事件。一个网络块、一个事件与一个词元可能对应不同数量的内容。
- [W004 · 按质量和成本选择配置](plan/M1.md#w004) ｜ [vLLM bench serve](https://docs.vllm.ai/en/stable/cli/bench/serve/)　对照 --goodput 的 ttft、tpot、e2el 三种毫秒门槛，在自己的日志里再加答案正确性。分别报告满足延迟门槛和同时答对的请求数。
- [W005 · 预填充、解码与传输](plan/M2.md#w005) ｜ [vLLM 分离式预填充](https://docs.vllm.ai/en/latest/features/disagg_prefill/)　把预填充与解码放到不同实例时需搬运 KV。查实验性接口与部署前提，算一次传输预算。分列首词延迟、逐词间隔和吞吐，避免从单项指标推断全面提速。
- [W006 · GQA、分页与共享前缀](plan/M2.md#w006) ｜ [vLLM 自动前缀缓存](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/)　在固定输出长度下比较四次相同前缀与四次不同前缀。记录冷启动、可复用的完整块和首词延迟。前缀复用主要省掉已有前缀的计算。
- [W007 · 动态调度与推测解码](plan/M2.md#w007) ｜ [SGLang SpecForge · EAGLE4](https://sgl-project.github.io/SpecForge/concepts/EAGLE4.html)　对照 EAGLE3 和 EAGLE4 的草稿输出头。用固定验证开销重放接受长度，再加入检索与重评分耗时。找一次接受更长却未降低延迟的情形。
- [W008 · 推理引擎的公平对照](plan/M2.md#w008) ｜ [vLLM 0.35.0 发布记录](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)　从发布记录挑一项绑定特定模型和芯片的优化。固定提示集、版本、预热与请求率，按相同定义填写 vLLM 和 SGLang 的指标。没有实测时明确写出缺少的条件。
- [W009 · 线程、访存与并行归约](plan/M3.md#w009) ｜ [CUDA 最佳实践](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/)　比较连续读与跨步读的地址集合，再把基址偏移一个元素。按 32 字节扇区手算一次。上卡时记录芯片和实际事务计数。
- [W010 · 从时间线定位瓶颈](plan/M3.md#w010) ｜ [PyTorch Profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html)　用每册末尾的随机小模型，只记录 CPU 活动。对照 self CPU 和总 CPU 排序，解释为什么父事件和子事件相加会重复计时。
- [W011 · Triton 分块与尾部掩码](plan/M3.md#w011) ｜ [Triton 融合 softmax](https://triton-lang.org/main/getting-started/tutorials/02-fused-softmax.html)　读教程里的行步幅和掩码。把有效列数从 128 改为 129，用 CPU 复算无效位置填零或负无穷时的行和，记录偏差。
- [W012 · 在线注意力与算子验收](plan/M3.md#w012) ｜ [Triton 融合注意力](https://triton-lang.org/main/getting-started/tutorials/06-fused-attention.html)　先用整行 softmax 建参考值，再拆成两个不等长的块。对照内核里的行最大值与归一化累积量，交换两块顺序后复测误差。
- [W013 · 多进程与同步边界](plan/M4.md#w013) ｜ [PyTorch 分布式概览](https://docs.pytorch.org/tutorials/beginner/dist_overview.html)　给每个事件保留 rank、步骤和逻辑时钟。对照进程组示例，引入一名慢成员，检查每个进程是否都能在限定时间退出。
- [W014 · 集合通信与梯度归约](plan/M4.md#w014) ｜ [PyTorch DDP 教程](https://docs.pytorch.org/tutorials/intermediate/ddp_tutorial.html)　让两个副本分别看到 1 条和 3 条样本。对照单进程完整批量的梯度，推导局部 loss 需要的缩放因子，再查 DDP 梯度同步时点。
- [W015 · 从 DDP 到 FSDP2](plan/M4.md#w015) ｜ [PyTorch FSDP2 教程](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html)　对照 fully_shard 的模块分组，分别算常驻分片、前向临时聚合和梯度归约的空间。明确哪个时间段需要完整参数。
- [W016 · 分布式检查点与重启](plan/M4.md#w016) ｜ [PyTorch DCP](https://docs.pytorch.org/tutorials/recipes/distributed_checkpoint_recipe.html)　按两份保存、三份读取画出区间交集。对照 DCP 的保存与加载对象，逐项检查模型、优化器、数据游标和随机状态由谁负责。
- [W017 · 从偏好学习到策略采样](plan/M5.md#w017) ｜ [DPO 原始论文](https://arxiv.org/abs/2305.18290)　固定同一偏好对，分别改变策略和参考模型的对数概率。再比较需要在线采样的 GRPO，列出 DPO 离线样本里无法直接读出的字段。
- [W018 · 采样组、去重与缺失](plan/M5.md#w018) ｜ [TRL GRPOTrainer](https://huggingface.co/docs/trl/en/grpo_trainer)　对比 0 分、缺失评分与整组无效的统计。查当前版本如何合并多个 reward function。把自己的缺失值处理规则写进实验记录。
- [W019 · 奖励核验与策略更新](plan/M5.md#w019) ｜ [TRL 损失聚合方式](https://huggingface.co/docs/trl/grpo_trainer)　固定同一组 token loss，对比 grpo、dapo 和 dr_grpo 的分母。只改变一条回答的长度，观察权重如何转移。此处只比较聚合方式。
- [W020 · 异步采样与版本审计](plan/M5.md#w020) ｜ [TRL AsyncGRPOTrainer](https://huggingface.co/docs/trl/en/async_grpo_trainer)　核对异步训练器的实验性限制。给采样结果附生成策略版本，用实际消费时的版本重算差值。比较不同阈值下的保留率和奖励均值。
- [W021 · 模型服务与结构化输出](plan/M6.md#w021) ｜ [vLLM 结构化生成](https://docs.vllm.ai/en/latest/features/structured_outputs/)　固定一套输出结构，分别注入 JSON 解析失败、结构正确但值错误、工具超时。统计通过格式检查和完成任务的请求数。
- [W022 · 探针、扩缩容与流量切换](plan/M6.md#w022) ｜ [Kubernetes 探针](https://kubernetes.io/docs/concepts/workloads/pods/probes/)　构造一次模型慢加载、短时过载和进程失去响应。为每种情况选择启动、就绪或存活探针，记录何时停止接流量和何时重启。
- [W023 · 错误预算与回滚](plan/M6.md#w023) ｜ [Google SRE 告警设计](https://sre.google/workbook/alerting-on-slos/)　对照多窗口告警，给相同的总失败数安排两种时间分布。检查短窗口高峰和长期持续失败是否需要同一种处理。
- [W024 · 复现、发布与技术报告](plan/M6.md#w024) ｜ [llm-d 前缀感知路由](https://llm-d.ai/docs/well-lit-paths/foundations/precise-prefix-cache-routing)　用相同请求回放轮询与前缀感知路由，加入热节点排队。对照上游示例列明负载、冷暖缓存与硬件条件，写出何时不应推广该结论。

## 常用资料

- [排队模拟器](labs/README.md) · [W001](plan/M1.md#w001)
- [Google SRE · Monitoring](https://sre.google/sre-book/monitoring-distributed-systems/) · [W002](plan/M1.md#w002)
- [Python · asyncio](https://docs.python.org/3/library/asyncio-task.html) · 进阶选读
- [MDN · Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) · [W003](plan/M1.md#w003)
- [vLLM · bench serve](https://docs.vllm.ai/en/latest/cli/bench/serve/) · [W003](plan/M1.md#w003), [W004](plan/M1.md#w004), [W008](plan/M2.md#w008), [W024](plan/M6.md#w024)
- [Stanford CS336](https://cs336.stanford.edu/) · [W005](plan/M2.md#w005)
- [MLX LM](https://github.com/ml-explore/mlx-lm) · 进阶选读
- [PagedAttention 论文](https://arxiv.org/abs/2309.06180) · [W006](plan/M2.md#w006)
- [vLLM 源码](https://github.com/vllm-project/vllm) · [W007](plan/M2.md#w007)
- [SGLang 文档](https://docs.sglang.io/) · [W008](plan/M2.md#w008)
- [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/) · [W009](plan/M3.md#w009)
- [PyTorch Profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) · [W010](plan/M3.md#w010)
- [Triton Tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html) · [W011](plan/M3.md#w011), [W012](plan/M3.md#w012)
- [FlashAttention 论文](https://arxiv.org/abs/2205.14135) · 进阶选读
- [PyTorch 源码](https://github.com/pytorch/pytorch) · 进阶选读
- [PyTorch Distributed](https://docs.pytorch.org/tutorials/beginner/dist_overview.html) · [W013](plan/M4.md#w013), [W014](plan/M4.md#w014)
- [NCCL User Guide](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/index.html) · 进阶选读
- [DDP Tutorial](https://docs.pytorch.org/tutorials/intermediate/ddp_tutorial.html) · [W015](plan/M4.md#w015)
- [FSDP2](https://docs.pytorch.org/docs/stable/distributed.fsdp.fully_shard.html) · 进阶选读
- [TorchTitan](https://github.com/pytorch/torchtitan) · 进阶选读
- [Distributed Checkpoint](https://docs.pytorch.org/tutorials/recipes/distributed_checkpoint_recipe.html) · [W016](plan/M4.md#w016)
- [TRL · GRPO](https://huggingface.co/docs/trl/en/grpo_trainer) · [W017](plan/M5.md#w017), [W018](plan/M5.md#w018), [W019](plan/M5.md#w019), [W020](plan/M5.md#w020)
- [Docker 入门](https://docs.docker.com/learn/) · [W021](plan/M6.md#w021)
- [Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) · [W022](plan/M6.md#w022), [W023](plan/M6.md#w023)
- [Kubernetes Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) · [W022](plan/M6.md#w022)
- [Kubernetes GPU 调度](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/) · 进阶选读
- [Kueue](https://kueue.sigs.k8s.io/docs/overview/) · 进阶选读
- [Ray Serve](https://docs.ray.io/en/latest/serve/index.html) · 进阶选读
- [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) · 进阶选读
- [Prometheus 直方图](https://prometheus.io/docs/practices/histograms/) · 进阶选读
- [OpenTelemetry Signals](https://opentelemetry.io/docs/concepts/signals/) · [W023](plan/M6.md#w023)
- [NVIDIA DCGM Exporter](https://github.com/NVIDIA/dcgm-exporter) · 进阶选读
- [OpenAI Evals 指南](https://developers.openai.com/api/docs/guides/evaluation-best-practices) · [W004](plan/M1.md#w004), [W024](plan/M6.md#w024)
- [vLLM 贡献指南](https://docs.vllm.ai/en/latest/contributing/) · 进阶选读
- [OpenAI Careers](https://openai.com/careers/search/) · 进阶选读

## 延伸方向

- [CS336 作业 5](https://github.com/stanford-cs336/assignment5-alignment) 和 [Tülu 3 配方](https://github.com/allenai/open-instruct/blob/main/docs/tulu3.md) 适合 W017–020。把验证重点放在 checkpoint、采样吞吐和奖励完整性。
- [FinanceBench](https://github.com/patronus-ai/financebench) 和 [RAGFromScratch](https://github.com/zgpeace/RAGFromScratch) 可用于 W004 的质量约束测试。用公开授权样本，分开测检索、推理和总延迟。
- [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) 适合为 W023 的延迟与成功率目标写一份 SLO。
- [OpenAI 面试指南](https://openai.com/interview-guide/) 可用于 面试选修 的编码、系统设计和英文模拟面试。岗位和规则随时会变，请以当前官方说明为准。
