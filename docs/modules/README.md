# Modules

Each module is a part of the stack with a file boundary, so an existing game
repository can take one without the rest. Each doc has the same shape: what the
module is, its files, how to adopt it, how to verify that, and the gotchas.

`docs/modules/` is one to one with the keys under `modules:` in
`.template-manifest.yml`. `test/template/modules.test.mjs` holds both directions.

| Module | What it is | Kind |
| --- | --- | --- |
| [setup](setup.md) | One command fetches every tool at a pinned version. | code |
| [orc3d](orc3d.md) | 3D games on ORC BLOOD: each game holds its engine. | code |
| [blood2d](blood2d.md) | 2D games on blood2D, built to WebAssembly. | code |
| [browser_host](browser_host.md) | The browser side of a blood2D game: picture, touch, sound, saves. | code |
| [models](models.md) | A JSON recipe becomes a rigged .glb with bloodrig. | code |
| [characters](characters.md) | Drawings become a character with bloodlathe. | doc-first |
| [site](site.md) | `dist/`: every game on one page, with credits. | code |
| [artifact](artifact.md) | How `dist/` becomes a Claude artifact, and what holds there. | code |
| [library](library.md) | Every Blood game find, pinned, with its licence and state. | code |
| [testing](testing.md) | Four layers, from a fast test to a picture of each game. | code |
| [ci](ci.md) | One workflow: the fast tests, then every game built and opened. | code |
| [agent-conventions](agent-conventions.md) | `AGENTS.md`, concepts, solutions, the manifest and changelog flow. | code |

A doc-first module ships no code of its own. Its doc says what was run by hand
and what was not.
