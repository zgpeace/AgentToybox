# AI Infra 180 Days Challenge

A 180-day, practice-first study track. The daily cards are in Chinese. English experiments, reviews and contributions are welcome. Use the dates or start at D001 at your own pace.

[M1 Queues and scheduling](plan/M1.md) · [M2 Agent orchestration](plan/M2.md) · [M3 Evals and observability](plan/M3.md) · [M4 Access and isolation](plan/M4.md) · [M5 Defensive AI operations](plan/M5.md) · [M6 Agent control plane](plan/M6.md)

Each stage has four seven-day units and two days for reproducibility checks. The calendar runs from December 14, 2026 to June 11, 2027.

## First hour

[Open the first Colab exercise](https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/M1.ipynb#scrollTo=D001-lesson). Start directly at D001. Implement the function, run its tests, then open the isolated reference solution. Each of the 180 exercises includes a diagram and an extension. Explore 24 interactive charts on the [study site](https://zgpeace.github.io/ai-infra/). Each notebook includes a CPU track and an optional Hugging Face Transformers lab. Use `python3 labs/course.py start 1` for the starter, `python3 labs/course.py demo 1` for the reference, or `python3 labs/tiny_lm.py` to train a small CPU language model.

## Project

[Replay 15 synthetic tickets](PROJECT.md) with 1, 3 and 5 workers. Identify the reviewer bottleneck, report accepted work per hour and test how the team handles missing evidence, restricted actions and unknown operations. Run `python3 labs/agent_replay.py --mode mixed` locally or open the project cell at the end of any notebook. This teaching simulator performs no real deployments. The first ten exercises and calendar dates remain unchanged. Existing study logs are preserved by day number.

## Day 7 · Queueing reference

One slow request arrives before 19 short ones. Explain why the second request has 58 ms of latency for 8 ms of work. Move the slow request to the end with `--slow-last`. Does the maximum change? This is a deterministic simulation. Real model results require separate benchmarking.

Save your own evidence with `python3 study.py done 7 "your observation"`. Logs stay outside the repository. Read [resources](RESOURCES.md) and [release notes](radar/README.md).

## Contribute

[Suggest a resource or volunteer](CONTRIBUTING.md) in English or Chinese. Check for overlapping work first. Fork, make a focused change under AI-Infra, run `python3 -m unittest discover -s labs` and `python3 study.py check` and `python3 labs/course.py test`, then open a pull request against main. Include the week ID, source, version, commands, expected and observed results and any AI assistance. Keep private data out of public examples. Small improvements and corrections are welcome.
