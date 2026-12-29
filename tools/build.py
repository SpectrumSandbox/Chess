"""tree_*.json + notes.py -> site/book.json"""
import json,re,os,sys,chess,chess.svg
sys.path.insert(0,'/home/claude/trainer')
from check import Eng
from notes import CH,NOTES
D='/home/claude/trainer/';E=Eng(1000000)
OPS=[dict(id='caro-kann',name='Caro-Kann',side='b',root='e4 c6',t='caro'),dict(id='vienna',name='Vienna Game',side='w',root='e4 e5 Nc3',t='vienna')]
P=[];idx={};kf=lambda b:' '.join(b.fen().split()[:3])
def pos(b):
    k=kf(b)
    if k not in idx: idx[k]=len(P);P.append([b.fen()])
    return idx[k]
NM={1:'pawn',2:'knight',3:'bishop',4:'rook',5:'queen',6:'king'};V={1:1,2:3,3:3,4:5,5:9,6:99}
def auto(b,mv,prev):
    "a note that is true by construction, read off the board"
    c=b.copy();san=b.san(mv);me=b.turn;pc=b.piece_type_at(mv.from_square);out=[]
    if b.is_castling(mv): out.append('Castles, so the king is safe and the rook joins the game.')
    cap=b.piece_type_at(mv.to_square) or (1 if b.is_en_passant(mv) else 0)
    c.push(mv)
    if cap: out.append(('Recaptures the ' if prev and prev.to_square==mv.to_square and prev_cap[0] else 'Takes the ')+NM[cap]+' on '+chess.square_name(mv.to_square)+'.')
    if c.is_check(): out.append('It comes with check.')
    was={s for s in chess.SQUARES if b.piece_at(s) and b.piece_at(s).color!=me and b.is_attacked_by(me,s) and any(True for a in b.attackers(me,s))}
    hits=[]
    for s in c.attacks(mv.to_square):
        q=c.piece_at(s)
        if q and q.color!=me and q.piece_type!=6:
            loose=not c.is_attacked_by(not me,s)
            if V[q.piece_type]>V[pc] or (loose and s not in was): hits.append(f"the {NM[q.piece_type]} on {chess.square_name(s)}")
    if hits: out.append('Attacks '+' and '.join(hits[:2])+'.')
    a=[NM[b.piece_type_at(mv.from_square)]]
    if not cap and not hits and b.is_attacked_by(not me,mv.from_square) and pc>1 and any(V[b.piece_type_at(x)]<V[pc] for x in b.attackers(not me,mv.from_square)): out.append(f'Moves the {NM[pc]} away from the attack.')
    pins=[s for s in c.attacks(mv.to_square) if c.piece_at(s) and c.piece_at(s).color!=me and c.is_pinned(not me,s) and not b.is_pinned(not me,s)] if pc in(3,4,5) else []
    if pins: out.append(f"Pins the {NM[c.piece_type_at(pins[0])]} on {chess.square_name(pins[0])} to the king.")
    if not out:
        back=0 if me else 7
        if pc in(2,3) and chess.square_rank(mv.from_square)==back: out.append(f'Develops the {NM[pc]}.')
        elif pc==1:
            f=[chess.square_name(s) for s in c.attacks(mv.to_square)];ctr=[s for s in f if s in('d4','e4','d5','e5')]
            hit=[s for s in c.attacks(mv.to_square) if c.piece_at(s) and c.piece_at(s).color!=me]
            if hit: out.append('Challenges the pawn on '+chess.square_name(hit[0])+'.')
            elif chess.square_name(mv.to_square) in('d4','e4','d5','e5'): out.append('Claims space in the centre.')
            elif ctr: out.append('Supports the centre and controls '+' and '.join(ctr)+'.')
            else: out.append('A useful pawn move that covers '+' and '.join(f)+'.')
        else: out.append(f'Improves the {NM[pc]}.')
    return ' '.join(out[:3])
prev_cap=[False]
eco={}
for f in 'bc':
    for l in open(D+f'eco/{f}.tsv').read().split('\n')[1:]:
        if '\t' not in l: continue
        _,n,pg=l.split('\t');b=chess.Board()
        for t in pg.split():
            if not t.endswith('.'): b.push_san(t)
        eco[kf(b)]=n
ops=[];recs=[];keys=set()
for o in OPS:
    T=json.load(open(D+f"tree_{o['t']}.json"));K=T['kids'];n0=len(o['root'].split());me=o['side']=='w';L=[]
    rows=[]
    for p,r in T['lines']:
        b=chess.Board();ms=[];ps=[pos(b)];errs=[];ec=None;pm=None;prev_cap[0]=False
        for i,s in enumerate(p):
            mv=b.parse_san(s);sfx=' '.join(p[n0:i+1]);mine=b.turn==me;c=NOTES[o['t']].get(sfx)
            if mine and i>=n0:
                if not c: c=auto(b,mv,pm)
                h=K.get(kf(b));n=sum(h.values()) if h else 0
                if n>=20:
                    an=E.an(b);sg=1 if me else -1;good=[q for u,q,v,_ in an if (an[0][2]-v)*sg<=40]+[s];errs.append(1-sum(h.get(q,0) for q in set(good))/n)
            cap=b.is_capture(mv);ms.append([b.san(mv),mv.uci()]+([c] if c else []));b.push(mv);ps.append(pos(b));prev_cap[0]=cap;pm=mv
            if kf(b) in eco: ec=eco[kf(b)]
        path=' '.join(p[n0:]);ch=max((c for c in CH[o['t']] if path.startswith(c[0])),key=lambda c:len(c[0]))
        rows.append([p,r,ms,ps,errs,ec,ch])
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
            k=re.sub(r'[^a-z0-9]+','-',(o['id'][:2]+' '+' '.join(m[1] for m in ms[n0:]))).strip('-');assert k not in keys;keys.add(k)
            L.append(dict(k=k,ch=name,n=nm,eco=ec or '',idea=ch[2],r=round(r,5),h=round(sum(errs)/len(errs),3) if errs else 0,m=ms,p=ps))
    assert len({(l['ch'],l['n']) for l in L})==len(L),[ (l['ch'],l['n']) for l in L if sum((q['ch'],q['n'])==(l['ch'],l['n']) for q in L)>1]
    cl=[]
    for name,xs in chs.items():
        q=[l for l in L if l['ch']==name];R=sum(l['r'] for l in q);com=os.path.commonprefix([x[0] for x in xs]);com=com if len(xs)>1 else com[:n0+3]
        mvt=' '.join((f"{i//2+1}." if i%2==0 else '')+s for i,s in enumerate(com))
        cl.append(dict(n=name,mv=mvt,r=round(R,5),h=round(sum(l['h']*l['r'] for l in q)/R,3)))
    recs.append(dict(t='op',id=o['id'],name=o['name'],side=o['side'],root=o['root'],games=T['games'],chs=cl));recs+=[dict(t='line',op=o['id'],**l) for l in L];print(o['id'],len(L),'lines',len(cl),'variations')
for f, in P:
    b=chess.Board(f);an=E.an(b);recs.append(dict(t='pos',f=f,e=an[0][2],a=[[s,c] for u,s,c,_ in an]))
if E.e:E.e.quit()
j=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
open(D+'site/book.json','w').write('[\n'+',\n'.join(map(j,recs))+'\n]\n')
pc={('w' if s.isupper() else 'b')+s.lower():re.sub(r' (id|class)="[^"]*"','',chess.svg.PIECES[s]) for s in 'KQRBNPkqrbnp'}
open(D+'site/pieces.js','w').write('// Piece drawings by Colin M.L. Burnett (Cburnett), used under the BSD licence.\nconst PIECES='+json.dumps(pc,indent=1)+';\n')
print(len(P),'positions',os.path.getsize(D+'site/book.json'),'bytes')
