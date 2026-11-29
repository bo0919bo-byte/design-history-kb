import json, re, io

P = '06-runtime/automation/2026-11-28-verify-evidence-batch-05/evidence.jsonl'
SUFFIX = {
    'caxton-game-and-play-of-the-chesse-1474': '（publication_year 1474 仅见图注 L541，按图注规则未作年代确证，列缺口待外校）',
    'hypnerotomachia-poliphili-1499': '（publication_year 1499 仅见图注 L393，该条已剔除，列缺口待外校）',
    'muteferrika-discovery-of-america-1732': '（publication_year 1732 仅见图注 L673，未作年代确证，列缺口待外校）',
    'alphabetum-arabicum-1591': '（publication_year 三处不一致：卡片 1591／正文 1592／图注 1591，未入证据，待核；引文内 1592 属上下文）',
}
paths = {k: '04-knowledge/units/publications/%s.md' % k for k in SUFFIX}

rows = [json.loads(l) for l in open(P, encoding='utf-8') if l.strip()]
hit = 0
for r in rows:
    key = next((k for k, p in paths.items() if r['ku_path'] == p), None)
    if key and not r['notes'].endswith(SUFFIX[key]):
        r['notes'] = r['notes'] + SUFFIX[key]
        hit += 1
with open(P, 'w', encoding='utf-8', newline='\n') as fh:
    for r in rows:
        fh.write(json.dumps(r, ensure_ascii=False) + '\n')
print('notes 更新', hit, '条')

for k, p in paths.items():
    raw = open(p, 'rb').read()
    crlf = b'\r\n' in raw
    t = raw.decode('utf-8').replace('\r\n', '\n')
    m = re.search(r'^- \*\*说明\*\*: .+$', t, re.M)
    if not m:
        print('未找到说明', k); continue
    line = m.group(0)
    if SUFFIX[k] in line:
        print('已存在', k); continue
    t2 = t[:m.start()] + line + SUFFIX[k] + t[m.end():]
    out = t2.replace('\n', '\r\n') if crlf else t2
    open(p, 'wb').write(out.encode('utf-8'))
    print('说明更新', k, 'CRLF' if crlf else 'LF')
