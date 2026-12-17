"""AI Infra 180. Generate Markdown, Colab notebooks and the optional Pages snapshot."""
from __future__ import annotations
import argparse
import ast
import json
import re
import shutil
import sys
from datetime import date, timedelta
from pathlib import Path
from textwrap import indent

ROOT = Path(__file__).resolve().parents[1]
START = date(2026, 12, 14)
WEB = "https://zgpeace.github.io/ai-infra/"
GH = "https://github.com/zgpeace/AgentToybox/blob/main/AI-Infra/"
COLAB = "https://colab.research.google.com/github/zgpeace/AgentToybox/blob/main/AI-Infra/notebooks/"
PHASES = ["推理压测、质量与成本", "推理引擎与显存", "GPU 编程与性能分析", "分布式训练与恢复", "强化学习基础设施", "部署、可靠性与开源"]
OUTCOMES = [
    "给出单条请求的质量、延迟和费用，按约束选择模型，保留所有失败样本。",
    "从模型形状反推 KV 容量，提交使用同一负载的双引擎对照报告。",
    "先验证算子结果，再报告配对计时与误差。对缺少真机验证的推论单独标注。",
    "用两个本地子进程计算训练统计量，验证中断恢复与连续训练等价。",
    "把采样版本、验证器、组内优势和策略更新接起来，重放异常日志。",
    "演练服务发布与回滚，复跑六份作品，把假设、证据和失败情况放在一起。"
]
LEVELS = ["读懂输入与输出", "独立实现", "做对照实验", "诊断与取舍", "整合与交付"]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def compact(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"))


def write(path, s):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(s.rstrip() + "\n", encoding="utf-8")


def day_key(n):
    return f"D{n:03d}"


def starter(d):
    signature = re.search(r"^def .+?:$", d["code"], re.M)
    if not signature:
        raise ValueError(day_key(d["n"]))
    return (d["code"][:signature.end()] + '\n    # TODO 在这里写实现，保留测试。\n'
            '    raise NotImplementedError("请完成上面的函数")')


def template(d):
    return (f'# {day_key(d["n"])} · {d["title"]}\n# {d["task"]}\n\n' + starter(d)
            + "\n\n" + d["tests"] + '\nprint("基础断言通过，请补一个边界测试。")')


def demo(d):
    return d["code"] + "\n\n" + d["tests"] + f'\nprint("{day_key(d["n"])} 参考解通过")'


def check(ds):
    assert [d["n"] for d in ds] == list(range(1, 181))
    assert all(len(set(d[key] for d in ds)) == 180 for key in ("title", "code", "task", "goal"))
    ntests = 0
    for d in ds:
        key = day_key(d["n"])
        assert len(d["fig"]) in (4, 5) and all(d["fig"])
        assert all(d[k].strip() for k in ("why", "check", "stretch", "tests"))
        count = sum(isinstance(t, ast.Assert) for t in ast.walk(ast.parse(d["tests"])))
        assert count >= 2, key
        ntests += count
        compile(template(d), key + "-work", "exec")
        exec(compile(d["code"] + "\n\n" + d["tests"], key, "exec"), {})
    print(f"Passed {len(ds)} independent reference exercises, {ntests} assert statements.")


def cell(id_, text, kind="markdown"):
    item = dict(id=id_, cell_type=kind, metadata={"id": id_}, source=(text.strip()+"\n").splitlines(True))
    if kind == "code":
        item.update(outputs=[], execution_count=None)
    return item


def day_cells(d, q, unit):
    n = d["n"]
    k = day_key(n)
    chart = " → ".join(d["fig"][1:])
    about = f'''## {k} · {d["title"]}

**学习目标**　{d["goal"]}

{d["why"]}

**{d["fig"][0]}**　{chart}

**编程题**　{d["task"]}

**进阶**　{d["stretch"]}

**验收**　{d["check"]}

[图解与参数实验]({WEB}materials.html#{k}) · [本周技术资料]({unit["url"]}) · [打卡]({WEB}#{k})'''
    # Keep the exercise and tests separate. Running all cells will never count a blank attempt as solved.
    work = starter(d)
    test = ('try:\n' + indent(d['tests'], "    ") +
            '\nexcept NotImplementedError:\n    print("尚未完成，请先实现练习函数。")'
            '\nelse:\n    print("基础断言通过，请继续完成进阶题。")')
    ref = (f'#@title {k} 参考解 · 先自己写，再运行核对 {{ display-mode: "form" }}\n'
           f'def reference_{k}():\n' + indent(demo(d), "    ") + f'\n\nreference_{k}()')
    return [cell(k+"-lesson", about), cell(k+"-work", work, "code"),
            cell(k+"-test", test, "code"), cell(k+"-solution", ref, "code")]


def build(ds, site=None):
    units = load("lessons/units.json")
    assert len(units) == 24
    hf = load("lessons/optional.json")
    labs, plans = {}, []
    for q in range(1, 7):
        title = f'M{q} · {PHASES[q-1]}'
        outcome = OUTCOMES[q-1]
        top = f'''# {title}

[课程首页](../README.md) · [学习记录](../CHECKIN.md) · [整册 Colab]({COLAB}M{q}.ipynb) · [技术资料](../RESOURCES.md)

**阶段作品**　{outcome}

每天 60 分钟。10 分钟看图并预测，35 分钟写函数，10 分钟跑断言，5 分钟记录证据。主线只需 Python 3.10+。先做基础题，再按时间做进阶题。图示参数均为教学示例。

本地使用 `python3 labs/course.py start {q*30-29}` 打印首题骨架和测试。把 start 换成 demo 可运行参考解。'''
        md, snap = [top], ['# ' + title]
        cells = [cell(f"M{q}-intro", f'''# AI Infra · {title}

{outcome}

先将本册保存到自己的云端硬盘或下载副本。按 D 编号搜索，直接运行当天单元即可。各题相互独立，建议每次用 60 分钟完成。

1. **读图 10 分钟**　先写预测。单元开头的图使用模拟参数，打卡页可拖动调整。
2. **写代码 35 分钟**　替换第一格的 `raise NotImplementedError`，自己实现函数。
3. **验证 10 分钟**　运行第二格测试。增加一个反例，再展开第三格参考解。参考解在独立函数中运行，保留你的实现。
4. **记录 5 分钟**　保留输入、预期、实际输出、环境和一个失效边界。实测与模拟分开写。

主线使用标准库。最后的随机权重 Transformers 实验选做，可跳过。[本阶段题单]({GH}plan/M{q}.md) · [纯 Python 训练小模型]({GH}labs/tiny_lm.md)''')]
        for offset, d in enumerate(ds[30*(q-1):30*q]):
            n = d["n"]
            k = day_key(n)
            w = (q-1)*4 + min(offset//7+1, 4)
            unit = units[w-1]
            if offset < 28 and offset % 7 == 0:
                h = f'## W{w:03}\n\n**{unit["name"]}** · [{unit["source"]}]({unit["url"]})'
                snap.append(h)
                fig = f'figures/W{w:03}.svg'
                caption = f'W{w:03} · {unit["name"]}的参数对照'
                md.append(h + f'\n\n![{caption}](../{fig})\n\n**技术对照**　{unit["tryit"]} [拖动参数]({WEB}materials.html#{k})')
                cells.append(cell(f"W{w:03}", h + f'\n\n![{caption}](https://raw.githubusercontent.com/zgpeace/AgentToybox/main/AI-Infra/{fig})\n\n{unit["tryit"]}'))
            if offset == 28:
                snap.append("## 收尾")
                md.append("## 收尾\n\n" + outcome)
                cells.append(cell(f"M{q}-final", "## 作品验收\n\n" + outcome))
            url = f"{COLAB}M{q}.ipynb#scrollTo={k}-lesson"
            labs[n] = dict(d, url=url, starter=starter(d), level=LEVELS[offset//7])
            line = f'- [ ] {k} · {START + timedelta(days=n-1)} · {d["title"]}'
            snap.append(line)
            body = f'''### {k}

{line}
  - **学习目标**　{d["goal"]}
  - **原理**　{d["why"]}
  - **AI 编程**　{d["task"]}
  - **进阶**　{d["stretch"]}
  - **验收**　{d["check"]}
  - [Colab 写代码]({url}) · [图解和测试]({WEB}materials.html#{k}) · [打卡]({WEB}#{k})

<details>
<summary>{d["fig"][0]} · 展开图解和测试用例</summary>

```mermaid
flowchart LR
    {" --> ".join(chr(65+j)+'["'+s+'"]' for j, s in enumerate(d['fig'][1:]))}
```

```python
{template(d)}
```

</details>'''
            md.append(body)
            cells.extend(day_cells(d, q, unit))
        if q < 6:
            md.append(f'[下一阶段 · {PHASES[q]}](M{q+1}.md)')
        cells.append(cell("hf-about", '''## 选做 · 使用真实的 Transformers 接口

在独立环境安装 torch 与 transformers。打开下一格，把 RUN_EXTRA 改为 True 后运行。只构建随机权重的微型 GPT-2，不下载预训练权重。记录依赖版本和设备，随机输出没有语言质量含义。'''))
        extra = hf["base"] + "\n" + hf["extras"][q-1]
        cells.append(cell("hf-demo", "RUN_EXTRA = False\nif RUN_EXTRA:\n"+indent(extra, "    "), "code"))
        nb = dict(nbformat=4, nbformat_minor=5, metadata={"kernelspec":dict(name="python3",display_name="Python 3",language="python"),"colab":{"name":f"M{q}.ipynb"}}, cells=cells)
        assert len({c["id"] for c in cells}) == len(cells)
        for c in cells:
            if c["cell_type"] == "code":
                compile("".join(c["source"]), c["id"], "exec")
        write(ROOT/f"plan/M{q}.md", "\n\n".join(md))
        write(ROOT/f"notebooks/M{q}.ipynb", compact(nb))
        plans.append("\n\n".join(snap))
    if site:
        site = Path(site)
        write(site/'plan.js', 'window.infraPlan='+compact(plans)+';')
        write(site/'lessons.js', 'const labs='+compact(labs)+';\nconst units='+compact(units)+';')
        shutil.copyfile(ROOT/'labs/visuals.js', site/'visuals.js')


def main():
    if not __debug__:
        sys.exit("Remove -O so that exercise assertions are enabled.")
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(required=True, dest="action")
    for action in ["start", "demo"]:
        sub.add_parser(action).add_argument("day", type=int)
    sub.add_parser("test")
    sub.add_parser("build").add_argument("--site", help="Optional path of the check-in site's ai-infra directory")
    args = p.parse_args()
    ds = [d for q in range(1, 7) for d in load(f"lessons/M{q}.json")]
    if args.action in ("test", "build"):
        check(ds)
        if args.action == "build":
            build(ds, args.site)
        return
    if not 1 <= args.day <= 180:
        p.error("day must be 1–180")
    item = ds[args.day-1]
    if args.action == "start":
        print(template(item))
    else:
        print(demo(item))
        exec(demo(item), {})


if __name__ == "__main__":
    main()
