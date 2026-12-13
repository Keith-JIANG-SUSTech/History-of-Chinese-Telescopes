from pathlib import Path
import csv, re, hashlib
root=Path(__file__).resolve().parents[1]
errors=[];seen={};ids=set()
def check(ok,msg):
 if not ok: errors.append(str(msg))
def rows(name):
 with (root/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
for f in root.rglob('*'):
 rel=f.relative_to(root)
 if not f.is_file() or '.git' in rel.parts or '__pycache__' in rel.parts:continue
 check(all(re.fullmatch(r'[A-Za-z0-9_.-]+',p) and not p.lower().startswith(('.env','private','archive')) for p in rel.parts),rel)
 check(f.suffix.lower() in ['.py','.csv','.md','.yml','.cff','.txt'] or f.name in ['.gitignore','.gitattributes'],rel)
 check(f.stat().st_size<5*1024**2,rel)
 h=hashlib.sha256(f.read_bytes()).hexdigest()
 check(h not in seen,(rel,seen.get(h)));seen[h]=rel
 if f.suffix=='.md':
  for ref in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',f.read_text(encoding='utf8')):
   if ref.startswith(('http://','https://','#')):continue
   target=(f.parent/ref.split('#')[0]).resolve()
   check(root in target.parents and target.exists(),(rel,ref))
files=rows('inventory/files.csv')
refs={r['file_id'] for r in files}
check(len(files)==len(refs) and all(re.fullmatch('F-[0-9a-f]{12}',x) for x in refs),'file ids')
for f in (root/'data').glob('*.csv'):
 for row in rows(f):
  check(None not in row and None not in row.values(),f)
  k=row['id'];check(k and k not in ids,k);ids.add(k)
  check(row['file_id'] in refs,k)
images=rows('data/images.csv')
check(len(set(r['image_id'] for r in images))==len(images),'image ids')
chapters=rows('data/chapters.csv')
check([int(c['title'][:2]) for c in chapters if re.match(r'^\d\d\s',c['title'])]==list(range(1,20)),'chapters')
for r in rows('data/reviews.csv'):
 check(any(c['title']==r['chapter'] and int(c['start'])<=int(r['page'])<=int(c['end']) for c in chapters),r['id'])
for r in rows('data/claims.csv'):
 check(all(k in ids for k in r['records'].split('|')),r['id'])
if errors:raise SystemExit(str(errors[:15]))
print('PASS',len(seen),'files',len(refs),'archive IDs',len(ids),'data records')
