"""CPU 实验 · 用相邻词预测下一词。Python 3.10+，只用标准库。"""
import json
from collections import Counter
from itertools import pairwise, product
from math import ceil, exp, fsum, log
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter_ns

BOS, EOS = "<开始>", "<结束>"


def corpus():
    """虚构的探测器指令。先把完整指令分开，再切成相邻词对。"""
    slots = [
        ("扫描", "测绘", "追踪", "拍摄"),
        ("赤星", "蓝环", "银湾", "雾谷"),
        ("低频", "高频", "静默", "定时"),
    ]
    train, test = [], []
    for i, j, k in product(range(4), repeat=3):
        sentence = (slots[0][i], slots[1][j], slots[2][k])
        split = test if (i + j + k) % 4 == 0 else train
        split.append(sentence)
    return train, test


def pairs(rows):
    for row in rows:
        yield from pairwise((BOS, *row, EOS))


def initialize(train):
    # 只从训练集建词表。开始符仅作输入，结束符仅作输出。
    words = sorted({word for row in train for word in row})
    vocab = words + [EOS]
    weights = {word: [0.0] * len(vocab) for word in [BOS] + words}
    return {"epoch": 0, "vocab": vocab, "weights": weights}


def next_probs(model, word):
    logits = model["weights"][word]
    peak = max(logits)
    scores = [exp(z - peak) for z in logits]
    total = fsum(scores)
    return [s / total for s in scores]


def fit(model, train, epochs, lr=4.0):
    # 一个词的出现次数 n 和各下一词的频数 c 就足够计算本行梯度。
    counts = Counter(pairs(train))
    size = counts.total()
    for _ in range(epochs):
        for word, logits in model["weights"].items():
            freq = [counts[word, token] for token in model["vocab"]]
            n = sum(freq)
            probs = next_probs(model, word)
            for j, p in enumerate(probs):
                grad = (n * p - freq[j]) / size
                logits[j] -= lr * grad
        model["epoch"] += 1


def perplexity(model, rows):
    index = {t: j for j, t in enumerate(model["vocab"])}
    loss = [-log(next_probs(model, w)[index[t]]) for w, t in pairs(rows)]
    return exp(fsum(loss) / len(loss))


def complete(model, prompt, budget=4):
    # 贪心解码，平分时选词表中最靠前的词。只看上一个词。
    word = prompt[-1] if prompt else BOS
    result = []
    for _ in range(budget):
        probs = next_probs(model, word)
        word = model["vocab"][probs.index(max(probs))]
        if word == EOS:
            break
        result.append(word)
    return result


def benchmark(model, prompt, repeats=1000):
    for _ in range(30):
        complete(model, prompt)
    elapsed = []
    for _ in range(repeats):
        start = perf_counter_ns()
        complete(model, prompt)
        elapsed.append((perf_counter_ns() - start) / 1000)
    elapsed.sort()
    return tuple(elapsed[ceil(q * repeats) - 1] for q in (0.5, 0.95))


def main():
    train, test = corpus()
    assert set(train).isdisjoint(test)
    assert set(pairs(test)) <= set(pairs(train))
    model = initialize(train)
    baseline = perplexity(model, test)
    print(f"整句切分 · 训练 {len(train)} 条 · 留出 {len(test)} 条 · 留出预测 {len(list(pairs(test)))} 次")

    # 对照路径连续训练 80 轮。恢复路径在第 40 轮序列化，再从磁盘继续。
    fit(model, train, 80)
    partial = initialize(train)
    fit(partial, train, 40)
    with TemporaryDirectory() as folder:
        path = Path(folder) / "checkpoint.json"
        path.write_text(json.dumps(partial, ensure_ascii=False), encoding="utf-8")
        resumed = json.loads(path.read_text(encoding="utf-8"))
    fit(resumed, train, 80 - resumed["epoch"])
    assert model == resumed
    print("检查点 · 连训 80 轮与恢复 40 + 40 轮的词表、轮次、全部参数一致")

    final = perplexity(resumed, test)
    assert final < baseline
    print(f"留出困惑度 · {baseline:.4f} → {final:.4f}")
    prompt = ["扫描"]
    tail = complete(resumed, prompt)
    assert len(tail) == 2 and complete(resumed, prompt, budget=0) == []
    print("贪心补全 ·", *prompt, "→", *tail)
    p50, p95 = benchmark(resumed, prompt)
    print(f"单条补全 · 预热 30 次 · 测量 1000 次 · P50 {p50:.2f} µs · P95 {p95:.2f} µs")


if __name__ == "__main__":
    main()
