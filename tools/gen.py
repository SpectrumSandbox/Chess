"""Grow the repertoire tree: opponents' replies from real games, our replies from Stockfish. gen.py caro|vienna eps"""
import sys,json,chess,collections
sys.path.insert(0,'/home/claude/trainer')
from check import Eng
from ops import OPS,SETUP
SAC='SAC' in __import__('os').environ # Alien Gambit: sacrifice whatever Black replies
which,eps=sys.argv[1],float(sys.argv[2]);STYLE=sys.argv[3] if len(sys.argv)>3 else '';SP=next((o for o in OPS if o[0]==which),None)
me=(chess.WHITE if SP[2]=="w" else chess.BLACK) if SP else chess.WHITE if which=='vienna' else chess.BLACK
skip=set(SP[4].split()) if SP else set()
root=SP[3].split() if SP else {'caro':'e4 c6','vienna':'e4 e5 Nc3'}[which].split()
FILE='all.tsv' if SP and which!='alien-w' else 'games.tsv'
if __import__('os').path.exists(f'pre_{which}.tsv'): FILE=f'pre_{which}.tsv'
FORCE={'e4 c6 d4':'d5','e4 c6 d4 d5 e5':'Bf5','e4 c6 Nf3':'d5','e4 c6 Nc3':'d5','e4 c6 d4 d5 e5 Bf5 h4 h5 Bg5 Qb6 Bd3':'Qxd4'}
# The student's Vienna is e4, Nc3, f4 whatever Black does. Only 2...f5 and 2...d5 are better met by taking the pawn.
def forced(path):
    if which=='alien-w' and path[:len(root)]==root and len(path)==len(root)+1 and (path[-1]=='h6' or SAC): return 'Nxf7'
    if path[:3]==['e4','e5','Nc3'] and len(path)==4 and path[3] not in('f5','d5'): return 'f4'
    if path[:3]==['e4','c5','Nc3'] and len(path)==4 and path[3] in('Nc6','d6','e6','a6','g6'): return 'f4'
    return FORCE.get(' '.join(path))
E=Eng(500000 if SP or STYLE else 1000000);kf=lambda b:' '.join(b.fen().split()[:3])
trie=collections.Counter();ng=0
for l in open(FILE):
    p=l.rstrip('\n').split('\t')
    if len(p)<3: continue
    m=p[2].split()
    if m and m[-1] in('1-0','0-1','1/2-1/2','*'): m.pop()
    if m[:len(root)]!=root or (skip and len(m)>len(root) and m[len(root)] in skip): continue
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
VAL={1:1,2:3,3:3,4:5,5:9,6:0}
def taste(b,san):
    "how well a move fits a style; only ever compares moves that Stockfish already rates close to the best"
    mv=b.parse_san(san);p=b.piece_type_at(mv.from_square);c=b.copy(stack=False);c.push(mv);col=b.turn;f=chess.square_file(mv.to_square);rk=chess.square_rank(mv.to_square);rk=rk if col else 7-rk;fr=chess.square_rank(mv.from_square);fr=fr if col else 7-fr
    cap=b.piece_type_at(mv.to_square);k=c.king(not col);zone=set(chess.SQUARES[i] for i in chess.SquareSet(chess.BB_KING_ATTACKS[k]))|{k}
    hits=set(c.attacks(mv.to_square));castle=b.is_castling(mv);trade=cap and VAL[cap]==VAL[p] and p!=1;sac=p!=6 and c.is_attacked_by(not col,mv.to_square) and not cap and (p==1 and not c.is_attacked_by(col,mv.to_square))
    big=any(c.piece_at(x) and c.piece_at(x).color!=col and VAL[c.piece_type_at(x)]>VAL[p] for x in hits)
    if STYLE=='attacking': return 1.5*c.is_check()+1.5*(rk>=4)+1.5*(p==1 and f>=5 and rk>=3)+1.2*big+1.0*bool(hits&zone)+1.5*bool(sac)+(1 if castle and f==2 else .3 if castle else 0)-1.2*bool(trade)-3*(cap==5 and p==5)-1.2*(rk<fr)
    return 3*castle+1.5*bool(trade)+1.5*(cap==5 and p==5)-2.5*(p==1 and f>=5 and rk>=3)+1.0*(p in(2,3) and fr==0)+.8*(p==1 and rk==2 and 2<=f<=4)-1.0*(rk>=4 and not cap)-1.5*bool(sac)-1.0*(p==5 and not cap)
def setup(b):
    if which not in SETUP: return None
    order,tol=SETUP[which];an=E.an(b);sg=1 if me else -1;best=an[0][2]*sg
    if best>120: return None # the opponent slipped, so punish it instead
    legal={b.san(m).rstrip('+'):m for m in b.legal_moves}
    for s in order:
        if s in legal and not b.gives_check(legal[s]):
            c=next((c for u,q,c,_ in an if q==s),None)
            if c is None: c=E.an(b,legal[s].uci())[0][2]
            if best-c*sg<=tol[s]: return s
    return None
def ours(b,path):
    k=kf(b)
    if k in ourc: return ourc[k]
    f=forced(path) or setup(b)
    if STYLE and f not in('f4','d5','Nxf7') and which not in SETUP: f=None
    trap=which in('stafford-b','blackburne-b') # trap openings: play what people play them for, up to 0.8 pawns off the best
    if STYLE and not f and not trap:
        an=E.an(b);sg=1 if me else -1;best=an[0][2]*sg;h=kids[k];n=sum(h.values()) or 1;tol=(35 if STYLE=='attacking' else 25) if abs(best)<150 else 20
        f=max(((taste(b,s)-(best-c*sg)/14+2*h[s]/n,s) for u,s,c,_ in an if best-c*sg<=tol))[1]
    if not f:
        an=E.an(b);sg=1 if me else -1;best=an[0][2]*sg
        ok=[s for u,s,c,_ in an if best-c*sg<=(80 if trap and best<100 else 12 if abs(best)<150 else 25)];h=kids[k]
        f=max(ok,key=lambda s:(h[s] if h[s]>=5 else 0,-ok.index(s)))
    ourc[k]=f;return f
lines=[]
def walk(b,path,reach,onpath):
    if b.is_game_over(): lines.append((path,reach));return
    if b.turn==me:
        s=ours(b,path);c=b.copy(stack=False);c.push_san(s);return walk(c,path+[s],reach,onpath)
    h=kids[kf(b)];n=sum(h.values());ply=len(path);an=None
    def stop():
        if ply>=(max(16,len(root)+11) if SP else 20) or (ply>=(max(13,len(root)+7) if SP else 16) and reach<eps*2): return True
        e=E.an(b)[0][2]*(1 if me else -1);return e>=(9000 if which in('stafford-b','blackburne-b') else 300) and ply>=9
    if stop(): lines.append((path,reach));return
    pick={}
    for s,c in h.most_common(14):
        sh=c/n
        if n>=(8 if SP else 20) and (reach*sh>=eps or (not SP and (ply<=3 and sh>=.004 or ply<=6 and sh>=.03 and reach*sh>=.0015)) or (SP and ply<=len(root)+1 and sh>=.02)): pick[s]=sh
    e=E.an(b);top=e[0][1]
    if skip and len(path)==len(root) and top in skip: top=max((x for x in h),key=h.get)
    if reach>=eps*4 and top not in pick and ply<=11: pick[top]=max(h[top],.5)/max(n,1)
    if not pick:
        s=h.most_common(1)[0][0] if n>=8 else top;pick={s:1}
        for s in pick: c=b.copy(stack=False);c.push_san(s);walk(c,path+[s],reach,onpath)
        return
    for s,sh in sorted(pick.items(),key=lambda x:-x[1]): c=b.copy(stack=False);c.push_san(s);walk(c,path+[s],reach*sh,onpath)
b=chess.Board()
for s in root: b.push_san(s)
walk(b,list(root),1.0,())
json.dump(dict(games=ng,lines=[[p,r] for p,r in lines],kids={k:dict(v.most_common(12)) for k,v in kids.items() if sum(v.values())>=8}),open(f'tree_{which}{"-sac" if SAC else ""}{"-"+STYLE if STYLE else ""}.json','w'))
print(len(lines),'lines',flush=True)
for p,r in lines: print(f"{r*100:6.2f}% ",' '.join(p[len(root):]))

if E.e: E.e.quit()
