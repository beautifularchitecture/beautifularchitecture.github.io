+++
date = '2024-12-26T00:00:00+10:00'
draft = false
title = 'Chess Strategies Tree'
tags = ['Chess', 'Strategy', 'Tactics', 'Openings']
summary = 'A sourced tree of major chess openings, strategies, tactics and endgame themes with one-line descriptions.'
+++

## Scope

This post organizes major, commonly named chess openings, strategies, tactics and endgame themes into one tree.Possibly a named chess variation in the Encyclopaedia of Chess Openings (ECO) or in chess literature.

## Chess knowledge tree

```text
Chess
├── Opening principles
│   ├── Development — Move pieces to useful squares quickly so they affect the game.
│   ├── Center control — Control the central squares so pieces can move to either side of the board.
│   ├── King safety — Reduce king exposure, often by castling or moving the king to the flank.
│   ├── Pawn structure preservation — Avoid weak pawns such as isolated, doubled or backward pawns unless compensation exists.
│   └── Piece coordination — Place pieces so they work together on key squares.
├── Opening families and major named openings
│   ├── Open Games (1.e4 e5)
│   │   ├── Ruy Lopez (Spanish Game) — 1.e4 e5 2.Nf3 Nc6 3.Bb5; White pressures the knight that defends e5.
│   │   ├── Italian Game — 1.e4 e5 2.Nf3 Nc6 3.Bc4; White develops the bishop to an active central diagonal.
│   │   ├── Giuoco Piano — An Italian Game line where Black replies 3...Bc5, leading to quiet maneuvering.
│   │   ├── Two Knights Defense — An Italian Game line where Black replies 3...Nf6, challenging e4 early.
│   │   ├── Scotch Game — 1.e4 e5 2.Nf3 Nc6 3.d4; White opens the center early.
│   │   ├── Petrov Defense (Russian Game) — 1.e4 e5 2.Nf3 Nf6; Black counterattacks e4 instead of defending e5 with a pawn.
│   │   ├── King's Gambit — 1.e4 e5 2.f4; White offers a pawn to gain rapid development and attacking chances.
│   │   ├── Vienna Game — 1.e4 e5 2.Nc3; White supports e4 and keeps options for f4.
│   │   ├── Bishop's Opening — 1.e4 e5 2.Bc4; White develops the bishop before the knight.
│   │   ├── Four Knights Game — 1.e4 e5 2.Nf3 Nc6 3.Nc3 Nf6; both sides develop knights before major pawn breaks.
│   │   ├── Philidor Defense — 1.e4 e5 2.Nf3 d6; Black defends e5 with a pawn but limits the f8-bishop.
│   │   ├── Latvian Gambit — 1.e4 e5 2.Nf3 f5; Black sacrifices a pawn for quick counterplay.
│   │   ├── Elephant Gambit — 1.e4 e5 2.Nf3 d5; Black challenges the center immediately with a pawn sacrifice.
│   │   └── Ponziani Opening — 1.e4 e5 2.Nf3 Nc6 3.c3; White prepares d4 with pawn support.
│   ├── Semi-Open Games (1.e4, Black replies without 1...e5)
│   │   ├── Sicilian Defense — 1.e4 c5; Black fights for the d4 square and creates an asymmetrical position.
│   │   │   ├── Najdorf Sicilian — A Sicilian line with ...a6, preparing flexible queenside and central play.
│   │   │   ├── Dragon Sicilian — A Sicilian line with ...g6 and ...Bg7, where Black fianchettoes the king bishop.
│   │   │   ├── Scheveningen Sicilian — A Sicilian setup with ...e6 and ...d6, creating a solid pawn center.
│   │   │   └── Closed Sicilian — White plays 2.Nc3 and often avoids an early open d-file battle.
│   │   ├── French Defense — 1.e4 e6; Black prepares ...d5 to challenge White's center.
│   │   │   ├── Advance Variation — White plays e5, gaining space and fixing the pawn structure.
│   │   │   ├── Tarrasch Variation — White plays Nd2 to support d4 without pinning the c3-knight.
│   │   │   ├── Winawer Variation — Black plays ...Bb4 to pin and pressure the c3-knight.
│   │   │   └── Classical Variation — Black develops with ...Nf6 against the French setup.
│   │   ├── Caro-Kann Defense — 1.e4 c6; Black prepares ...d5 while keeping the light-squared bishop free.
│   │   ├── Scandinavian Defense — 1.e4 d5; Black challenges e4 immediately on the first move.
│   │   ├── Pirc Defense — 1.e4 d6 and ...Nf6; Black allows White a center and plans counterplay.
│   │   ├── Modern Defense — 1.e4 g6; Black fianchettoes and attacks the center from a distance.
│   │   ├── Alekhine Defense — 1.e4 Nf6; Black provokes White pawns forward and aims to attack them later.
│   │   └── Nimzowitsch Defense — 1.e4 Nc6; Black develops the knight to influence the center indirectly.
│   ├── Closed and Queen's Pawn Games (1.d4 d5)
│   │   ├── Queen's Gambit — 1.d4 d5 2.c4; White offers the c-pawn to challenge Black's central pawn.
│   │   │   ├── Queen's Gambit Accepted — Black captures 2...dxc4, taking the pawn and conceding the center temporarily.
│   │   │   ├── Queen's Gambit Declined — Black keeps the d5 pawn, maintaining central tension.
│   │   │   ├── Slav Defense — Black supports d5 with ...c6, keeping the c8-bishop's diagonal open.
│   │   │   ├── Semi-Slav Defense — Black plays ...e6 and ...c6, combining Slav and Queen's Gambit Declined ideas.
│   │   │   ├── Tarrasch Defense — Black plays ...c5 to challenge White's center actively.
│   │   │   └── Albin Countergambit — Black replies 2...e5, sacrificing a pawn for initiative.
│   │   ├── London System — White develops with d4, Nf3, Bf4, e3 and c3 for a solid setup.
│   │   ├── Colle System — White builds a compact center with d4, Nf3, e3 and Bd3, often aiming for e4.
│   │   ├── Stonewall Attack — White forms pawns on d4, e3 and f4 to control e5 and prepare a kingside attack.
│   │   └── Torre Attack — White develops with d4, Nf3 and Bg5, delaying c4.
│   ├── Indian and other Semi-Closed Games (1.d4, Black replies without 1...d5)
│   │   ├── Indian Defense — 1.d4 Nf6; Black controls central squares with a piece instead of occupying them with a pawn.
│   │   ├── King's Indian Defense — Black plays ...Nf6, ...g6, ...Bg7 and ...d6, then attacks the center later.
│   │   ├── Nimzo-Indian Defense — 1.d4 Nf6 2.c4 e6 3.Nc3 Bb4; Black pins the c3-knight to influence e4.
│   │   ├── Queen's Indian Defense — 1.d4 Nf6 2.c4 e6 3.Nf3 b6; Black fianchettoes to control e4.
│   │   ├── Grünfeld Defense — Black allows a broad White center, then attacks it with piece pressure and ...d5.
│   │   ├── Benoni Defense — 1.d4 Nf6 2.c4 c5; Black creates an imbalanced pawn structure and queenside play.
│   │   │   └── Modern Benoni — A Benoni setup with ...e6 and ...exd5, giving Black a pawn majority on the queenside.
│   │   ├── Benko Gambit — 1.d4 Nf6 2.c4 c5 3.d5 b5; Black sacrifices a pawn for long-term queenside pressure.
│   │   ├── Bogo-Indian Defense — 1.d4 Nf6 2.c4 e6 3.Nf3 Bb4+; Black develops quickly and challenges White's setup.
│   │   ├── Old Indian Defense — 1.d4 Nf6 2.c4 d6; Black chooses a solid but less active setup than the King's Indian.
│   │   ├── Catalan Opening — White plays d4 and c4 and fianchettoes the king bishop with g3 and Bg2.
│   │   ├── Dutch Defense — 1.d4 f5; Black controls e4 but weakens the king position.
│   │   └── Budapest Gambit — 1.d4 Nf6 2.c4 e5; Black sacrifices a pawn for rapid development.
│   ├── Flank openings (first move is not 1.e4 and not 1.d4)
│   │   ├── English Opening — 1.c4; White controls d5 and often transposes to other openings.
│   │   ├── Réti Opening — 1.Nf3 with flexible central control, often followed by c4 or g3.
│   │   ├── Bird Opening — 1.f4; White controls e5 and aims for kingside space.
│   │   ├── Nimzowitsch-Larsen Attack — 1.b3; White fianchettoes the queen bishop to pressure the long diagonal.
│   │   └── Zukertort Opening — 1.Nf3; White develops flexibly before committing central pawns.
│   └── Irregular openings (other first moves)
│       ├── Grob Attack — 1.g4; White advances a flank pawn and weakens the kingside.
│       ├── Anderssen's Opening — 1.a3; White makes a waiting move that limits some Black replies.
│       └── Other uncommon first moves — Moves outside the main opening groups, usually chosen for surprise or transposition.
├── Middlegame strategies
│   ├── Material advantage — Keep or convert a higher total piece value into a win.
│   ├── Space advantage — Control more squares so pieces have more movement options.
│   ├── Initiative — Create threats that force the opponent to respond.
│   ├── Piece activity — Place pieces on squares where they control important lines and squares.
│   ├── Pawn structure strategy — Use pawn formations to guide plans and create or avoid weaknesses.
│   │   ├── Isolated pawn — A pawn with no friendly pawns on adjacent files, which can become a long-term target.
│   │   ├── Doubled pawns — Two pawns of the same color on one file, which can be weak or useful depending on position.
│   │   ├── Backward pawn — A pawn behind neighboring pawns that cannot safely advance.
│   │   ├── Passed pawn — A pawn with no opposing pawn able to block or capture it on its way to promotion.
│   │   └── Connected pawns — Pawns on adjacent files that can defend each other.
│   ├── Open file control — Occupy or pressure an open file with rooks or a queen.
│   ├── Outpost — Place a piece, often a knight, on a square protected by a pawn and hard to attack with pawns.
│   ├── Bishop pair — Use two bishops together to control both color complexes.
│   ├── Exchange strategy — Trade pieces to simplify when ahead or to relieve pressure when defending.
│   ├── King attack — Direct pieces and pawns toward the enemy king to create mating threats.
│   └── Prophylaxis — Prevent the opponent's plan before starting one's own active operation.
├── Tactics
│   ├── Fork — One piece attacks two or more enemy targets at the same time.
│   ├── Pin — An attacked piece cannot or should not move because a more valuable piece behind it would be exposed.
│   ├── Skewer — A valuable piece is attacked in line and must move, exposing a less valuable piece behind it.
│   ├── Discovered attack — Moving one piece reveals an attack from another piece.
│   ├── Double check — Two pieces give check at the same time, forcing a king move.
│   ├── Deflection — Force a defending piece away from an important square or duty.
│   ├── Decoy — Lure a piece to a bad square where it can be attacked or trapped.
│   ├── Overloading — Give a defending piece too many tasks to handle at once.
│   ├── Interference — Place a piece between enemy pieces to block their coordination.
│   ├── Undermining — Remove or weaken the defender that supports a key piece or square.
│   ├── Zwischenzug — Insert an immediate threat before making the expected recapture or defense.
│   ├── Zugzwang — Force the opponent to move when every legal move worsens the position.
│   ├── Sacrifice — Give up material deliberately to gain attack, position or a forced result.
│   ├── Clearance — Move a piece away to open a line or square for another piece.
│   ├── X-ray attack — A piece pressures or defends through another piece on the same line.
│   ├── Trapping — Limit a piece's safe squares until it can be captured.
│   ├── Perpetual attack — Repeat checks or threats to force a draw or avoid a worse outcome.
│   └── Promotion tactic — Use a pawn advance or threat of promotion to win material or force mate.
└── Endgame strategies and themes
    ├── King activation — Bring the king into play as a fighting piece in the endgame.
    ├── Opposition — Place kings so one king limits the other king's advance.
    ├── Triangulation — Lose a tempo with the king to put the opponent in zugzwang.
    ├── Passed pawn race — Push a passed pawn while preventing the opponent's passed pawn from promoting.
    ├── Lucena position — A rook endgame technique for winning when a passed pawn is close to promotion.
    ├── Philidor position — A rook endgame defensive setup used to hold a draw against a passed pawn.
    ├── Rook behind passed pawn — Place a rook behind a passed pawn to support its advance or attack an enemy passed pawn.
    ├── Square of the pawn — Use king distance to determine whether a king can catch an advancing passed pawn.
    ├── Fortress — Build a defensive setup that the stronger side cannot break through.
    └── Minor-piece endgame principle — Use bishop or knight strengths based on pawn structure and open or closed position.
```

## Notes on naming

Opening names in chess are historical and not fully systematic. Some names come from players, some from places and some from descriptive terms such as "defense", "gambit" or "attack" (Wikipedia, Chess opening: https://en.wikipedia.org/wiki/Chess_opening#Opening_nomenclature). The ECO groups openings into A-E codes and records many named lines (Wikipedia, List of ECO codes: https://en.wikipedia.org/wiki/List_of_ECO_codes).

## Sources

- Wikipedia, Chess strategy: https://en.wikipedia.org/wiki/Chess_strategy
- Wikipedia, Chess opening: https://en.wikipedia.org/wiki/Chess_opening
- Wikipedia, List of ECO codes (List of chess openings): https://en.wikipedia.org/wiki/List_of_ECO_codes
- Wikipedia, Chess tactic: https://en.wikipedia.org/wiki/Chess_tactic
- Wikipedia, Chess endgame: https://en.wikipedia.org/wiki/Chess_endgame
