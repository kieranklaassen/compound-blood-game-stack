# Module: agent-conventions

The files an agent reads first, the same as in the Rails and Electron stacks.

## What this module is

- `AGENTS.md` is the guide. `CLAUDE.md` is a link to it.
- `CONCEPTS.md` has the words. `docs/solutions/` has what was learned the hard way.
- `.template-manifest.yml` and `docs/changelog/` carry upgrades to the repositories made from this one.

## Files (the module boundary)

- `AGENTS.md`: the guide.
- `CONCEPTS.md`: the words.
- `CHANGELOG.md`: for people.
- `docs/changelog/README.md`: how an upgrade entry is written and applied.
- `docs/template-manifest.md`: the manifest.
- `docs/solutions/README.md`: how a solution is written.
- `docs/patterns/SUMMARY.md`: the habits, one line each.

## Adopt into an existing app

1. Copy the files and make them true for your repository.

## Verify adoption

`npm test`.
