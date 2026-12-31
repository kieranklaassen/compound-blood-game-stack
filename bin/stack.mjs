#!/usr/bin/env node
// The one command of this stack. `npm run <name>` calls it; see the help below.
import { Stop, orc } from './lib/stack.mjs'

const HELP = `node bin/stack.mjs COMMAND        (or: npm run COMMAND -- ARGUMENTS)
  setup [--characters]       fetch the engines and tools at the versions in stack.json
  new 2d|3d KEY [NAME]       start a game in games/KEY
  check [KEY]                each game's own checks and tests
  build [KEY] [--studio]     every game as one site in dist/; --studio adds bloodrig's model studio (AGPL)
  serve [PORT]               open dist/ in your browser
  look [KEY]                 open every game of dist/ in a browser without a window; pictures land in .stack/look
  model RECIPE KEY NAME      a bloodrig recipe becomes games/KEY/assets/NAME.glb
  artifact                   the list of files that makes dist/ a Claude artifact
  add URL [WHAT IT IS]       put a repository into the library and fetch it to be read
  library [NAME]             show the library and write docs/library.md; with a name, fetch that one
  orc KEY ARGUMENTS          ORC BLOOD's own command inside a 3D game, such as: orc lantern-rounds see win --at 5s`

const [command, ...args] = process.argv.slice(2)
const COMMANDS = ['setup', 'new', 'check', 'build', 'serve', 'look', 'model', 'artifact', 'add', 'library']
try {
  if (command === 'orc' && args.length > 1) orc(args[0], args.slice(1))
  else if (COMMANDS.includes(command)) await (await import(`./lib/${command}.mjs`)).default(args)
  else { console.log(HELP); process.exitCode = command && command !== 'help' ? 2 : 0 }
} catch (error) {
  if (!(error instanceof Stop)) throw error
  console.error(`\n${error.message}`)
  process.exitCode = 1
}
