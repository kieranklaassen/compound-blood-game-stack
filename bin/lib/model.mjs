// A recipe in JSON becomes a rigged, animated .glb. bloodrig is AGPL-3.0, what it makes is free to use.
import { existsSync, mkdirSync } from 'node:fs'
import { resolve } from 'node:path'
import { at, games, orc, run, stop, tool } from './stack.mjs'

export default function model([recipe, key, name]) {
  if (!recipe || !key || !/^[a-z][a-z0-9_-]*$/.test(name ?? '')) stop('Say it like this: npm run model -- models/lamp_goblin.json lantern-rounds goblin')
  if (!existsSync(recipe)) stop(`There is no recipe ${recipe}.`)
  if (games(key)[0].kind !== '3d') stop(`${key} is a 2D game. A .glb belongs into a 3D game.`)
  mkdirSync(at('games', key, 'assets'), { recursive: true })
  const file = at('games', key, 'assets', `${name}.glb`)
  run(process.execPath, [tool('bloodrig', 'tools', 'bloodrig.mjs'), 'build', resolve(recipe), '--glb', file])
  orc(key, ['model', file])
  console.log(`\nAdd its line to games/${key}/CREDITS.md, or the game is not published:\n- assets/${name}.glb: built by bloodrig from ${recipe}, its output is free to use`)
}
