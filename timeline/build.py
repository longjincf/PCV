"""Build both language editions exclusively from this public checkout."""
import csv
import hashlib
import json
import re
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parent
for line in (root / 'SHA256SUMS').read_text().splitlines():
    checksum, filename = line.split()
    if hashlib.sha256((root / filename).read_bytes()).hexdigest() != checksum:
        raise ValueError(filename)

def rows(name):
    with (root / (name + '.csv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

data = {name: rows(name) for name in ('verdicts','audit','trace-counts','timing','loss')}
tables = json.dumps(data, separators=(',', ':')).replace('<', r'\u003c')
for source, folder in [('page.in', here), ('public.in', here/'gtc')]:
    folder.mkdir(exist_ok=True)
    template = (here/source).read_text(encoding='utf-8')
    for lang, name in enumerate(['index.html', 'zh.html']):
        # The two sides of each marker are English and Simplified Chinese.
        html = re.sub(r'\[\[([^\n]*?)\|([^\n]*?)\]\]', lambda m:m[lang+1], template)
        if source == 'page.in':
            html = html.replace('/*TABLES*/', tables)
        elif '/*TABLES*/' in html or '.csv' in html:
            raise ValueError('Project overview must remain independent of the data tables')
        if '[[' in html:
            raise ValueError('Unresolved translation in '+source)
        (folder/name).write_text(html, encoding='utf-8')
