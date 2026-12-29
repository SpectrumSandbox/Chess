# Chess opening trainer

Learn and drill 30 openings against the replies people really play, in three playstyles. The main two are the Vienna (1.e4 e5 2.Nc3 and 3.f4) as White and the Caro-Kann as Black.

- `public/` is the whole site: static files, no build step. `book-balanced.json`, `book-attacking.json` and `book-solid.json` hold the lines, notes and scores.
- `tools/` holds the scripts that made the book. `filt.awk` filters a Lichess database dump, `gen.py` grows the lines (opponent replies from games, our replies from Stockfish), `notes.py` holds names and written notes, `ops.py` lists the openings, `build.py` writes the three book files. The paths in them point at the machine they were written on.

After `build.py`, run `bands.py`: it adds win rate and slip rate per 300-point rating band, from games filtered with `filt3.awk`.

Run it locally with `npx wrangler dev`, or any static server on `public/`.

Every push to `main` deploys to the Cloudflare Worker `chess`.

## Adding an opening

Add a row to `ops.py`, run `gen.py <id> 0.022` (add `attacking` or `solid` for those styles), then `build.py`.

## Credits

Stockfish.js 19 (GPL v3, see `public/STOCKFISH-LICENSE.txt`, source at https://github.com/nmrugg/stockfish.js), chess.js 0.10.3 (BSD), Cburnett chess pieces (BSD), Lichess open database and opening names (CC0).
