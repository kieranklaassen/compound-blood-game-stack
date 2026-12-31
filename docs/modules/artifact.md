# Module: artifact

`dist/` holds nothing from another address, so it runs as a Claude artifact.

## What this module is

1. `npm run build`.
2. `npm run artifact` prints every file with the path it is served at, and stops when one upload cannot hold them.
3. Give that list to Claude's `publish_files` tool as `files`, with a title. It starts private.
4. To change it later, publish again with the same slug.
5. Open it in Chrome and play. The 3D game needs WebGPU.

An artifact made this way ran in December 2026: Lantern Rounds, Gem Catcher and bloodrig's studio.

## Files (the module boundary)

- `bin/lib/artifact.mjs`: the list and its limits.

## Adopt into an existing app

1. Adopt [site](site.md).
2. Copy the file and add the `artifact` script.

## Verify adoption

`npm run artifact` prints a JSON list and ends with 0.

## Gotcha: a .glb is served as a download

The page can fetch it, and people outside the organization do not get it. Our 3D games carry their
models inside the HTML, so this touches only pages that load a `.glb` by address.

## Gotcha: one HTML file alone

A 3D game is one file already: `dist/KEY.html` can be published by itself.
