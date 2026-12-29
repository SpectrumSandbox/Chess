# Chess opening trainer

Learn and drill the Caro-Kann (as Black) and the Vienna Game (as White) against the replies people really play.

- `public/` is the whole site: static files, no build step. `book.json` holds the lines, notes and scores.
- `tools/` holds the scripts that made the book. `filt.awk` filters a Lichess database dump, `gen.py` grows the lines (opponent replies from games, our replies from Stockfish), `notes.py` holds names and written notes, `build.py` writes `book.json`. The paths in them point at the machine they were written on.

Run it locally with `npx wrangler dev`, or any static server on `public/`.

Every push to `main` deploys to the Cloudflare Worker `chess`.

## Adding an opening

Add its root moves to `gen.py` and `build.py`, its variation names to `notes.py`, then run both scripts.

## Credits

Stockfish.js 19 (GPL v3, see `public/STOCKFISH-LICENSE.txt`, source at https://github.com/nmrugg/stockfish.js), chess.js 0.10.3 (BSD), Cburnett chess pieces (BSD), Lichess open database and opening names (CC0).
