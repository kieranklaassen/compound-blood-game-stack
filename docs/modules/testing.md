# Module: testing

Four layers. Each one finds what the one before cannot.

## What this module is

1. `npm test`: the template, the library, the limits of an artifact, the page. No engine, a second.
2. `npm run check`: `npm test`, then each game's own checks. A 3D game is checked by ORC BLOOD, with
   its kept plays. A 2D game runs its Blood tests.
3. `npm run look`: opens each game of `dist/` in a browser without a window, keeps a picture in `.stack/look`.
4. A person plays it.

## Files (the module boundary)

- `test/template/support.mjs`: what the template's tests share.
- `test/stack/stack.test.mjs`: the commands' own rules.
- `bin/lib/check.mjs`: layer 2.
- `bin/lib/look.mjs`: layer 3.

## Adopt into an existing app

1. Copy the files of the layers you want. Layer 3 uses the browser and Playwright that ORC BLOOD fetched.

## Verify adoption

`npm run check && npm run build && npm run look`.

## Gotcha: software draws the picture

`npm run look` says whether a game starts. It says nothing about speed, sound or touch on a real device.

## Gotcha: look at the pictures

`ok` means that something was drawn. Open the file before you say that it looks right.
