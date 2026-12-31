# Module: ci

`.github/workflows/ci.yml` has two jobs. The first needs nothing but Node. The second sets the whole stack up,
checks and builds each game, opens each one and keeps the pictures.

## What this module is

- Actions are pinned to a commit.
- What setup fetched is kept between runs, under the pins of `stack.json`.
- `dist/` and the pictures are kept as artifacts of the run.

## Files (the module boundary)

- `.github/workflows/ci.yml`: the workflow.
- `.github/dependabot.yml`: newer actions, weekly.

## Adopt into an existing app

1. Copy both files. Drop the second job if the repository has no games yet.

## Verify adoption

Both jobs are green on a pull request.
