import json,re,statistics as S
from collections import Counter
def num(s):
    s=s.strip()
    return None if s=='-' else float(s.replace('K','').replace('M',''))*(1e3 if 'K' in s else 1e6 if 'M' in s else 1)
rows=[];g=None
for l in open('data.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if not l: continue
    if l[0]=='#' and '|' not in l: g=l[1:];continue
    p=l.split('|'); assert len(p)==13,(len(p),l); assert len(p[0])==11,l
    m,s=p[7].split(':')
    rows.append(dict(g=g,id=p[0],t=p[1],c=p[2],s=int(num(p[3])),v=int(num(p[4])),x=num(p[5]),d=p[6],n=int(m)*60+int(s),e=num(p[8]),o=p[9],k=p[10],r=p[11],w=p[12]))
if __name__=='__main__':
    ids=Counter(r['id'] for r in rows); print(len(rows),'dups',[i for i in ids if ids[i]>1])
    print('subs range',min(r['s'] for r in rows),max(r['s'] for r in rows),'channels',len({r['c'] for r in rows}))
    json.dump(rows,open('data.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    for g in ['kr','en','krk','enk','now']:
        R=[r for r in rows if r['g']==g];N=len(R)
        E=[r['e'] for r in R if r['e'] is not None]
        print('\n',g,N,'orig',Counter(r['o'] for r in R),'trend',Counter(r['r'] for r in R),'topic',Counter(r['k'] for r in R).most_common())
        L=[r['n'] for r in R];print(' len med',S.median(L),'<=15',sum(x<=15 for x in L),'<=30',sum(x<=30 for x in L),'>60',sum(x>60 for x in L),'eng med',S.median(E),'views med',S.median(r['v'] for r in R),'v/s med',round(S.median(r['v']/r['s'] for r in R)))
        X=[r['x'] for r in R if r['x']]
        if X: print(' breakout med',S.median(X),'>=100x',sum(x>=100 for x in X),'of',len(X))
        print(' trends',Counter(r['w'] for r in R if r['w']))
        for o in 'OCRPAI':
            Q=[r for r in R if r['o']==o]
            if Q: print('  ',o,len(Q),'trend',dict(Counter(r['r'] for r in Q)),'len',S.median(r['n'] for r in Q),'eng',S.median([r['e'] or 0 for r in Q]))
    main=[r for r in rows if r['g'] in('kr','en')]
    pat={'숨긴 결말':r'정체|최후|이유|벌어진|생기는 일|결말|결과|순간|\bWhy\b|What|did\b|\?|끝까지','숫자':r'\d+가지|TOP ?\d|\b\d+ (Signs|Habit|Rules|Secrets|Questions|morning)|Ranking|Top \d+'}
    for g in ['kr','en','krk','enk']:
        for n,p in pat.items():
            h=[r['t'] for r in rows if r['g']==g and re.search(p,r['t'],re.I)];print(g,n,len(h),h[:40])
    for g in ['krk']:
        A=[r for r in rows if r['g']==g and r['n']<=15 and r['o']!='C'];B=[r for r in rows if r['g']==g and r['n']>30 and r['o']!='C']
        for q in(A,B): print(len(q),'eng',S.median(r['e'] for r in q),'views',S.median(r['v'] for r in q),[ (r['c'],r['n'],r['e'],r['v']) for r in q])
