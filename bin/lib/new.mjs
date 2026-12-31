// Starts a game. 3D begins from ORC BLOOD's starter, a whole small game. 2D begins from templates/2d.
import { cpSync, existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { at, read, run, stop, tool } from './stack.mjs'

export default function fresh([kind, key, ...words]) {
  if (!['2d', '3d'].includes(kind) || !/^[a-z][a-z0-9]*(-[a-z0-9]+)*$/.test(key ?? '')) stop('Say it like this: npm run new -- 2d star-catcher "Star Catcher"')
  const folder = at('games', key), name = words.join(' ') || key.split('-').map((word) => word[0].toUpperCase() + word.slice(1)).join(' ')
  if (existsSync(folder)) stop(`games/${key} is already there.`)
  if (kind === '3d') run(process.execPath, [tool('orc', 'cli', 'orc.mjs'), 'new', folder, '--from', 'arena'])
  else {
    cpSync(at('templates', '2d'), folder, { recursive: true })
    const id = key.replaceAll('-', '_')
    for (const file of readdirSync(folder, { recursive: true }).filter((path) => /\.(blood|json|md)$/.test(path)))
      writeFileSync(join(folder, file), readFileSync(join(folder, file), 'utf8').replaceAll('starter_game', id).replaceAll('Starter Game', name))
    const members = read('workspace.blood')
    writeFileSync(at('workspace.blood'), members.replace(/(members: \[[^\]]*?)\s*\]/, (_, head) => `${head.replace(/,$/, '')},\n        "games/${key}",\n    ]`))
  }
  writeFileSync(join(folder, 'game.json'), `${JSON.stringify({ name, kind, how: kind === '3d' ? 'Say here how it is played.' : 'Tap or drag.' }, null, 2)}\n`)
  console.log(`\ngames/${key} is ready.\n  ${kind === '3d' ? `Read games/${key}/AGENTS.md first: the starter is Sun Court, and it says how to make it your own.` : `Write in games/${key}/game.blood. The engine's API is in engines/blood2d.`}\n  npm run build -- ${key} && npm run serve`)
}
