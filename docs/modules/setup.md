# Module: setup

`npm run setup` fetches the engines and tools at the versions in `stack.json`.

## What this module is

- `stack.json` names a commit for each engine and a sha256 for each Blood archive.
- Engines are cloned into `.stack/`, which git ignores. Run it again after a pin
  changed: what is right already stays.
- ORC BLOOD installs its own Blood 0.0.26, a linker, Playwright and a browser
  without a window into `~/.local/share/orc-blood`, or into `ORC_HOME`.
- The 2D games use Blood 0.0.28 in `.stack/blood-0.0.28`. Blood breaks with each
  release, so each engine keeps the version it was written for.
- `--characters` also fetches bloodlathe, which brings Blood 0.0.25.

It needs Node 22 or newer, git, tar and python3. clang is needed only for the
unit tests of 2D games. Run on Linux x86-64. The pins hold archives for a Mac
with Apple silicon too, and that has not been run.

## Files (the module boundary)

- `stack.json`: every pin.
- `bin/stack.mjs`: the command.
- `bin/lib/stack.mjs`: what the commands share.
- `bin/lib/setup.mjs`: the fetching.
- `.stack/` (made by setup)

## Adopt into an existing app

1. Copy the four files and add `.stack/` to `.gitignore`.
2. Drop from `stack.json` the engines you do not use, and their lines in `setup.mjs`.
3. Add the `setup` script of `package.json`.

## Verify adoption

`npm run setup` ends with `Ready.` A second run fetches nothing.

## Gotcha: raising a pin

Change the commit in `stack.json`, run setup, then `npm run check` and `npm run build`.
For ORC BLOOD each 3D game must follow: `node bin/stack.mjs orc KEY upgrade` shows what
changes, and `--yes` does it. For blood2D copy its `blood2d/` over `engines/blood2d/`.
