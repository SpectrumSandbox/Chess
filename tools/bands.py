"""Win rate and slip rate per 300-point rating band for every opening and variation, from elo.tsv into site/book-*.json"""
import json,sys
D='/home/claude/trainer/';NB=6;IDENT={'vienna','sicilian-gp','kid-b','london-w','alien-w'} # counted once your own key move is played
SKIP={'e4-other'}
root={};stats={};books={}
def node(path):
    n=root
    for s in path: n=n.setdefault('k',{}).setdefault(s,{})
    return n
for st in('balanced','attacking','solid'):
    R=[json.loads(l.rstrip(',\n')) for l in open(D+f'site/book-{st}.json') if l[0]=='{'];books[st]=R
    P=[r for r in R if r['t']=='pos'];O={r['id']:r for r in R if r['t']=='op'};by={}
    for l in R:
        if l['t']=='line': by.setdefault(l['op'],[]).append(l)
    for oid,L in by.items():
        o=O[oid];n0=len(o['root'].split());sd=o['side'];me=0 if sd=='w' else 1;M=[[x[0] for x in l['m']] for l in L]
        pre={}
        for l,m in zip(L,M):
            for i in range(n0,len(m)+1): pre.setdefault(tuple(m[:i]),set()).add(l['ch'])
        first=n0
        if oid in IDENT: first=next(i for i in range(n0,n0+3) if i%2==me)+1
        elif oid in SKIP: first=n0+1
        for m in {tuple(m[:first]) for m in M}: node(m).setdefault('in',set()).add((st,oid,None,sd))
        for l,m in zip(L,M):
            e=next((i for i in range(n0,len(m)+1) if len(pre[tuple(m[:i])])==1),len(m));e=max(e,first)
            node(m[:e]).setdefault('in',set()).add((st,oid,l['ch'],sd))
            for i in range(n0,len(m)):
                if i%2!=me: continue
                a=P[l['p'][i]]['a'];sg=1 if me==0 else -1;good={s for s,c in a if (a[0][1]-c)*sg<=40}|{m[i]}
                g=node(m[:i]).setdefault('ck',{}).setdefault((frozenset(good)),set());g.add((st,oid,None))
                if i>=e-1: g.add((st,oid,l['ch']))
S=lambda k:stats.setdefault(k,[[0,0,0,0,0] for _ in range(NB)]);N=0
import itertools,os
for line in itertools.chain(*(open(D+f) for f in('elo.tsv','elo2.tsv') if os.path.exists(D+f))):
    p=line.split('\t')
    if len(p)<3 or not p[0].isdigit(): continue
    N+=1;b=max(0,min(NB-1,(int(p[0])-800)//300));m=p[2].split();n=root;seen=set();k=0
    while n is not None:
        for st,o,c,sd in n.get('in',()):
            if (st,o,c) not in seen:
                seen.add((st,o,c));z=S((st,o,c))[b];z[0]+=1;z[1]+=p[1]==sd;z[2]+=p[1]=='d'
        if k>=len(m): break
        for good,T in n.get('ck',{}).items():
            bad=m[k] not in good
            for t in T: z=S(t)[b];z[4]+=1;z[3]+=bad
        n=n.get('k',{}).get(m[k]);k+=1
print(N,'games')
j=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
for st,R in books.items():
    for r in R:
        if r['t']=='op':
            r['b']=S((st,r['id'],None))
            for c in r['chs']: c['b']=S((st,r['id'],c['n']))
    open(D+f'site/book-{st}.json','w').write('[\n'+',\n'.join(map(j,R))+'\n]\n')
for r in books['balanced']:
    if r['t']=='op': print(f"{r['id']:12}",' '.join(f"{z[1]/z[0]*100:3.0f}%/{z[3]/max(1,z[4])*100:2.0f}%({z[0]})" if z[0]>=40 else f'  -({z[0]})' for z in r['b']))
