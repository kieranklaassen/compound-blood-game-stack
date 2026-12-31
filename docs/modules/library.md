# Module: library

The place for everything that turns up about making games in Blood.

## What this module is

- `npm run add -- https://github.com/owner/repo "what it is"` pins the newest commit, reads the
  licence, fetches it into `.stack/library/` and lists it as `new`. It runs nothing of it.
- `library.json` is the list. `npm run library` writes it out as `docs/library.md`.
- A state says how far somebody got: `new`, `read`, `tried`, `optional`, `built in` or `no`.
- When a find becomes a part of the stack, it gets a pin in `stack.json`, a module doc, and a changelog entry.

## Files (the module boundary)

- `library.json`: the list.
- `docs/library.md`: the list, to read.
- `bin/lib/library.mjs`: the commands.
- `bin/lib/add.mjs`: the way in for `npm run add`.

## Adopt into an existing app

1. Copy the files, empty `library.json` to `[]`, and add the `add` and `library` scripts.

## Verify adoption

`npm test` holds `docs/library.md` to `library.json`.

## Gotcha: read before you run

A stranger's repository can run anything through its install script. Read it first, and say in its note what you ran.

## Gotcha: the licence is a guess

It is read from the first lines of the licence file. Check it before the state goes past `read`. An AGPL or GPL find is fetched
and run, never copied in.
