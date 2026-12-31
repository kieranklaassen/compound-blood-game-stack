# Module: blood2d

2D games run on [blood2D](https://github.com/sapatevaibhav/blood2D). It is made for Android. A game
compiles to WebAssembly without a change and imports nothing, so this stack adds the browser side.

## What this module is

- `engines/blood2d` is a copy of the library at the commit in `stack.json`, MIT. Read it for the API.
- `npm run new -- 2d KEY` copies `templates/2d`: a box that follows the finger, a test, and
  every function the host calls.
- A game thinks in 540 by 960 and lets `Viewport` turn that into the screen.
- Pictures (`.png`, `.aseprite`), `fonts`, `sfx/` and `music/` go into the game's `assets/`.
  The build packs them into two atlases and a manifest.
- Gem Catcher is the example, unchanged from blood2D.

## Files (the module boundary)

- `engines/blood2d/package.blood`: the library.
- `engines/pack-assets.py`: blood2D's packer. Python's own library is enough.
- `templates/2d/game.blood`: what a new game starts from.
- `games/gem-catcher/game.blood`: the example.
- `workspace.blood`: every 2D game is a member here. `npm run new` adds it.

## Adopt into an existing app

1. Adopt [setup](setup.md) and [browser_host](browser_host.md).
2. Copy the files above. List your games in `workspace.blood`.

## Verify adoption

`npm run check -- KEY` runs its tests, and `npm run build -- KEY && npm run look -- KEY` draws it.

## Gotcha: only portrait

The host shows the picture at 9 to 16. A game for a wide screen needs another ratio in
`host/blood2d.html` and other numbers in the game.

## Gotcha: the unit tests need your own clang

Unit tests run on your computer and need its clang with C headers. Building does not:
it uses the clang that ORC BLOOD fetched.
