# Module: models

[bloodrig](https://github.com/Eliasdevai/bloodrig) turns a recipe in JSON into a rigged, animated `.glb`.

## What this module is

- `npm run model -- models/lamp_goblin.json lantern-rounds goblin` builds
  `games/lantern-rounds/assets/goblin.glb` and measures it with ORC BLOOD's `orc model`.
- `node .stack/bloodrig/tools/bloodrig.mjs guide` prints every word a recipe may hold. An unknown
  word is an error that names the choices.
- `.stack/bloodrig/recipes/` has 26 more to look at.
- `npm run build -- --studio` puts bloodrig's own studio on the page, to try recipes with sliders.

## Files (the module boundary)

- `models/lamp_goblin.json`: a recipe of our own.
- `bin/lib/model.mjs`: the command.

## Adopt into an existing app

1. Adopt [setup](setup.md).
2. Copy the two files and add the `model` script.

## Verify adoption

The command ends with `PASS` and names a sheet with the model from eight sides. Look at it.

## Gotcha: the engine is AGPL-3.0, the models are not

bloodrig's licence leaves what it makes to you, so a `.glb` may go into any game. The engine
itself may not go into a closed product. The stack fetches it and never copies it into git.
A page made with `--studio` carries the engine: keep its licence and its source link with it.

## Gotcha: read what orc model says

It lists too many triangles and feet that slide. Those are remarks, not faults.
