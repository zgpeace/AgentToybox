"""Read the shared Markdown plan. Keep private progress outside the repository."""
import argparse
import json
import re
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG = Path.home() / ".ai-infra-study" / "checkins.jsonl"
START = date(2026, 12, 14)


# Original week for each week of the one-year track.
WEEKS = [1, 2, 3, 6, 4, 7, 8, 11, 66, 76, 75, 12, 13, 14, 15, 16, 23, 17, 18, 19, 20, 24, 25, 27, 30, 26, 67, 68, 70, 71, 53, 55, 56, 57, 62, 63, 69, 77, 78, 40, 41, 43, 49, 50, 51, 93, 94, 95, 96, 98, 84, 99]
VERSION = "infra365-v1"


def mapped_day(record):
    n = record["day"]
    if record.get("plan") == VERSION:
        return n if 1 <= n <= 365 else None
    if "plan" in record:
        raise ValueError("Unknown study plan version")
    week, offset = divmod(n - 1, 7)
    return WEEKS.index(week + 1)*7 + offset + 1 if week + 1 in WEEKS else None


def load_plan():
    rows = {}
    for f in sorted((ROOT / 'plan').glob('Q*.md')):
        topic = ""
        for line in f.read_text(encoding="utf8").splitlines():
            if line.startswith('**') or line == '## 收尾':
                topic = line
            if not line.startswith('- [ ] D'):
                continue
            marker, dt, task = line.split(' · ', 2)
            n = int(marker.split('D')[-1])
            if n != len(rows)+1 or dt != str(START+timedelta(days=n-1)) or not task.strip():
                raise ValueError(f"Check order, date or content in {f}: D{n}")
            rows[n] = (topic,line)
    if len(rows) != 365:
        raise ValueError("Expected 365 ordered days")
    return rows


def check():
    for f in ROOT.rglob("*.md"):
        for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
            if link.startswith("https://"):
                continue
            target,_,fragment = link.partition('#')
            path = (f.parent / target) if target else f
            if not path.exists():
                raise ValueError(f"Broken path {link} in {f}")
            if fragment.startswith("w0") or fragment.startswith("w1"):
                if f"## {fragment.upper()}\n" not in path.read_text(encoding='utf8'):
                    raise ValueError(f"Broken heading {link}")
    print('365 ordered dates and local links OK')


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
    done = set()
    if LOG.exists():
        for line in LOG.read_text(encoding='utf8').splitlines():
            n = mapped_day(json.loads(line))
            if n is not None:
                done.add(n)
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
