# Module: site

`npm run build` makes `dist/`: plain files with every game on one page.

## What this module is

- A game is on the page when its folder holds a `game.json`: `name`, `kind` (`2d` or `3d`), `how` (one line that
  says how it is played) and maybe `order`.
- One tab a game, one game loaded at a time. `index.html#KEY` opens one.
- `credits.html` is made from each game's `CREDITS.md`.
- `npm run build -- KEY` builds one game again and leaves the others.

## Files (the module boundary)

- `site/index.html`: the page.
- `site/credits.html`: the credits.
- `site/site.json`: the title.
- `bin/lib/build.mjs`: the build.
- `bin/lib/files.mjs`: the files of `dist/`, and a small server.
- `bin/lib/serve.mjs`: `npm run serve`.

## Adopt into an existing app

1. Adopt [setup](setup.md) and one of [orc3d](orc3d.md) and [blood2d](blood2d.md).
2. Copy the files. Give each game its `game.json`.

## Verify adoption

`npm run build && npm run serve` opens the page.

## Gotcha: a phone needs https

WebGPU works only on https or on this computer itself. Over the home network a 3D game does not start.
