# (move prefix after the root, variation name, plan)
CH={'caro':[
('d4 d5 e5','Advance: other fourth moves','White has space, but your bishop is already outside the pawn chain. Play ...e6 and ...c5 to attack the base of the chain on d4.'),
('d4 d5 e5 Bf5 Nf3','Advance: Short System','Solid development for both sides. Strike at d4 with ...c5 and ...Nc6, then finish developing on the kingside.'),
('d4 d5 e5 Bf5 Bd3','Advance: 4.Bd3','White swaps off your problem piece for free. With the light bishops gone, ...e6 and ...c5 give you an easy game.'),
('d4 d5 e5 Bf5 h4','Advance: 4.h4','White wants to chase the bishop with g4. Stopping it with ...h5 keeps the bishop safe, then you play ...e6 and ...c5.'),
('d4 d5 e5 Bf5 Nc3','Advance: 4.Nc3','White may push g4 and attack the bishop. Stay calm, complete ...e6 and hit back with ...c5.'),
('d4 d5 e5 Bf5 g4','Advance: 4.g4','White gains time on the bishop but loosens the kingside. Fix the pawns with ...h5 and use the holes left behind.'),
('d4 d5 e5 Bf5 c4','Advance: 4.c4','White opens the centre early. Develop fast and put pressure on d4 and d5.'),
('d4 d5','Rare third moves','Take what is offered in the centre and develop normally.'),
('d4 d5 exd5','Exchange Variation','A balanced structure with an open c file. Develop actively with ...Nc6, ...Nf6 and ...Bg4.'),
('d4 d5 exd5 cxd5 c4','Panov Attack','White gets active pieces and often an isolated d4 pawn. Develop with pressure on d4 and aim for simplifications.'),
('d4 d5 Nc3','Classical 3.Nc3','After ...exf6 your king is very safe and your pieces come out easily. Play ...Bd6, castle and use the e file.'),
('d4 d5 Nd2','Modern 3.Nd2','This normally reaches the same positions as 3.Nc3. After ...exf6 play ...Bd6, castle and use the e file.'),
('d4 d5 f3','Fantasy Variation','White props up the centre with f3 but weakens the king. Open the position quickly with ...e5.'),
('Nf3','2.Nf3: other tries','Take the centre with ...d5 and develop the light bishop before playing ...e6.'),
('Nf3 d5 exd5','2.Nf3 with exchange on d5','An Exchange structure. Develop with ...Nc6 and ...Bg4 and put pressure on d4.'),
('Nf3 d5 e5','2.Nf3 with e5','You get an Advance structure with the bishop already active on g4. Follow with ...e6 and ...c5.'),
('Nf3 d5 Nc3','Two Knights Attack','White develops fast without d4. Trade on e4 and challenge the knight with ...Nf6 for a solid game.'),
('Nc3 d5 Nf3','Two Knights Attack','White develops fast without d4. Trade on e4 and challenge the knight with ...Nf6 for a solid game.'),
('Nc3','2.Nc3: other tries','Claim the centre with ...d5 at once and develop the light bishop actively.'),
('Nc3 d5 d4','Classical 3.Nc3','After ...exf6 your king is very safe and your pieces come out easily. Play ...Bd6, castle and use the e file.'),
('Bc4','Hillbilly Attack 2.Bc4','Your ...d5 gains time on the bishop. You get easy development and an equal centre.'),
('c4','Accelerated Panov 2.c4','White goes for quick piece play. Win back the d5 pawn with the knights and develop.'),
('d3','2.d3 systems','White plays slowly, so take the centre with ...d5 and ...e5 and develop behind it.'),
('f4','2.f4','White grabs space but weakens the king. Get the bishop to f5 and attack d4 with ...c5.'),
('','Rare second moves','Play ...d5 whenever you can, take your share of the centre and develop.')],
'vienna':[
('Nf6 f4','Vienna Gambit: other replies','You take the centre and open the f file for your rook.'),
('Nf6 f4 d5','Vienna Gambit 3...d5','The critical reply. Your e5 pawn cramps Black, and the half open f file gives you an attack once you castle.'),
('Nf6 f4 exf4','Vienna Gambit accepted','Your e5 push drives the knight away. Then win back f4 with a big lead in development.'),
('Nf6 f4 d6','Vienna Gambit 3...d6','Black stays solid but passive. Develop, castle and use your extra space.'),
('Nf6 f4 Nc6','Vienna Gambit 3...Nc6','Black gives you the centre. Take on e5 and roll the pawns forward with d4 and e5.'),
('Nc6 f4','2...Nc6 3.f4: other replies','The Vienna Gambit against 2...Nc6. Take the centre with d4 when you can and use the open f file.'),
('Nc6 f4 exf4','2...Nc6 3.f4 accepted','Black took the pawn, so develop fast. Nf3 stops the queen check, d4 takes the centre and your bishop aims at f7.'),
('Nc6 f4 d6','2...Nc6 3.f4 d6','Black stays solid but passive. Develop with Nf3, castle and use your extra space.'),
('Nc6 f4 Bc5','2...Nc6 3.f4 Bc5','The bishop stops you castling for now. Take on e5 or trade that bishop, then use the f file.'),
('Nc6 f4 Nf6','2...Nc6 3.f4 Nf6','You reach the normal Vienna Gambit. Take on e5 and build a big centre with d4 and e5.'),
('d6','2...d6 3.f4','Black stays solid but passive. Develop with Nf3, take the centre with d4 and castle.'),
('Bc5','2...Bc5 3.f4','The bishop stops you castling for now. Develop with Nf3, then chase or trade that bishop.'),
('Bb4','2...Bb4 3.f4','The bishop is not doing much on b4. Open the f file and develop quickly.'),
('c6','2...c6 3.f4','Black wants ...d5. Develop fast and be ready to open the centre.'),
('','Rare second moves','Develop quickly and open the centre with d4 while Black is behind.')]}
ROOTS={'e4 c6':'Prepares ...d5 with a pawn ready to recapture, and leaves the light bishop free to come out.',
'e4':'Takes the centre and opens lines for the queen and bishop.',
'e4 e5 Nc3':'Guards e4 and keeps the f pawn free, so f4 is always in the air.'}
_C="""d4 d5|Attacks e4 and claims an equal share of the centre.
d4 d5 e5 Bf5|The light bishop gets outside the pawn chain before ...e6 shuts it in.
d4 d5 e5 Bf5 Nf3 e6|Supports d5 and opens the way for the dark bishop. ...c5 comes next.
d4 d5 e5 Bf5 f4 e6|Supports d5 and opens the way for the dark bishop. ...c5 comes next.
d4 d5 e5 Bf5 c3 e6|Supports d5 and opens the way for the dark bishop. ...c5 comes next.
d4 d5 e5 Bf5 Nc3 e6|Supports d5 and opens the way for the dark bishop. ...c5 comes next.
d4 d5 e5 Bf5 c4 e6|Supports d5 and opens the way for the dark bishop.
d4 d5 e5 Bf5 Bd3 Bxd3|Trades off White's best attacking bishop.
d4 d5 e5 Bf5 Bd3 Bxd3 Qxd3 e6|Keeps the centre solid and gets ready for ...c5.
d4 d5 e5 Bf5 Nf3 e6 Bd3 Bxd3|Trades off White's best attacking bishop.
d4 d5 e5 Bf5 Nf3 e6 Bd3 Bxd3 Qxd3 c5|The standard break. It attacks d4, the base of White's pawn chain.
d4 d5 e5 Bf5 Bd3 Bxd3 Qxd3 e6 f4 c5|The standard break. It attacks d4, the base of White's pawn chain.
d4 d5 e5 Bf5 Bd3 Bxd3 Qxd3 e6 Ne2 c5|The standard break. It attacks d4, the base of White's pawn chain.
d4 d5 e5 Bf5 Bd3 Bxd3 Qxd3 e6 c3 c5|The standard break. It attacks d4, the base of White's pawn chain.
d4 d5 e5 Bf5 Nf3 e6 Be2 c5|The standard break. It attacks d4, the base of White's pawn chain.
d4 d5 e5 Bf5 Nf3 e6 c3 c5|The standard break. It attacks d4, the base of White's pawn chain.
d4 d5 e5 Bf5 Nf3 e6 Bd3 Bxd3 Qxd3 c5 c3 Nc6|Adds a second attacker to d4.
d4 d5 e5 Bf5 Nf3 e6 Bd3 Bxd3 Qxd3 c5 c3 Nc6 O-O a6|Takes b5 away from White's queen and knight.
d4 d5 e5 Bf5 Nf3 e6 Be2 c5 c3 Nc6|Adds a second attacker to d4.
d4 d5 e5 Bf5 Nf3 e6 Be2 c5 c3 Nc6 O-O cxd4 cxd4 Bg4|Puts pressure on the knight that defends d4.
d4 d5 e5 Bf5 Nf3 e6 Nc3 c5|Hits d4 at once. The knight on c3 blocks the c pawn from supporting it.
d4 d5 e5 Bf5 Nf3 e6 Nc3 c5 Bb5+ Nd7|Blocks the check with a developing move.
d4 d5 e5 Bf5 Nf3 e6 Nc3 c5 Bb5+ Nd7 Be3 c4|Shuts off the bishop's way back to the kingside. Next ...a6 will question it.
d4 d5 e5 Bf5 Nf3 e6 Nc3 c5 Bb5+ Nd7 Be3 c4 O-O a6|The bishop must take on d7 or step back to a4.
d4 d5 e5 Bf5 h4 h5|Stops White from gaining space and time with g4 and h5.
d4 d5 e5 Bf5 h4 h5 Bd3 Bxd3 Qxd3 Qa5+|Makes White block the check before you go on with ...e6.
d4 d5 e5 Bf5 h4 h5 Bg5 Qb6|Attacks b2, which the bishop just stopped guarding, and also d4.
d4 d5 e5 Bf5 g4 Be4|Attacks the rook on h1 and makes White weaken the king with f3.
d4 d5 e5 Bf5 g4 Be4 f3 Bg6 h4 h5|Stops White's h5, which would chase the bishop again, and challenges g4.
d4 d5 e5 Bf5 g4 Be4 f3 Bg6 h4 h5 e6 Qd6|Attacks e6 and also eyes a check on g3.
d4 d5 e5 Bf5 c4 e6 Nc3 Ne7|Develops while adding protection to d5 and f5.
d4 d5 e5 Bf5 c4 e6 Nc3 Ne7 Nf3 Bg4|Pressures the knight that guards d4.
d4 d5 exd5 cxd5|Keeps a pawn in the centre and half opens the c file.
d4 d5 exd5 cxd5 Nf3 Nc6|Develops and puts pressure on d4.
d4 d5 exd5 cxd5 Bd3 Nc6|Develops and attacks d4.
d4 d5 exd5 cxd5 Nf3 Nc6 Bb5 Nf6 O-O Bg4|Pins the knight on f3 to the queen.
d4 d5 exd5 cxd5 Nf3 Nc6 Bb5 Nf6 O-O Bg4 h3 Bxf3|Removes a defender of d4 and saves the time a retreat would cost.
d4 d5 exd5 cxd5 Nf3 Nc6 Nc3 Bg4|Pins the knight on f3 to the queen, which weakens White's grip on d4.
d4 d5 exd5 cxd5 Nf3 Nc6 Bd3 Bg4|Pins the knight on f3 to the queen, which weakens White's grip on d4.
d4 d5 exd5 cxd5 Nf3 Nc6 c3 Bg4|Pins the knight on f3 to the queen, which weakens White's grip on d4.
d4 d5 exd5 cxd5 Nf3 Nc6 Bd3 Bg4 c3 Qc7|Takes f4 away from White's bishop and prepares ...Bd6 against h2.
d4 d5 exd5 cxd5 Nf3 Nc6 Bd3 Bg4 c3 Qc7 O-O e6 h3 Bh5|Keeps the pin on the knight.
d4 d5 exd5 cxd5 Nf3 Nc6 c4 Nf6 Nc3 Bg4|Pins the knight that defends d4.
d4 d5 exd5 cxd5 Nf3 Nc6 c4 Nf6 Nc3 Bg4 cxd5 Nxd5|Wins the pawn back and puts the knight in front of White's isolated d pawn.
d4 d5 exd5 cxd5 Nf3 Nc6 c4 Nf6 Nc3 Bg4 cxd5 Nxd5 Qb3 Bxf3|Removes the defender of d4, so White pays for the attack on d5 and b7.
d4 d5 exd5 cxd5 Bd3 Nc6 c3 Nf6 Bf4 Bg4|Develops with an attack on the queen.
d4 d5 exd5 cxd5 Bd3 Nc6 c3 Nf6 Bf4 Bg4 Qb3 Qd7|Defends b7 and keeps your pieces coordinated.
d4 d5 exd5 cxd5 Bd3 Nc6 c3 Nf6 h3 e5|White spent a move on h3, so open the centre at once.
d4 d5 exd5 cxd5 Bd3 Nc6 c3 Nf6 h3 e5 dxe5 Nxe5 Nf3 Nxd3+|Trades the knight for White's active bishop, with check.
d4 d5 Nc3 dxe4|Draws the knight to e4, where ...Nf6 will challenge it.
d4 d5 Nd2 dxe4|Draws the knight to e4, where ...Nf6 will challenge it.
d4 d5 Nc3 dxe4 Nxe4 Nf6|Challenges the strong knight at once. If it takes on f6, the e pawn recaptures.
d4 d5 Nc3 dxe4 Nxe4 Nf6 Nxf6+ exf6|Opens the e file and the f8 bishop. The pawn on f6 helps to shelter your king.
d4 d5 Nc3 dxe4 Nxe4 Nf6 Nxf6+ exf6 Nf3 Bd6|The bishop's best diagonal, aiming at h2.
d4 d5 Nc3 dxe4 Nxe4 Nf6 Nxf6+ exf6 c3 Bd6|The bishop's best diagonal, aiming at h2.
d4 d5 Nc3 dxe4 Nxe4 Nf6 Nxf6+ exf6 Bc4 Bd6|The bishop's best diagonal, aiming at h2.
d4 d5 Nc3 dxe4 Nxe4 Nf6 Nxf6+ exf6 c3 Bd6 Bd3 O-O Qc2 Re8+|Checks before White has castled.
d4 d5 Nc3 dxe4 Nxe4 Nf6 Ng5 h6|Asks the knight where it is going.
d4 d5 Nc3 dxe4 Nxe4 Nf6 Ng5 h6 Nxf7|A piece sacrifice. It does not work if you stay calm.
d4 d5 Nc3 dxe4 Nxe4 Nf6 Ng5 h6 Nxf7 Kxf7|Take it. You are a knight up for a pawn, and ...e6 will block the diagonal to your king.
d4 d5 Nc3 dxe4 Nxe4 Nf6 Ng5 h6 Nxf7 Kxf7 Nf3 c5 Bc4+ e6|Blocks the check and shuts the bishop out.
d4 d5 Nc3 dxe4 Nxe4 Nf6 Ng3 h5|Threatens ...h4, which would push the knight back again.
d4 d5 Nc3 dxe4 Bc4 Nf6|Develops and protects the extra pawn on e4.
d4 d5 Nc3 dxe4 f3|A gambit. White gives a pawn for quick development.
d4 d5 f3 dxe4 fxe4 e5|Strikes before White is developed. If White takes on e5, ...Qh4+ is strong.
d4 d5 f3 dxe4 fxe4 e5 Nf3 Bg4|Pins the knight that defends d4.
d4 d5 Bd3 dxe4 Bxe4 Nf6|Develops with an attack on the bishop.
Nf3 d5|Takes the centre and attacks e4.
Nf3 d5 exd5 cxd5|Keeps a pawn in the centre and half opens the c file.
Nf3 d5 e5 Bg4|The bishop comes out before ...e6 and pins the knight to the queen.
Nf3 d5 e5 Bg4 d4 e6 Be2 c5|Attacks d4, the base of White's pawn chain.
Nf3 d5 e5 Bg4 d4 e6 h3 Bxf3|Trades the bishop for a knight that supports d4 and e5.
Nf3 d5 e5 Bg4 d4 e6 h3 Bxf3 Qxf3 c5|Attacks d4, which has just lost its best defender.
Nf3 d5 Nc3 dxe4|Draws the knight to e4, where ...Nf6 will challenge it.
Nf3 d5 Nc3 dxe4 Nxe4 Nf6|Challenges the strong knight at once. If it takes on f6, the e pawn recaptures.
Nf3 d5 Nc3 dxe4 Nxe4 Nf6 Nxf6+ exf6|Opens the e file and the f8 bishop. The pawn on f6 helps to shelter your king.
Nf3 d5 Nc3 dxe4 Nxe4 Nf6 Qe2|Sets a trap. If you play ...Nbd7, Nd6 is checkmate because the e pawn is pinned.
Nf3 d5 Nc3 dxe4 Nxe4 Nf6 Qe2 Nxe4|Trades the dangerous knight and avoids the mate on d6.
Nf3 d5 d3 dxe4 Ng5 exd3|White offers a pawn. Take it.
Nc3 d5|Takes the centre and attacks e4.
Bc4 d5|Takes the centre and gains time on the bishop.
Bc4 d5 exd5 cxd5 Bb3 Nf6 d4 Nc6 Nf3 Bg4 h3 Bxf3 Qxf3 Nxd4|Wins a pawn. The knight attacks both the queen and the bishop on b3.
Bc4 d5 exd5 cxd5 Bb3 Nf6 d4 Nc6 Nf3 Bg4 h3 Bxf3 Qxf3 Nxd4 Ba4+ b5|Blocks the check and attacks the bishop.
f4 d5|Takes the centre and attacks e4.
f4 d5 e5 Bf5|The light bishop gets out before ...e6 shuts it in.
c4 d5|Opens the centre before White can build it up with d4.
c4 d5 cxd5 cxd5 exd5 Nf6|Aims to win the pawn back with a knight instead of bringing the queen out early.
c4 d5 cxd5 cxd5 exd5 Nf6 Nc3 Nxd5 Bc4 Nb6|Steps away and attacks the bishop.
d3 d5|Takes the centre and attacks e4.
d3 d5 Nd2 e5|White is not challenging the centre, so take all of it.
d3 d5 Nd2 e5 Ngf3 Bd6|Protects e5 and develops.
e5 d6|Challenges the advanced pawn at once.
c3 d5|Takes the centre and attacks e4.
Qf3 d5|Takes the centre and attacks e4."""
_V="""Nc6 f4|The point of the Vienna. You attack e5 and want open lines toward f7.
d6 f4|The point of the Vienna. You attack e5 and want open lines toward f7.
Bc5 f4|The point of the Vienna. If Black takes f4 you gain time and open lines toward f7.
Bb4 f4|The point of the Vienna. You attack e5 and want open lines toward f7.
c6 f4|The point of the Vienna. You attack e5 and want open lines toward f7.
Qf6 f4|The point of the Vienna. You attack e5, and Black\u2019s queen will become a target.
a6 f4|The point of the Vienna. You attack e5 and want open lines toward f7.
Nf6 f4|The point of the Vienna. You attack e5 and want open lines toward f7.
Nf6 f4 exf4 e5|Attacks the knight, which has no comfortable square and often goes back to g8.
Nf6 f4 exf4 e5 Ng8 Nf3|Develops and stops ...Qh4+.
Nf6 f4 exf4 e5 Ng8 Nf3 d6 d4|Supports e5 and opens the c1 bishop toward f4.
Nf6 f4 exf4 e5 Ng8 Nf3 d6 d4 dxe5 Qe2|Attacks e5 along the e file. You will win the pawn back.
Nf6 f4 exf4 e5 Qe7 Qe2|The queen covers your king on the e file, so the threat to take on f6 is real.
Nf6 f4 exf4 e5 Qe7 Qe2 Ng8 Nf3 d6 Nd5|Attacks both the queen and the c7 pawn.
Nf6 f4 d5 fxe5|Keeps the initiative. The pawn on e5 attacks the knight.
Nf6 f4 d5 fxe5 Nxe4 Nf3|Stops ...Qh4+ and gets ready to challenge the knight on e4.
Nf6 f4 d5 fxe5 Nxe4 Nf3 Bg4 Be2|Breaks the pin and prepares to castle.
Nf6 f4 d5 fxe5 Nxe4 Nf3 Bc5 d4|Gains time on the bishop and builds the centre.
Nf6 f4 d5 fxe5 Nxe4 Nf3 Bc5 d4 Bb4 Bd2|Breaks the pin on the c3 knight, so you can take on e4.
Nf6 f4 d5 fxe5 Nxe4 Nf3 Bc5 d4 Bb4 Bd2 c5 Nxe4 dxe4 c3|Answers the attack on your knight by attacking the bishop on b4.
Nf6 f4 d5 fxe5 Nxe4 Nf3 Nxc3 bxc3|Takes toward the centre, supports d4 and opens the b file.
Nf6 f4 d5 fxe5 Nxe4 Nf3 Nc6 Bb5|Pins the c6 knight to the king.
Nf6 f4 d5 fxe5 Nxe4 Nf3 Nc6 Bb5 Bg4 Qe2|Attacks the knight on e4.
Nf6 f4 d5 fxe5 Nxe4 Nf3 Nc6 Bb5 Bg4 Qe2 Ng5 d4|Opens the c1 bishop's line to the knight on g5.
Nf6 f4 d5 fxe5 Nxe4 Nf3 Be7 d4|Supports e5 and opens the c1 bishop.
Nf6 f4 d6 Nf3|Develops and puts more pressure on e5.
Nf6 f4 d6 Nf3 Nc6 Bb5|Pins the knight that guards e5.
Nf6 f4 d6 Nf3 Bg4 Be2|Breaks the pin and prepares to castle.
Nf6 f4 d6 Nf3 exf4 d4|Takes the centre and opens the c1 bishop toward f4.
Nf6 f4 Nc6 fxe5|Take the pawn. Black has to spend time winning it back.
Nf6 f4 Nc6 fxe5 Nxe5 d4|Chases the knight and takes the whole centre.
Nf6 f4 Nc6 fxe5 Nxe5 d4 Nc6 e5|Now the other knight has to move as well.
Nf6 f4 Nc6 fxe5 Nxe5 d4 Ng6 e5|Now the other knight has to move as well.
Nf6 f4 Bb4 fxe5|Wins a pawn and attacks the knight.
Nf6 f4 Bc5 fxe5|Wins a pawn and attacks the knight.
Nf6 f4 Bc5 fxe5 Ng8 d4|Takes the whole centre with an attack on the bishop.
Nc6 Bc4|Aims at f7 and keeps f4 available.
Nc6 Bc4 Nf6 d3|Protects e4, which takes the sting out of ...Nxe4 tricks.
Nc6 Bc4 Nf6 d3 Bc5 Nf3 d6 Na4|Goes after the c5 bishop to win the bishop pair.
Nc6 Bc4 Nf6 d3 Bc5 Nf3 d6 Na4 Bb6 c3|Prepares d4.
Nc6 Bc4 Nf6 d3 Bc5 Nf3 O-O Bg5|Pins the f6 knight to the queen.
Nc6 Bc4 Nf6 d3 Bb4 Ne2|Supports c3, so taking there will not damage your pawns.
Nc6 Bc4 Nf6 d3 h6 f4|Black spent a move on h6, so open the f file now.
Nc6 Bc4 Nf6 d3 Na5 Bb3|Let Black take here. The a pawn recaptures and opens a file for your rook.
Nc6 Bc4 Bc5 Qg4|Attacks g7 at once. Black has no fully comfortable way to guard it.
Nc6 Bc4 Bc5 Qg4 Qf6 Nd5|Attacks the queen and c7. Let Black take on f2, because the checks run out.
Nc6 Bc4 Bc5 Qg4 Qf6 Nd5 Qxf2+ Kd1|Your king is fine here, and you threaten both Qxg7 and Nxc7+.
Nc6 Bc4 Bc5 Qg4 g6 Qf3|Threatens mate on f7.
Nc6 Bc4 Bc5 Qg4 Kf8 Qf3|Threatens mate on f7. Black can no longer castle.
Nc6 Bc4 d6 Nf3 Nf6 Ng5|Attacks f7 a second time.
Nc6 Bc4 Bb4 Qh5|Threatens mate on f7.
Nc6 Bc4 Bb4 Qh5 g6 Qf3|Threatens mate on f7 again.
Nc6 Bc4 Bb4 Qh5 g6 Qf3 Nf6 Nd5|Attacks the f6 knight and the b4 bishop together.
d6 d4|Opens the centre while Black is behind in development.
d6 d4 exd4 Qxd4|Recapture with the queen. She is well placed in the centre.
d6 d4 exd4 Qxd4 Nc6 Bb5|Pins the knight, so your queen can stay on d4.
d6 d4 Nc6 d5|Gains space and moves the knight.
d6 d4 Nc6 d5 Nd4 Be3|Attacks the knight on d4.
Bc5 Nf3|Develops and attacks e5.
Bc5 Nf3 d6 Na4|Goes after the c5 bishop to win the bishop pair.
Bc5 Nf3 Nc6 Nxe5|A temporary sacrifice. After ...Nxe5, d4 forks the bishop and the knight.
Bc5 Nf3 Nc6 Nxe5 Nxe5 d4|The fork. You win the piece back.
Bc5 Nf3 Nf6 Nxe5|The pawn is free.
Bb4 Nd5|Gains time on the bishop and takes a strong central square.
Bb4 Nd5 Bc5 b4|Drives the bishop back. If it takes on b4, your knight takes it.
Bb4 Nd5 Bc5 b4 Bb6 Qg4|Hits g7 while Black's king is still in the centre.
c6 Nf3|Develops and attacks e5.
c6 Nf3 d6 d4|Opens the centre while Black is behind in development.
f5 exf5|Take the pawn. Black has weakened the king.
f5 exf5 Nf6 g4|Holds the f5 pawn and prepares g5.
f5 exf5 Nf6 g4 d5 g5|Drives the knight away.
Qf6 Nf3|Develops. Black's early queen will become a target.
d5 Nxd5|Take the pawn.
a6 Nf3|Develops and attacks e5."""
_A="""e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nf6 Ng5|The Alien Gambit setup. The knight eyes f7, and next move it takes there.
h6|Asks the knight to leave. It looks natural, but the sacrifice was coming anyway.
h6 Nxf7|The sacrifice. You give a knight for a pawn to pull the king out, so Black can no longer castle. It is not sound against perfect play, but it is hard to face at the board.
Bf5 Nxf7|The Alien Gambit sacrifice. You give a knight for a pawn to pull the king out, so Black can no longer castle. It is not sound against perfect play, but it is hard to face at the board.
c5 Nxf7|The Alien Gambit sacrifice. You give a knight for a pawn to pull the king out, so Black can no longer castle. It is not sound against perfect play, but it is hard to face at the board.
e6 Nxf7|The Alien Gambit sacrifice. You give a knight for a pawn to pull the king out, so Black can no longer castle. It is not sound against perfect play, but it is hard to face at the board.
Bg4 Nxf7|The Alien Gambit sacrifice. You give a knight for a pawn to pull the king out, so Black can no longer castle. It is not sound against perfect play, but it is hard to face at the board.
g6 Nxf7|The Alien Gambit sacrifice. You give a knight for a pawn to pull the king out, so Black can no longer castle. It is not sound against perfect play, but it is hard to face at the board.
h6 Nxf7 Kxf7 Nf3|Brings the next piece out right away and heads for e5, where it would check the king."""
_K="""g6|The King\u2019s Indian move. It makes room for the bishop on g7, where it looks down the long diagonal at the centre.
c4 g6|The King\u2019s Indian move. It makes room for the bishop on g7, where it looks down the long diagonal at the centre.
c4 g6 Nc3 Bg7|Puts the bishop on its best diagonal and gets ready to castle. You allow e4 on purpose and will attack that centre later.
c4 g6 Nc3 Bg7 e4 d6|Stops White from pushing e5 for free, and prepares your own ...e5."""
_L="""d5 Bf4|The London move. The bishop comes out before e3 would lock it in.
Nf6 Bf4|The London move. The bishop comes out before e3 would lock it in.
d5 Bf4 Nf6 e3|Supports d4 and opens the way for your other bishop. The f4 bishop is already outside the pawns.
Nf6 Bf4 e6 e3|Supports d4 and opens the way for your other bishop. The f4 bishop is already outside the pawns."""
NOTES={k:dict(l.split('|') for l in v.split('\n')) for k,v in(('caro',_C),('vienna',_V))}
NOTES['alien-w']=dict(l.split('|') for l in _A.split('\n')[1:]);NOTES['kid-b']=dict(l.split('|') for l in _K.split('\n')[1:]);NOTES['london-w']=dict(l.split('|') for l in _L.split('\n'))
ROOTS['e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nf6 Ng5']='The Alien Gambit setup. The knight eyes f7, and next move it takes there.'
def _n(op,t): NOTES[op]=dict(l.split('|') for l in t.strip().split('\n'))
_n('blackburne-b',"""Nxe5|The trap is working. White took the pawn, and now the queen comes out with a double attack.
Nxe5 Qg5|Attacks the knight on e5 and the pawn on g2 at the same time.
Nxe5 Qg5 Nxf7|White goes for the queen and rook, but your attack is faster.
Nxe5 Qg5 Nxf7 Qxg2|Attacks the rook on h1 and gets ready to check on e4.
Nxe5 Qg5 Nxf7 Qxg2 Rf1 Qxe4+ Be2 Nf3#|Smothered mate. The bishop on e2 is pinned by your queen, so nothing can take the knight.""")
_n('stafford-b',"""Nxc6 dxc6|Opens lines for the queen and both bishops. That fast development is what you gave the pawn for.
Nxc6 dxc6 d3 Bc5|Aims at f2, the weakest point next to White\u2019s king.
Nxc6 dxc6 d3 Bc5 Bg5|A natural pin, and the mistake you are hoping for.
Nxc6 dxc6 d3 Bc5 Bg5 Nxe4|Leaves your queen hanging on purpose. If White takes it, ...Bxf2+ and then ...Bg4 is checkmate.
Nxc6 dxc6 d3 Bc5 Bg5 Nxe4 Bxd8 Bxf2+|The king can only go to e2, and then ...Bg4 is checkmate.""")
_n('rousseau-b',"""exf5 e4|Pushes the knight away and takes space in the centre.""")
_n('antilondon-b',"""e3 Qb6|Attacks b2, which the bishop stopped guarding when it went to f4, and adds pressure on d4.""")
_n('benko-b',"""cxb5 a6|Offers the pawn again to open the a file for your rook.""")
