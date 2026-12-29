import json,sys,chess
sys.path.insert(0,'/home/claude/trainer')
from check import Eng
w=sys.argv[1];T=json.load(open(f'tree_{w}{sys.argv[2] if len(sys.argv)>2 else ''}.json'));me=w=='vienna';n=3 if me else 2;E=Eng(4000000);seen=set();bad=[]
for p,r in T['lines']:
    b=chess.Board()
    for i,s in enumerate(p):
        if i>=n and b.turn==me and b.epd() not in seen:
            seen.add(b.epd());an=E.an(b);sg=1 if me else -1;c=next((c for u,q,c,_ in an if q==s),None)
            if c is None: c=E.an(b,b.parse_san(s).uci())[0][2]
            l=(an[0][2]-c)*sg
            if l>20: bad.append((l,' '.join(p[n:i]),s,an[0][1],an[0][2]*sg,c*sg));print('WEAK',*bad[-1],flush=True)
        b.push_san(s)
print('DONE',len(seen),'decisions',len(bad),'over 20cp',flush=True)
if E.e:E.e.quit()
