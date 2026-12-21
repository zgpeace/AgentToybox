# 半年版学习计划命令行入口。课程来自仓库中的 Markdown，个人打卡记录保存在用户主目录。
"""Read the shared Markdown plan. Keep private progress outside the repository."""
import argparse
import json
import re
from datetime import date, timedelta
from pathlib import Path

# 用脚本所在位置定位课程，从其他目录启动也能找到计划。
ROOT = Path(__file__).resolve().parent
LOG = Path.home() / ".ai-infra-study" / "checkins.jsonl"
START = date(2026, 12, 14)


# 一年版按整周保留旧题，半年版会拆周。两者统一换算为最早版本的原题号。
# SOURCE 中的 0 代表全新任务，不继承任何旧进度。与打卡页的 source 保持一致。
WEEKS = [1, 2, 3, 6, 4, 7, 8, 11, 66, 76, 75, 12, 13, 14, 15, 16, 23, 17, 18, 19, 20, 24, 25, 27, 30, 26, 67, 68, 70, 71, 53, 55, 56, 57, 62, 63, 69, 77, 78, 40, 41, 43, 49, 50, 51, 93, 94, 95, 96, 98, 84, 99]
SOURCE = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 36, 37, 38, 39, 43, 44, 45, 526, 527, 528, 529, 519, 520, 521, 0, 0, 99, 100, 101, 102, 103, 104, 105, 113, 114, 115, 116, 117, 118, 119, 127, 128, 129, 130, 131, 132, 133, 162, 163, 164, 165, 169, 170, 171, 0, 0, 183, 184, 185, 186, 187, 188, 189, 204, 205, 206, 207, 208, 209, 210, 218, 219, 220, 221, 222, 223, 224, 232, 233, 234, 235, 236, 237, 238, 0, 0, 274, 275, 276, 277, 278, 279, 280, 281, 282, 283, 284, 285, 286, 287, 295, 296, 297, 298, 299, 300, 301, 337, 338, 339, 340, 341, 342, 343, 0, 0, 344, 345, 346, 347, 348, 349, 350, 351, 352, 353, 354, 355, 356, 357, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 365, 366, 367, 368, 369, 0, 0, 379, 380, 381, 386, 387, 388, 389, 470, 471, 472, 435, 436, 437, 438, 582, 583, 584, 585, 687, 688, 689, 0, 0]
BY_SOURCE = {original: day for day, original in enumerate(SOURCE, 1) if original}
VERSION = "infra180-v1"


def mapped_day(record):
    """用原题身份匹配进度。没有沿用的题仍保存在旧日志中。"""
    n = record['day']
    if record.get('plan') == VERSION:
        return n if 1 <= n <= 180 else None
    if record.get('plan') == 'infra365-v1':
        if not 1 <= n <= 364:
            return None
        week, offset = divmod(n - 1, 7)
        n = (WEEKS[week] - 1)*7 + offset + 1
    elif 'plan' in record:
        raise ValueError('Unknown study plan version')
    return BY_SOURCE.get(n)


# 按阶段读取题目，用日序号关联该周的主题和当天的任务原文。
def load_plan():
    rows = {}
    for f in sorted((ROOT / 'plan').glob('M*.md')):
        topic = ""
        for line in f.read_text(encoding="utf8").splitlines():
            # 遇到主题行就更新当前主题，后续日期沿用它，直到下一周或收尾日。
            if re.match(r'^\*\*.+?\*\* · \[', line) or line == '## 收尾':
                topic = line
            if not line.startswith('- [ ] D'):
                continue
            marker, dt, task = line.split(' · ', 2)
            n = int(marker.split('D')[-1])
            # 同时核对连续编号、日期和题目，防止漏题后打卡记录整体错位。
            if n != len(rows)+1 or dt != str(START+timedelta(days=n-1)) or not task.strip():
                raise ValueError(f"Check order, date or content in {f}: D{n}")
            rows[n] = (topic,line)
    if len(rows) != 180:
        raise ValueError("Expected 180 ordered days")
    return rows


# 离线校验本地文件和周标题锚点，外部网站的可访问性需另行检查。
def check():
    for f in ROOT.rglob("*.md"):
        # 先跳过示例代码，避免将下标后的函数调用误判为文档链接。
        prose = re.sub(r"^`{3}[^\n]*\n.*?^`{3}[ \t]*$", "", f.read_text(encoding="utf8"), flags=re.M | re.S)
        for link in re.findall(r'\]\(([^)]+)\)', prose):
            if link.startswith("https://"):
                continue
            # 仅有锚点时目标是当前文件，相对路径则从引用它的文档所在目录解析。
            target,_,fragment = link.partition('#')
            path = (f.parent / target) if target else f
            if not path.exists():
                raise ValueError(f"Broken path {link} in {f}")
            if fragment.startswith("w0") or fragment.startswith("w1"):
                if f"## {fragment.upper()}\n" not in path.read_text(encoding='utf8'):
                    raise ValueError(f"Broken heading {link}")
    print('180 ordered dates and local links OK')


# 共用同一份计划。show 和 done 接收日序号，只有 done 需要填写学习记录。
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='cmd',required=True)
    for verb in ['today','next','status','check','show','done']:
        command = sub.add_parser(verb)
        if verb in ('done','show'):
            command.add_argument('day',type=int)
        if verb == 'done':
            command.add_argument('note')
    args = parser.parse_args()
    rows = load_plan()
    if args.cmd == 'check':
        return check()
    # 先把新旧记录换算到同一套编号，再用集合去重。读取时保留原始日志。
    done = set()
    if LOG.exists():
        for line in LOG.read_text(encoding='utf8').splitlines():
            n = mapped_day(json.loads(line))
            if n is not None:
                done.add(n)
    # next 找到最早漏掉的任务，today 则按本地日期定位，二者可能不同。
    if args.cmd == 'next':
        n = next((x for x in rows if x not in done),None)
        if n is None:
            return print('180/180 complete')
    elif args.cmd == 'today':
        n = (date.today()-START).days+1
    elif args.cmd == 'status':
        return print(f'{len(done)}/180',LOG)
    else:
        n = args.day
    if n not in rows:
        parser.error('Outside D001-D180. Use next to continue at your own pace.')
    if args.cmd == 'done':
        if not args.note.strip():
            parser.error('Add a result, question or link to your evidence.')
        if n in done:
            return print('Already recorded',n)
        # 每次追加一行 JSON，记录实际打卡日期。版本字段供网页和命令行识别题号。
        LOG.parent.mkdir(parents=True, exist_ok=True)
        record = dict(plan=VERSION, day=n, date=str(date.today()), note=args.note.strip())
        with LOG.open("a",encoding="utf8") as out:
            print(json.dumps(record,ensure_ascii=False),file=out)
        return print(f'D{n:03d} saved locally · {len(done)+1}/180')
    topic, line = rows[n]
    print(topic.replace("../",""))
    print(line.replace('[ ]','[x]' if n in done else '[ ]'))
    # 只打印当天的编程要求和自测，不把后续任务混进来。
    text = (ROOT/'plan'/f'M{(n-1)//30+1}.md').read_text(encoding='utf8')
    for detail in text.split(line,1)[1].splitlines()[1:]:
        if not detail.startswith('  - '):
            break
        print(detail.strip())
    print('10 min read · 35 min practice · 10 min verify · 5 min log')


if __name__ == '__main__':
    main()
