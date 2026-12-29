"""Собирает tasks.json из старых списков ссылок. Запускать из папки репозитория.
Внимание: перезаписывает tasks.json вместе с добавленными вручную текстами."""
import glob, json, re

tasks, counter = [], {}
files = glob.glob('[0-9]*.json')
key = lambda f: tuple(map(int, re.match(r'(\d+)(?:\.(\d+))?', f).groups(default='0')))
for name in sorted(files, key=key):
    level = key(name)[0]
    target = 'mutual' if 'Vzaimno' in name else 'woman' if 'Woman' in name or 'Womam' in name else 'man'
    with open(name, encoding='utf-8') as f:
        for url in json.load(f):
            counter[level] = counter.get(level, 0) + 1
            tasks.append({
                'id': f'l{level:02}-{counter[level]:03}', 'level': level, 'target': target,
                'media': url, 'text': '',
                'duration': 0 if level == 11 else None  # 0 = без таймера, None = случайно 60–90 с
            })
with open('tasks.json', 'w', encoding='utf-8') as f:
    json.dump(tasks, f, ensure_ascii=False, indent=1)
print(len(files), 'файлов,', len(tasks), 'заданий')
