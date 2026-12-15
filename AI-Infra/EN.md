# AI Infrastructure · One Hour a Day

A 365-day, practice-first study track. The daily cards are in Chinese. English experiments, reviews and contributions are welcome. Use the dates or start at D001 at your own pace.

[Q1 Performance, quality and cost](plan/Q1.md) · [Q2 Serving and GPU profiling](plan/Q2.md) · [Q3 Deployment and reliability](plan/Q3.md) · [Q4 Distributed training, GRPO and capstone](plan/Q4.md)

## First hour

Read for 10 minutes, experiment for 35, verify for 10 and log for 5. From the AI-Infra directory run the following with Python 3.10+.

```bash
/* 查看最早还没有完成的任务。 */
python3 study.py next
/* 先运行单个 worker 的基准实验。 */
python3 labs/queue_lab.py
/* 增加一个 worker，对比排队时间。 */
python3 labs/queue_lab.py --workers 2
/* 运行实验目录中的单元测试。 */
python3 -m unittest discover -s labs -v
```

One slow request arrives before 19 short ones. Explain why the second request has 58 ms of latency for 8 ms of work. Move the slow request to the end with `--slow-last`. Does the maximum change? This is a deterministic simulation. Real model results require separate benchmarking.

Save your own evidence with `python3 study.py done 1 "your observation"`. Logs stay outside the repository. Read [resources](RESOURCES.md) and [release notes](radar/README.md).

## Contribute

[Suggest a resource or volunteer](CONTRIBUTING.md) in English or Chinese. Check for overlapping work first. Fork, make a focused change under AI-Infra, run the tests above and `python3 study.py check`, then open a pull request against main. Include the week ID, source, version, commands, expected and observed results and any AI assistance. Keep private data out of public examples. Small improvements and corrections are welcome.
