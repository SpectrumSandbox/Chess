"""tree_*.json + notes.py -> site/book.json"""
import json,re,os,sys,chess,chess.svg
sys.path.insert(0,'/home/claude/trainer')
from check import Eng
from notes import CH,NOTES,ROOTS
D='/home/claude/trainer/';E=Eng(500000)
from ops import OPS as SIDE
STYLES=[x for x in('','attacking','solid')]
OPS=[dict(id='vienna',name='Vienna 1.e4 e5 2.Nc3',side='w',root='e4 e5 Nc3',t='vienna'),dict(id='caro-kann',name='Caro-Kann 1...c6',side='b',root='e4 c6',t='caro')]+[dict(id=o[0],name=o[1],side=o[2],root=o[3],t=o[0],skip=o[4].split(),plan=o[5]) for o in SIDE]
# the openings each style suggests; the first match for the moves so far is the recommendation
REC={'':'vienna sicilian-gp french-w caro-w scandi-w e4-other caro-kann d4nf6-b f4d5-b c4e5-b nf3d5-b nc3d5-b b3e5-b',
'attacking':'vienna sicilian-gp french-w caro-w alien-w scandi-w e4-other sicilian-b dutch-b f4e5-b c4e5-b nf3d5-b nc3d5-b b3e5-b',
'solid':'london-w caro-kann d4d5-b f4d5-b c4e5-b nf3d5-b nc3d5-b b3e5-b'}
import collections
FIRST=collections.Counter();NG=0
for l in open(D+'all.tsv'):
    p=l.split('\t');m=p[2].split()[:9] if len(p)>2 else []
    NG+=1
    for i in range(1,10): FIRST[' '.join(m[:i])]+=len(m)>=i
def weight(o):
    r=o['root'].split();q=1.0
    for i in range(len(r)):
        if (i%2==0)!=(o['side']=='w'): q*=FIRST[' '.join(r[:i+1])]/max(1,FIRST[' '.join(r[:i])] if i else NG)
    if o.get('skip'): q*=1-sum(FIRST[o['root']+' '+x] for x in o['skip'])/FIRST[o['root']]
    return q
P=[];idx={};kf=lambda b:' '.join(b.fen().split()[:3])
def pos(b):
    k=kf(b)
    if k not in idx: idx[k]=len(P);P.append([b.fen()])
    return idx[k]
prev_cap=[False]
eco={}
for f in 'abcde':
    for l in open(D+f'eco/{f}.tsv').read().split('\n')[1:]:
        if '\t' not in l: continue
        _,n,pg=l.split('\t');b=chess.Board()
        for t in pg.split():
            if not t.endswith('.'): b.push_san(t)
        eco[kf(b)]=n
for ST in STYLES:
  recs=[];keys=set();P.clear();idx.clear();BM=collections.defaultdict(set)
  for o in OPS:
      fn=next((f for f in((D+f"tree_{o['t']}-{ST}.json") if ST else '',D+f"tree_{o['t']}.json") if f and os.path.exists(f)),None)
      if not fn: print('missing',o['id']);continue
      T=json.load(open(fn));K=T['kids'];n0=len(o['root'].split());me=o['side']=='w';L=[]
      rows=[];nt={};used=set()
      for full,txt in [(o['root']+' '+x,y) for x,y in NOTES.get(o['t'],{}).items()]+[(x,y) for x,y in ROOTS.items() if o['root'].startswith(x)]:
          b=chess.Board();*pre,la=full.split()
          for x in pre: b.push_san(x)
          nt.setdefault((kf(b),b.san(b.parse_san(la))),txt)
      seen_ply={}
      def share(path):
          b=chess.Board();q=1.0
          for i,x in enumerate(o['root'].split()+path.split()):
              if i>=n0 and b.turn!=me: h=K.get(kf(b),{});q*=h.get(x,0)/max(1,sum(h.values()))
              b.push_san(x)
          return q
      for p,r in T['lines']:
          b=chess.Board();ms=[];ps=[pos(b)];errs=[];ec=None;pm=None;prev_cap[0]=False
          for i,s in enumerate(p):
              mv=b.parse_san(s);sfx=' '.join(p[n0:i+1]);mine=b.turn==me;c=nt.get((kf(b),s))
              if mine and i>=n0:
                  h=K.get(kf(b));n=sum(h.values()) if h else 0
                  if n>=20:
                      an=E.an(b);sg=1 if me else -1;good=[q for u,q,v,_ in an if (an[0][2]-v)*sg<=40]+[s];errs.append(1-sum(h.get(q,0) for q in set(good))/n)
              BM[ps[-1]].add(mv.uci()) if mine else None;cap=b.is_capture(mv);ms.append([b.san(mv),mv.uci()]+([c] if c else []));b.push(mv);ps.append(pos(b));prev_cap[0]=cap;pm=mv
              if kf(b) in eco: ec=eco[kf(b)]
          path=' '.join(p[n0:]);ch=max((c for c in CH[o['t']] if path.startswith(c[0])),key=lambda c:len(c[0])) if o['t'] in CH else None
          rows.append([p,r,ms,ps,errs,ec,ch])
      if o['t'] not in CH: # name variations after the opponent's first choices
          opp=[i for i in range(n0,n0+5) if (i%2==0)!=me];g=collections.defaultdict(list)
          for x in rows: g[tuple(x[0][:opp[0]+1])].append(x)
          out={}
          for k,xs in g.items():
              if len(xs)>=6 and len({tuple(x[0][:opp[1]+1]) for x in xs})>1:
                  for x in xs: out.setdefault(tuple(x[0][:opp[1]+1]),[]).append(x)
              else: out[k]=xs
          nm={}
          for k,xs in out.items():
              b=chess.Board();e=None
              for s in k:
                  b.push_san(s);e=eco.get(kf(b),e)
              i=len(k)-1;mvs=' '.join(f"{q//2+1}{'...' if q%2 else '.'}{k[q]}" for q in opp if q<len(k))
              lab=mvs+(', '+e.split(': ')[-1] if e and e.split(': ')[-1].split(' ')[0] not in o['name'] else '')
              for x in xs: x[6]=(' '.join(k[n0:]),lab,o['plan'])
      if o['t'] in CH:
        pf=[c[0] for c in CH[o['t']]];fr={}
        for c in CH[o['t']]:
          kids=[q for q in pf if q!=c[0] and q.startswith(c[0]) and not any(z!=q and z!=c[0] and q.startswith(z) and z.startswith(c[0]) for z in pf)]
          fr[c[1]]=fr.get(c[1],0)+max(0,share(c[0])-sum(share(q) for q in kids))
      else: fr={x[6][1]:share(x[6][0]) for x in rows}
      chs={}
      for x in rows: chs.setdefault(x[6][1],[]).append(x)
      for name,xs in chs.items():
          com=os.path.commonprefix([x[0] for x in xs]) if len(xs)>1 else xs[0][0][:max(n0+2,len(xs[0][6][0].split())+n0)]
          for x in xs:
              br=[]
              for i in range(len(com),len(x[0])):
                  if (i%2==0)!=me and len({y[0][i] for y in xs if len(y[0])>i and y[0][:i]==x[0][:i]})>1: br.append(f"{i//2+1}{'...' if i%2 else '.'}{x[0][i]}")
              if not br:
                  br=[f"{i//2+1}{'...' if i%2 else '.'}{x[0][i]}" for i in range(n0,min(len(x[0]),n0+5)) if (i%2==0)!=me][-2:]
              x.append(', '.join(br))
          for x in xs:
              p,r,ms,ps,errs,ec,ch,nm=x
              sub=(ec or '').split(': ')[-1]
              k=re.sub(r'[^a-z0-9]+','-',((o['id'][:2] if o['t'] in CH else o['id'])+' '+' '.join(m[1] for m in ms[n0:]))).strip('-');assert k not in keys;keys.add(k)
              L.append(dict(k=k,ch=name,n=nm,eco=ec or '',idea=ch[2],r=round(r,5),h=round(sum(errs)/len(errs),3) if errs else 0,m=ms,p=ps))
      dup={}
      for l in L: dup.setdefault((l['ch'],l['n']),[]).append(l)
      for q in dup.values():
          if len(q)>1:
              for l in q: l['n']+=', by '+' '.join((f"{i//2+1}." if i%2==0 else '')+m[0] for i,m in enumerate(l['m'][:6]) if i>=n0-(1 if o['side']=='b' else 0))
      assert len({(l['ch'],l['n']) for l in L})==len(L),[ (l['ch'],l['n']) for l in L if sum((q['ch'],q['n'])==(l['ch'],l['n']) for q in L)>1]
      cl=[]
      for name,xs in chs.items():
          q=[l for l in L if l['ch']==name];R=sum(l['r'] for l in q);com=os.path.commonprefix([x[0] for x in xs]);com=com if len(xs)>1 else com[:n0+3]
          mvt=' '.join((f"{i//2+1}." if i%2==0 else '')+s for i,s in enumerate(com))
          cl.append(dict(n=name,mv=mvt,r=round(fr[name],5),h=round(sum(l['h']*l['r'] for l in q)/R,3)))
      recs.append(dict(t='op',w=round(weight(o),5),rec=int(o['id'] in REC[ST].split()),id=o['id'],name=o['name'],side=o['side'],root=o['root'],games=T['games'],chs=cl));recs+=[dict(t='line',op=o['id'],**l) for l in L];print(o['id'],len(L),'lines',len(cl),'variations')
  for pi,(f,) in enumerate(P):
      b=chess.Board(f)
      if b.is_checkmate(): recs.append(dict(t='pos',f=f,e=-10000 if b.turn else 10000,a=[]));continue
      an=E.an(b);an=an+[[u,b.san(chess.Move.from_uci(u)),E.an(b,u)[0][2],''] for u in sorted(BM[pi]) if u not in {x[0] for x in an}] # always score the book move;
      recs.append(dict(t='pos',f=f,e=an[0][2],a=[[s,c] for u,s,c,_ in an]))
  j=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
  open(D+f"site/book-{ST or 'balanced'}.json",'w').write('[\n'+',\n'.join(map(j,recs))+'\n]\n')
  print(ST or 'balanced',len(P),'positions')
pc={('w' if s.isupper() else 'b')+s.lower():re.sub(r' (id|class)="[^"]*"','',chess.svg.PIECES[s]) for s in 'KQRBNPkqrbnp'}
open(D+'site/pieces.js','w').write('// Piece drawings by Colin M.L. Burnett (Cburnett), used under the BSD licence.\nconst PIECES='+json.dumps(pc,indent=1)+';\n')
if E.e:E.e.quit()
