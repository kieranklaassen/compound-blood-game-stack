# Library

What was found so far for making games in Blood. This page is made from `library.json`
by `npm run library`; do not edit it by hand. Add to it: `npm run add -- URL "what it is"`.

| What | For | State | Licence | Looked at | Note |
| --- | --- | --- | --- | --- | --- |
| [blood](https://github.com/anomalyco/blood) | the language: compiler, tests, WebAssembly | built in | MIT | `57074af` | Pre-alpha, breaks with every release. The stack pins 0.0.28 for 2D. ORC BLOOD brings 0.0.26 and bloodlathe 0.0.25. |
| [orc-blood](https://github.com/TheOrcDev/orc-blood) | the 3D engine, with checks, pictures and a player of its own | built in | MIT or Apache-2.0 | `03cd0ac` | A game becomes one HTML file. Needs WebGPU. |
| [blood2D](https://github.com/sapatevaibhav/blood2D) | the 2D engine | built in | MIT | `06e8320` | Officially Android only. host/blood2d.mjs is this stack's browser side. |
| [bloodrig](https://github.com/Eliasdevai/bloodrig) | a JSON recipe becomes a rigged, animated .glb | built in | AGPL-3.0, its models are free to use | `23c1824` | Fetched and run, never copied into the repo. The studio goes into a page only with --studio. |
| [bloodlathe](https://github.com/Sstobo/bloodlathe) | drawings of a character become a rigged, animated .glb | optional | MIT | `18f1665` | Needs an image maker for the drawings. A fox was made here from rendered views instead. |
| [blood-playbook](https://github.com/umeramin-durrani/blood-playbook) | guides and templates tested on 0.0.28 | read | MIT | `9e6d742` | A second place to look when `blood guide` is not enough. |
| [blood-skills](https://github.com/build-on-blood/blood-skills) | agent skills for gating, building and benchmarking | read | MIT | `c6d7f0b` | Written for Blood 0.0.23. blood-wasm-build is the one that touches games. |

## States

- **built in**: The stack uses it.
- **optional**: The stack can fetch it, and it was run here.
- **tried**: It was run here, and the stack does not use it.
- **read**: It was read, not run.
- **new**: Added, and nobody looked yet.
- **no**: Looked at, and not for this stack. The note says why.
