"""Grow the repertoire tree: opponents' replies from real games, our replies from Stockfish. gen.py caro|vienna eps"""
import sys,json,chess,collections
sys.path.insert(0,'/home/claude/trainer')
from check import Eng
which,eps=sys.argv[1],float(sys.argv[2]);me=chess.WHITE if which=='vienna' else chess.BLACK
root={'caro':'e4 c6','vienna':'e4 e5 Nc3'}[which].split()
FORCE={'e4 c6 d4':'d5','e4 c6 d4 d5 e5':'Bf5','e4 c6 Nf3':'d5','e4 c6 Nc3':'d5','e4 c6 d4 d5 e5 Bf5 h4 h5 Bg5 Qb6 Bd3':'Qxd4'}
# The student's Vienna is e4, Nc3, f4 whatever Black does. Only 2...f5 and 2...d5 are better met by taking the pawn.
def forced(path):
    if path[:3]==['e4','e5','Nc3'] and len(path)==4 and path[3] not in('f5','d5'): return 'f4'
    return FORCE.get(' '.join(path))
E=Eng(1000000);kf=lambda b:' '.join(b.fen().split()[:3])
trie=collections.Counter();ng=0
for l in open('games.tsv'):
    p=l.rstrip('\n').split('\t')
    if len(p)<3: continue
    m=p[2].split()
    if m and m[-1] in('1-0','0-1','1/2-1/2','*'): m.pop()
    if m[:len(root)]!=root: continue
    ng+=1
    for i in range(1,min(len(m),22)+1): trie[tuple(m[:i])]+=1
kids=collections.defaultdict(collections.Counter);seen={}
order=sorted((t for t,c in trie.items() if c>=2),key=len)
bd={():chess.Board()}
for t in order:
    b=bd.get(t[:-1])
    if b is None: continue
    try: mv=b.parse_san(t[-1])
    except Exception: continue
    kids[kf(b)][b.san(mv)]+=trie[t];c=b.copy(stack=False);c.push(mv);bd[t]=c
del bd
print(which,ng,'games',len(kids),'positions',flush=True)
ourc={}
def ours(b,path):
    k=kf(b)
    if k in ourc: return ourc[k]
    f=forced(path)
    if not f:
        an=E.an(b);sg=1 if me else -1;best=an[0][2]*sg
        ok=[s for u,s,c,_ in an if best-c*sg<=(12 if abs(best)<150 else 25)];h=kids[k]
        f=max(ok,key=lambda s:(h[s] if h[s]>=5 else 0,-ok.index(s)))
    ourc[k]=f;return f
lines=[]
def walk(b,path,reach,onpath):
    if b.is_game_over(): lines.append((path,reach));return
    if b.turn==me:
        s=ours(b,path);c=b.copy(stack=False);c.push_san(s);return walk(c,path+[s],reach,onpath)
    h=kids[kf(b)];n=sum(h.values());ply=len(path);an=None
    def stop():
        if ply>=20 or (ply>=16 and reach<eps*2): return True
        e=E.an(b)[0][2]*(1 if me else -1);return e>=300 and ply>=9
    if stop(): lines.append((path,reach));return
    pick={}
    for s,c in h.most_common(14):
        sh=c/n
        if n>=20 and (reach*sh>=eps or (ply<=3 and sh>=.004) or (ply<=6 and sh>=.03 and reach*sh>=.0015)): pick[s]=sh
    e=E.an(b);top=e[0][1]
    if reach>=eps*4 and top not in pick and ply<=11: pick[top]=max(h[top],.5)/max(n,1)
    if not pick:
        s=h.most_common(1)[0][0] if n>=8 else top;pick={s:1}
        for s in pick: c=b.copy(stack=False);c.push_san(s);walk(c,path+[s],reach,onpath)
        return
    for s,sh in sorted(pick.items(),key=lambda x:-x[1]): c=b.copy(stack=False);c.push_san(s);walk(c,path+[s],reach*sh,onpath)
b=chess.Board()
for s in root: b.push_san(s)
walk(b,list(root),1.0,())
json.dump(dict(games=ng,lines=[[p,r] for p,r in lines],kids={k:dict(v.most_common(12)) for k,v in kids.items() if sum(v.values())>=8}),open(f'tree_{which}.json','w'))
print(len(lines),'lines',flush=True)
for p,r in lines: print(f"{r*100:6.2f}% ",' '.join(p[len(root):]))

if E.e: E.e.quit()
