# 学习资源 · Resources

每个链接后附适合动手的周次。优先阅读官方文档、论文和源码。提交新材料请附一小时内可以验证的任务，见 [共建说明](CONTRIBUTING.md)。

- [排队模拟器](labs/README.md) · [W001](plan/Q1.md#w001), [W007](plan/Q1.md#w007), [W013](plan/Q1.md#w013)
- [Google SRE · Monitoring](https://sre.google/sre-book/monitoring-distributed-systems/) · [W002](plan/Q1.md#w002), [W008](plan/Q1.md#w008), [W009](plan/Q1.md#w009), [W029](plan/Q3.md#w029), [W030](plan/Q3.md#w030), [W038](plan/Q3.md#w038), [W046](plan/Q4.md#w046), [W050](plan/Q4.md#w050)
- [Python · asyncio](https://docs.python.org/3/library/asyncio-task.html) · [W003](plan/Q1.md#w003), [W005](plan/Q1.md#w005)
- [MDN · Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) · [W004](plan/Q1.md#w004)
- [vLLM · bench serve](https://docs.vllm.ai/en/latest/cli/bench/serve/) · [W006](plan/Q1.md#w006), [W012](plan/Q1.md#w012), [W022](plan/Q2.md#w022), [W026](plan/Q2.md#w026), [W011](plan/Q1.md#w011), [W051](plan/Q4.md#w051), [W048](plan/Q4.md#w048)
- [Stanford CS336](https://cs336.stanford.edu/) · [W014](plan/Q2.md#w014), [W015](plan/Q2.md#w015)
- [MLX LM](https://github.com/ml-explore/mlx-lm) · [W016](plan/Q2.md#w016), [W017](plan/Q2.md#w017)
- [PagedAttention 论文](https://arxiv.org/abs/2309.06180) · [W018](plan/Q2.md#w018), [W019](plan/Q2.md#w019)
- [vLLM 源码](https://github.com/vllm-project/vllm) · [W020](plan/Q2.md#w020), [W021](plan/Q2.md#w021), [W049](plan/Q4.md#w049)
- [SGLang 文档](https://docs.sglang.io/) · [W023](plan/Q2.md#w023)
- [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/) · [W024](plan/Q2.md#w024)
- [PyTorch Profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) · [W025](plan/Q2.md#w025)
- [Triton Tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html) · 进阶选读
- [FlashAttention 论文](https://arxiv.org/abs/2205.14135) · 进阶选读
- [PyTorch 源码](https://github.com/pytorch/pytorch) · 进阶选读
- [PyTorch Distributed](https://docs.pytorch.org/tutorials/beginner/dist_overview.html) · [W040](plan/Q4.md#w040), [W041](plan/Q4.md#w041)
- [NCCL User Guide](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/index.html) · 进阶选读
- [DDP Tutorial](https://docs.pytorch.org/tutorials/intermediate/ddp_tutorial.html) · [W042](plan/Q4.md#w042)
- [FSDP2](https://docs.pytorch.org/docs/stable/distributed.fsdp.fully_shard.html) · 进阶选读
- [TorchTitan](https://github.com/pytorch/torchtitan) · 进阶选读
- [Distributed Checkpoint](https://docs.pytorch.org/tutorials/recipes/distributed_checkpoint_recipe.html) · [W043](plan/Q4.md#w043)
- [TRL · GRPO](https://huggingface.co/docs/trl/en/grpo_trainer) · [W044](plan/Q4.md#w044), [W045](plan/Q4.md#w045)
- [Docker 入门](https://docs.docker.com/learn/) · [W031](plan/Q3.md#w031)
- [Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) · [W032](plan/Q3.md#w032), [W036](plan/Q3.md#w036)
- [Kubernetes Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) · [W033](plan/Q3.md#w033)
- [Kubernetes GPU 调度](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/) · [W034](plan/Q3.md#w034)
- [Kueue](https://kueue.sigs.k8s.io/docs/overview/) · 进阶选读
- [Ray Serve](https://docs.ray.io/en/latest/serve/index.html) · [W047](plan/Q4.md#w047)
- [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) · [W035](plan/Q3.md#w035)
- [Prometheus 直方图](https://prometheus.io/docs/practices/histograms/) · [W027](plan/Q3.md#w027)
- [OpenTelemetry Signals](https://opentelemetry.io/docs/concepts/signals/) · [W028](plan/Q3.md#w028), [W039](plan/Q3.md#w039)
- [NVIDIA DCGM Exporter](https://github.com/NVIDIA/dcgm-exporter) · [W037](plan/Q3.md#w037)
- [OpenAI Evals 指南](https://developers.openai.com/api/docs/guides/evaluation-best-practices) · [W010](plan/Q1.md#w010), [W052](plan/Q4.md#w052)
- [vLLM 贡献指南](https://docs.vllm.ai/en/latest/contributing/) · 进阶选读
- [OpenAI Careers](https://openai.com/careers/search/) · 进阶选读

## 延伸方向

- [CS336 作业 5](https://github.com/stanford-cs336/assignment5-alignment) 和 [Tülu 3 配方](https://github.com/allenai/open-instruct/blob/main/docs/tulu3.md) 适合 W043–045。把验证重点放在 checkpoint、采样吞吐和奖励完整性。
- [FinanceBench](https://github.com/patronus-ai/financebench) 和 [RAGFromScratch](https://github.com/zgpeace/RAGFromScratch) 可用于 W010 的质量约束测试。用公开授权样本，分开测检索、推理和总延迟。
- [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) 适合为 W009 的延迟与成功率目标写一份 SLO。
- [OpenAI 面试指南](https://openai.com/interview-guide/) 可用于 年末选修 的编码、系统设计和英文模拟面试。岗位和规则随时会变，请以当前官方说明为准。
