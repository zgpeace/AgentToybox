# 一年版学习计划命令行入口。课程来自仓库中的 Markdown，个人打卡记录保存在用户主目录。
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


# Original week for each week of the one-year track.
# 新周次减 1 得到列表下标，列表值为旧周次。例如新版第 11 周对应原第 75 周。
# 调整顺序时同步检查打卡页的 oldWeeks 和版本号，避免把进度关联到其他题目。
WEEKS = [1, 2, 3, 6, 4, 7, 8, 11, 66, 76, 75, 12, 13, 14, 15, 16, 23, 17, 18, 19, 20, 24, 25, 27, 30, 26, 67, 68, 70, 71, 53, 55, 56, 57, 62, 63, 69, 77, 78, 40, 41, 43, 49, 50, 51, 93, 94, 95, 96, 98, 84, 99]
VERSION = "infra365-v1"


# 把单条记录换算成新版日序号。返回 None 表示该任务不计入当前进度。
def mapped_day(record):
    n = record["day"]
    if record.get("plan") == VERSION:
        return n if 1 <= n <= 365 else None
    # 只有不带版本字段的记录按旧版解释，防止误读其他版本。
    if "plan" in record:
        raise ValueError("Unknown study plan version")
    # 旧日序号先减 1 再整除 7。商定位旧周次，余数保留一周内的位置。
    # 例如旧版 D519 是第 75 周的第一天，迁移后是第 11 周的第一天 D071。
    week, offset = divmod(n - 1, 7)
    return WEEKS.index(week + 1)*7 + offset + 1 if week + 1 in WEEKS else None


# 按季度读取题目，用日序号关联该周的主题和当天的任务原文。
def load_plan():
    rows = {}
    for f in sorted((ROOT / 'plan').glob('Q*.md')):
        topic = ""
        for line in f.read_text(encoding="utf8").splitlines():
            # 遇到主题行就更新当前主题，后续日期沿用它，直到下一周或收尾日。
            if line.startswith('**') or line == '## 收尾':
                topic = line
            if not line.startswith('- [ ] D'):
                continue
            marker, dt, task = line.split(' · ', 2)
            n = int(marker.split('D')[-1])
            # 同时核对连续编号、日期和题目，防止漏题后打卡记录整体错位。
            if n != len(rows)+1 or dt != str(START+timedelta(days=n-1)) or not task.strip():
                raise ValueError(f"Check order, date or content in {f}: D{n}")
            rows[n] = (topic,line)
    if len(rows) != 365:
        raise ValueError("Expected 365 ordered days")
    return rows


# 离线校验本地文件和周标题锚点，外部网站的可访问性需另行检查。
def check():
    for f in ROOT.rglob("*.md"):
        for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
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
    print('365 ordered dates and local links OK')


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
            return print('365/365 complete')
    elif args.cmd == 'today':
        n = (date.today()-START).days+1
    elif args.cmd == 'status':
        return print(f'{len(done)}/365',LOG)
    else:
        n = args.day
    if n not in rows:
        parser.error('Outside D001-D365. Use next to continue at your own pace.')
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
        return print(f'D{n:03d} saved locally · {len(done)+1}/365')
    topic, line = rows[n]
    print(topic.replace("../",""))
    print(line.replace('[ ]','[x]' if n in done else '[ ]'))
    print('10 min read · 35 min practice · 10 min verify · 5 min log')


if __name__ == '__main__':
    main()
