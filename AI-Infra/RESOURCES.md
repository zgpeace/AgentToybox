# 学习资源 · Resources

每个链接后附适合动手的周次。优先阅读官方文档、论文和源码。提交新材料请附一小时内可以验证的任务，见 [共建说明](CONTRIBUTING.md)。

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
