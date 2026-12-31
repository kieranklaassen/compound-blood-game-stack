# compound-blood-game-stack

A starter for games written in [Blood](https://github.com/anomalyco/blood), and the place
where every find about making games in Blood is kept. It is a sibling of
[compound-stack-rails](https://github.com/EveryInc/compound-stack-rails): modules, a
manifest, and upgrades that an agent carries out.

It holds two small games that work. Copy the repository, change them, add yours. The
build is one page of plain files that runs in a browser and inside a Claude artifact.

## Quickstart

```sh
git clone https://github.com/kieranklaassen/compound-blood-game-stack my-games
cd my-games
npm run setup        # once: fetches the engines and tools, about 1 GB on disk
npm run build        # every game into dist/
npm run serve        # opens it at http://127.0.0.1:4300
```

It needs Node 22 or newer, git, tar and python3. There is nothing to `npm install`.

## Make a game

```sh
npm run new -- 2d star-hop "Star Hop"      # a box that follows your finger
npm run new -- 3d sun-run "Sun Run"        # a whole small game to make your own
npm run check -- star-hop
npm run build -- star-hop && npm run serve
```

Or tell your agent what you want. [AGENTS.md](AGENTS.md) tells it how the rest goes.

## Add a find

```sh
npm run add -- https://github.com/owner/repo "what it is"
```

It is pinned to its newest commit, its licence is read, and it is listed in
[docs/library.md](docs/library.md). Nothing of it is run until somebody has read it. Or
paste the link to your agent and say "add this".

## What is in it

| | |
| --- | --- |
| Language | Blood, at the version each engine was written for |
| 3D | [ORC BLOOD](https://github.com/TheOrcDev/orc-blood), drawn with WebGPU |
| 2D | [blood2D](https://github.com/sapatevaibhav/blood2D), with a browser side of our own (WebGL2, sound, touch, saves) |
| Models | [bloodrig](https://github.com/Eliasdevai/bloodrig): a few lines of JSON become an animated `.glb` |
| Characters | [bloodlathe](https://github.com/Sstobo/bloodlathe): drawings become an animated `.glb` |
| Examples | Lantern Rounds (3D) and Gem Catcher (2D) |

## Modules

Each has a doc in [docs/modules/](docs/modules/README.md) with what it is, its files, how to
adopt it into another repository and how to check that: setup, orc3d, blood2d,
browser_host, models, characters, site, artifact, library, testing, ci and
agent-conventions.

## How upgrades flow

As in the Rails stack. A clone carries `.template-manifest.yml` with the version and the
modules it took. Each change here ships an entry in [docs/changelog/](docs/changelog/README.md)
that an agent can carry out. It opens a pull request, and never pushes to main.

## What has run, and what has not

- Setup, both kinds of new game, the checks, the build, the studio and a picture of each game: on Linux x86-64.
- Lantern Rounds, Gem Catcher and bloodrig's studio ran inside a Claude artifact.
- **Not run:** setup on a Mac. A phone or an iPad. The real frame rate and the sound were not measured.
- **Not run:** a character from one picture through an image maker. See [characters](docs/modules/characters.md).
- Blood is an early version and breaks with each release. That is why everything is pinned.

## License

MIT, see [LICENSE](LICENSE). What was copied in keeps its own: ORC BLOOD's engine inside each 3D
game (MIT or Apache-2.0), and blood2D in `engines/` with its example (MIT). bloodrig's engine is
AGPL-3.0. It is fetched and never copied in, and the models it makes are free to use.
