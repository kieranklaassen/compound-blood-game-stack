# Module: orc3d

3D games run on [ORC BLOOD](https://github.com/TheOrcDev/orc-blood). A game is a folder that
holds its own copy of the engine, so an old game keeps running when the engine moves on.

## What this module is

- `npm run new -- 3d KEY` starts from Sun Court, a whole small game. There is no empty
  starter. The game's own `AGENTS.md` says how to make it yours.
- You write in `game/`, `assets/`, `plays/` and `models/` of the game. Leave `engine/` alone.
- `node bin/stack.mjs orc KEY COMMAND` runs ORC BLOOD's command inside a game:
  `check --quick`, `see win --at 5s`, `play --auto`, `blood show NAME`.
- `npm run build` publishes the game as one HTML file. It plays inside a frame.
- Lantern Rounds is the example: a hero, a chaser, eight things to collect, a win and a loss.

## Files (the module boundary)

- `games/lantern-rounds/game/game.blood`: the example's code.
- `games/lantern-rounds/engine/kit/README.md`: the engine's API, in the version the game uses.
- `games/lantern-rounds/plays/win.play`: a play that wins. The check plays it again.
- `bin/lib/new.mjs`: starts a game.

## Adopt into an existing app

1. Adopt [setup](setup.md).
2. Copy your ORC BLOOD game into `games/KEY` and add its `game.json`
   (see [site](site.md)).
3. Run `node bin/stack.mjs orc KEY upgrade` if its engine is another version.

## Verify adoption

`npm run check -- KEY` ends with `PASS`, and `node bin/stack.mjs orc KEY see` shows a picture. Look at it.

## Gotcha: every file in assets/ needs a line in CREDITS.md

Without it the game is not published. The form is
`- assets/fox.glb: WHO MADE IT, LICENCE`.

## Gotcha: WebGPU only

A browser without WebGPU shows a sentence and no game. The page says so before it loads the game.

## Gotcha: figures are heavy

A bloodrig figure has far more triangles than a game with many of them can hold. Lantern
Rounds draws about 600,000. Its frame rate on a real graphics card has not been measured.
