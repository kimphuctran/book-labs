"""Recompute standalone lab pages with Python 3.10+ and the standard library."""
from html import escape
import json
from pathlib import Path
from models import ROOT, generate

books=json.loads((ROOT/'books.json').read_text(encoding='utf-8'))
git='https://github.com/kimphuctran/book-labs'
template=(ROOT/'tools'/'page.tpl').read_text(encoding='utf-8')
def create(b,num,grid):
    slug=b['slug']
    target=ROOT/slug
    date=(b['status']+' '+(b['due'] or str(b['year']))) if b['status']=='Forthcoming' else str(b['year'])
    repl=dict(TOPIC=b['topic'],QUESTION=b['question'],NAME=b['name'],PUB=b['publisher'],NUM=f'{num:02d}',DATE=date,
        GIT=git+'/tree/master/'+slug,URL=b['url'],CREDIT=b['role']+' · '+' · '.join(b['people']),DESC=b['description'],
        STUDY=b['study'],EXERCISES=git+'/blob/master/'+slug+'/EXERCISES.md',SRC=git+'/blob/master/'+slug+'/lab.py',ISBN=b['isbn'],SLUG=slug)
    page=template
    for k,v in repl.items():page=page.replace('@@'+k+'@@',escape(v))
    page=page.replace('@@DATA@@',json.dumps(grid,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'))
    assert '@@' not in page
    (target/'index.html').write_text(page,encoding='utf-8')
if __name__=='__main__':
    for i,b in enumerate(books,1):
        print('Building',b['slug'],flush=True)
        create(b,i,generate(b['slug']))
