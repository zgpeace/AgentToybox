"""Read the shared Markdown plan. Keep private progress outside the repository."""
import argparse
import json
import re
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG = Path.home() / ".ai-infra-study" / "checkins.jsonl"
START = date(2026, 12, 14)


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
    if len(rows) != 731:
        raise ValueError("Expected 731 ordered days")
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
    print('731 ordered dates and local links OK')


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
            done.add(json.loads(line)['day'])
    if args.cmd == 'next':
        n = next((x for x in rows if x not in done),None)
        if n is None:
            return print('731/731 complete')
    elif args.cmd == 'today':
        n = (date.today()-START).days+1
    elif args.cmd == 'status':
        return print(f'{len(done)}/731',LOG)
    else:
        n = args.day
    if n not in rows:
        parser.error('Outside D001-D731. Use next to continue at your own pace.')
    if args.cmd == 'done':
        if not args.note.strip():
            parser.error('Add a result, question or link to your evidence.')
        if n in done:
            return print('Already recorded',n)
        LOG.parent.mkdir(parents=True, exist_ok=True)
        record = dict(day=n, date=str(date.today()), note=args.note.strip())
        with LOG.open("a",encoding="utf8") as out:
            print(json.dumps(record,ensure_ascii=False),file=out)
        return print(f'D{n:03d} saved locally · {len(done)+1}/731')
    topic, line = rows[n]
    print(topic.replace("../",""))
    print(line.replace('[ ]','[x]' if n in done else '[ ]'))
    print('10 min read · 35 min practice · 10 min verify · 5 min log')


if __name__ == '__main__':
    main()
