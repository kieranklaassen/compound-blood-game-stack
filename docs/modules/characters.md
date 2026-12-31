# Module: characters

[bloodlathe](https://github.com/Sstobo/bloodlathe) turns drawings of one character, seen from many sides,
into a rigged `.glb` with moves. Doc-first: the stack fetches it and has no command of its own for it.

## What this module is

- `npm run setup -- --characters` fetches it with Blood 0.0.25.
- Its own `AGENTS.md`, in `.stack/bloodlathe`, leads from a picture to a character.
- The drawings come from an image maker that follows long instructions. That can cost money: ask first.
- What was run here: eight views of a fox, rendered from a free model, became a fox with 51 bones and
  12 moves in a minute and a half, and it walked in bloodlathe's own page.
- Not run: the way from one picture through an image maker, a person, and any of the finer passes.
- `orc model` read the fox and named its clips. It has not been put into a game.

## Files (the module boundary)

- `stack.json`: the pin.
- `characters/` (yours: the pictures and answers of a character)

## Adopt into an existing app

1. Adopt [setup](setup.md) and run it with `--characters`.

## Verify adoption

`cd .stack/bloodlathe && ./bloodlathe skeletons` lists its skeletons.

## Gotcha: its own pages need more than WebGPU

They also need JSPI, a part of WebAssembly that a current Chrome and Edge have. The `.glb` needs neither.
