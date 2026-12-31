"""Check the Scope Views bibliography links and their recorded responses. No network."""
from pathlib import Path
import re
from urllib.parse import urlsplit

from check_bibliography import OUT, SOURCE, read, require

STEM = OUT.with_name("SRC-01-scopeviews")
FIELDS = [
    "首定位", "续定位", "模块内键", "原表行", "分节", "书目题名", "网址",
    "同址另见", "同址组", "检查日UTC", "开始UTC", "结束UTC", "HTTP状态",
    "跳转", "末址", "返回类型", "响应字节", "响应SHA256", "页面题名",
    "内容匹配", "存档定位", "缺失影响与修复建议",
]
# 2026-12-31 UTC responses. ED-03 sequence numbers refer to
# review/figures/credit-sources.csv (checked 2026-12-27).
EXPECTED = {
    "https://www.scopeviews.co.uk/SW120Evostar.htm": (69457, "ec15e0d187db603a3a57b9928b66610b4640a98abdaba450e6709961b638d21b", "Sky-Watcher Evostar 120 Achromat Review", "3"),
    "https://www.scopeviews.co.uk/SW102.htm": (75822, "5b7776dc40ec6e8e595a0957f314ddbca6d5eb05e777d8791d39560f3545f30f", "Sky-Watcher StarTravel 102 Review", "5"),
    "https://www.scopeviews.co.uk/TakFS78.htm": (89757, "569160d24576a02ab2699c571f90cc3ba3b033e75f812d92bbd6f51ebbe049a7", "Takahashi FS-78 Review", "6"),
    "https://www.scopeviews.co.uk/SWEq80ED.htm": (89888, "ced19ac9bac3bafb6d06a34a490a5e854f0c846da4e44644cc32af24ce2a3a44", "Sky-Watcher Equinox 80ED Review", "28"),
    "https://www.scopeviews.co.uk/SW100EDPro.htm": (107245, "723a0a8c9bdfd82bb5b3d26f9b398e8bd781cde7eb306ed9b458e4ea5fbc0a26", "Sky-Watcher 100ED Pro Review", "9"),
    "https://www.scopeviews.co.uk/SW120ED.htm": (89081, "00210561393a0bb838dfb4e21ce282dace50a11c27e1b0e63f5d45efc7923ee3", "Sky-Watcher 120ED Equinox Review", "10"),
    "https://www.scopeviews.co.uk/TMB130F9.htm": (126082, "de471435ca9f058a028a475a40772e184ca7cfdbb5ad3a869d0df47b03b10a62", "APM/TMB LZOS 130/1200 Review", "54"),
    "https://www.scopeviews.co.uk/TakFSQ-85.htm": (102123, "7b9110e5c814d08030c2137a307884596c3869ee78f52ee1137419eb611b9149", "Takahashi FSQ-85 Review", "77"),
    "https://www.scopeviews.co.uk/PlanetScopes.htm": (118469, "07ed220789d9beda6bb728152b62210014a87908a923fb107684ab994a740c07", "Telescopes for Planets", None),
    "https://www.scopeviews.co.uk/WO123.htm": (119543, "190988527a7a502570f5e11161dc61cbd9b20cf9e46ba9b0d64ba1b5e2aa664a", "APM/TMB 123/738 Review", None),
}
HISTORY = {"E16-2019.html", "E16-2020.html", "E22-2015.html", "E22-2020.html", "E115-2023.html"}
CLAIM = "https://github.com/Keith-JIANG-SUSTech/History-of-Chinese-Telescopes/issues/35#issuecomment-8251695497"
BASE = "26305a77bbbd8f3b57849831ae634f4a1e9f8e44"


def verify():
    rows = read(STEM.with_suffix('.csv'))
    bib = read(OUT)
    source = read(SOURCE)
    credit = read(STEM.parent.parent / 'figures/credit-sources.csv')
    history = read(STEM.parent.parent / 'figures/scopeviews-history.csv')
    notes = STEM.with_suffix('.md').read_text(encoding='utf-8')
    require(len(rows) == 16 and list(rows[0]) == FIELDS, 'columns or scope')
    require(all(None not in row.values() and set(row) == set(FIELDS) for row in rows), 'empty cells')
    refs = [r for r in bib if r['网址'].strip().startswith('https://www.scopeviews.co.uk/')]
    require(len(refs) == 16 and all(not r['另址'].strip() for r in refs), 'bibliography coverage')
    by_loc = {r['首定位']: r for r in refs}
    require(len(by_loc) == 16 and [r['首定位'] for r in rows] == [r['首定位'] for r in refs], 'row order')
    credits = {r['顺序']: r for r in credit}
    credit_urls = {r['网址'] for r in credit}
    history_names = {r['文件'] for r in history}
    require(HISTORY <= history_names, 'archived replay rows')
    seen_urls = set()
    ed03_urls = set()
    for row in rows:
        loc, url = row['首定位'], row['网址']
        ref = by_loc[loc]
        require(url in EXPECTED, loc)
        seen_urls.add(url)
        for field in ('续定位', '模块内键', '原表行', '分节', '网址', '同址另见'):
            require(row[field] == ref[field], (loc, field))
        keys, numbers = row['模块内键'].split('|'), row['原表行'].split('|')
        require(len(keys) == len(numbers), (loc, 'source keys'))
        for key, number in zip(keys, numbers):
            s = source[int(number) - 2]
            require(s['模块内键'] == key and s['原址'] == url, (loc, key))
            require(s['题名'] == row['书目题名'] and s['同址组'] == row['同址组'], (loc, key))
        size, sha, title, ed03 = EXPECTED[url]
        require(row['检查日UTC'] == '2026-12-31', loc)
        require(row['HTTP状态'] == '200' and row['末址'] == url, loc)
        require(row['跳转'].startswith('未见 3xx') and row['返回类型'] == 'text/html', loc)
        require(int(row['响应字节']) == size and row['响应SHA256'] == sha and row['页面题名'] == title, loc)
        require(re.fullmatch(r'2026-12-31T\d\d:\d\d:\d\dZ', row['开始UTC']) and re.fullmatch(r'2026-12-31T\d\d:\d\d:\d\dZ', row['结束UTC']), loc)
        require(row['开始UTC'] <= row['结束UTC'], loc)
        require(row['内容匹配'].strip() and row['存档定位'].strip() and row['缺失影响与修复建议'].strip(), loc)
        if ed03 is None:
            require(url not in credit_urls and 'ED-03 未列' in row['存档定位'], loc)
        else:
            c = credits[ed03]
            require(c['网址'] == url and c['取回字节'] == str(size) and c['SHA256'] == sha and c['复查日'] == '2026-12-27', loc)
            require('ED-03 credit-sources 顺序 ' + ed03 in row['存档定位'], loc)
            ed03_urls.add(url)
        require(url in notes, loc)
    require(seen_urls == set(EXPECTED) and len(ed03_urls) == 8, 'URL set or ED-03 split')
    for name in ('E16-2019.html', 'E16-2020.html', 'E22-2015.html', 'E22-2020.html', 'E115-2023.html'):
        h = next(r for r in history if r['文件'] == name)
        require(urlsplit(h['回放']).netloc == 'web.archive.org' and 'scopeviews.co.uk' in h['回放'], name)
    require(CLAIM in notes and BASE in notes and '16 个书目定位' in notes and '8 页' in notes, 'report metadata')
    for target in re.findall(r'\]\(([^)]+)\)', notes):
        if target.startswith(('https://', 'http://', '#')):
            continue
        require((STEM.parent / target.split('#')[0]).resolve().is_file(), target)
    return len(rows), len(seen_urls), len(ed03_urls)


if __name__ == '__main__':
    positions, urls, ed03 = verify()
    print(f'PASS {positions} positions, {urls} addresses, {ed03} ED-03 matches, 2 first-time pages. '
          'Network and article interpretation require separate review.')
