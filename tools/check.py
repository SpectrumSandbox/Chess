#!/usr/bin/env python3
"""check.py w|b file.txt [--nodes N]   verify a repertoire file.   check.py eval "SAN SAN ..." [--nodes N]   ask the engine."""
import sys,re,sqlite3,fcntl,json,chess,chess.engine,os,time
SF="/home/claude/sf/src/stockfish"; D="/home/claude/trainer"
def parse(path):
    out=[];cur=None
    for n,l in enumerate(open(path),1):
        l=l.strip()
        if not l or l.startswith('#'): continue
        m=re.match(r'\[(\w+) "(.*)"\]$',l)
        if m:
            if cur is None or cur['text']: cur={'tags':{},'text':'','ln':n}; out.append(cur)
            cur['tags'][m[1]]=m[2]
        else:
            if l.startswith('['): sys.exit(f"{path}:{n} bad tag line: {l}")
            cur['text']+=' '+l
    for g in out:
        b=chess.Board();g['moves']=[]
        for t in re.findall(r'\{[^}]*\}|[^\s{}]+',g['text']):
            if t[0]=='{': g['moves'][-1]['c']=t[1:-1].strip(); continue
            t=re.sub(r'^\d+\.+','',t).rstrip('!?')
            if not t or t=='*': continue
            try: mv=b.parse_san(t)
            except Exception as e: sys.exit(f"{path}:{g['ln']} [{g['tags'].get('Name')}] illegal move {t} at ply {b.ply()+1}: {e}\n  {b.fen()}")
            g['moves'].append({'san':b.san(mv),'uci':mv.uci(),'epd':b.epd(),'ply':b.ply()});b.push(mv)
    return out
class Eng:
    def __init__(s,nodes):
        s.nodes=nodes;s.e=None
        s.db=sqlite3.connect(D+"/cache.db",timeout=120);s.db.execute("create table if not exists c(k text primary key,v text)");s.db.commit()
    def an(s,b,mv=None):
        "list of (uci,san,cpwhite,pv) best first; or for a single forced move"
        k=f"{b.epd()}|{s.nodes}|{mv or ''}"
        r=None
        for nn in sorted({s.nodes,1000000,4000000} if s.nodes<=1000000 else {s.nodes},reverse=True): # reuse any deeper answer
            r=r or s.db.execute("select v from c where k=?",(f"{b.epd()}|{nn}|{mv or ''}",)).fetchone()
        if r: return json.loads(r[0])
        lock=None
        while lock is None:
            for i in (0,1):
                f=open(f"{D}/.lock{i}","w")
                try: fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB);lock=f;break
                except BlockingIOError: f.close()
            else: time.sleep(.05)
        if not s.e: s.e=chess.engine.SimpleEngine.popen_uci(SF);s.e.configure({"Hash":256})
        if mv: inf=[s.e.analyse(b,chess.engine.Limit(nodes=s.nodes//2),root_moves=[chess.Move.from_uci(mv)])]
        else: inf=s.e.analyse(b,chess.engine.Limit(nodes=s.nodes),multipv=5)
        lock.close()
        v=[(i['pv'][0].uci(),b.san(i['pv'][0]),i['score'].white().score(mate_score=10000),b.variation_san(i['pv'][:8])) for i in inf if i.get('pv')]
        s.db.execute("insert or replace into c values(?,?)",(k,json.dumps(v)));s.db.commit();return v
def main():
    a=sys.argv[1:];nodes=1000000
    if '--nodes' in a: i=a.index('--nodes');nodes=int(a[i+1]);del a[i:i+2]
    E=Eng(nodes)
    if a[0]=='eval':
        b=chess.Board()
        for t in a[1].split():
            t=re.sub(r'^\d+\.+','',t).rstrip('!?')
            if t: b.push_san(t)
        print(b.fen(),'| scores are centipawns, + is good for White')
        for u,s,c,pv in E.an(b): print(f"{s:7}{c:+5}  {pv}")
        E.e and E.e.quit();return
    me=a[0]=='w';L=parse(a[1]);tree={};bad=0
    for g in L:
        nm=g['tags'].get('Name')
        for t in('Chapter','Name','Idea'):
            if t not in g['tags']: print("MISSING TAG",t,nm);bad+=1
        if (g['moves'][-1]['ply']%2==0)!=me: print("LINE MUST END ON OUR MOVE:",nm);bad+=1
        for i,m in enumerate(g['moves']):
            n=tree.setdefault(m['epd'],{'ply':m['ply'],'m':{},'path':' '.join(x['san'] for x in g['moves'][:i])})
            n['m'].setdefault(m['uci'],[m['san'],nm])
            if len(m.get('c',''))>220: print("COMMENT OVER 220 CHARS:",nm,m['san']);bad+=1
    for epd,n in tree.items():
        ours=(n['ply']%2==0)==me;b=chess.Board();b.set_epd(epd);sg=1 if b.turn else -1
        if ours and len(n['m'])>1: print("CONFLICT two answers for us after:",n['path'],n['m']);bad+=1
        an=E.an(b);best=an[0][2]*sg;sc={u:c*sg for u,s,c,_ in an}
        if ours:
            for u,(s,nm) in n['m'].items():
                c=sc.get(u)
                if c is None: c=E.an(b,u)[0][2]*sg
                if best-c>(20 if n['ply']>5 else 45): print(f"WEAK  {s} loses {best-c}cp vs {an[0][1]} ({best:+} for us) after: {n['path']}   [{nm}]  best pv: {an[0][3]}");bad+=1
        elif n['ply']<=16:
            miss=[f"{s}({(best-c*sg)}cp worse)" for u,s,c,_ in an if u not in n['m'] and best-c*sg<=(25 if n['ply']>9 else 40)]
            if miss: print(f"gap   ply{n['ply']} after: {n['path']} | covered {[v[0] for v in n['m'].values()]} | uncovered: {', '.join(miss)}")
    print(f"{len(L)} lines, {len(tree)} positions, {bad} problems")
    if E.e: E.e.quit()
if __name__=='__main__': main()
