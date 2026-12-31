// What the commands share: where things are, how a program is run, which games there are.
import { spawnSync } from 'node:child_process'
import { existsSync, readdirSync, readFileSync } from 'node:fs'
import { homedir } from 'node:os'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

export const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..')
export const at = (...parts) => join(root, ...parts)
export const stack = (...parts) => at('.stack', ...parts)
export const read = (...parts) => readFileSync(at(...parts), 'utf8')
export const json = (...parts) => JSON.parse(read(...parts))
export const pins = json('stack.json')

/** A fault a person can act on. Anything else that is thrown is a fault of ours. */
export class Stop extends Error {}
export const stop = (words) => { throw new Stop(words) }

/** Runs a program and shows what it says. Stops when it fails. */
export function run(program, args, { cwd = root, env = {}, quiet = false } = {}) {
  const { status, error, stdout, stderr } = spawnSync(program, args, { cwd, env: { ...process.env, ...env }, stdio: quiet ? 'pipe' : 'inherit', encoding: 'utf8' })
  if (error) stop(`${program} did not start: ${error.message}`)
  if (status !== 0) stop(`${[program, ...args].join(' ')} ended with ${status}${quiet ? `\n${stdout}${stderr}` : ''}`)
  return stdout ?? ''
}

export const has = (program) => !spawnSync(program, ['--version'], { stdio: 'ignore' }).error

/** ORC BLOOD keeps its Blood, its linker and its browser in one folder of its own. */
export const orcHome = () => process.env.ORC_HOME ?? join(process.env.XDG_DATA_HOME ?? join(homedir(), '.local', 'share'), 'orc-blood')
const inOrcHome = (start) => {
  const found = existsSync(orcHome()) && readdirSync(orcHome()).find((name) => name.startsWith(start))
  return found ? join(orcHome(), found) : stop('The tools are not here yet. Run: npm run setup')
}
export const linker = () => join(inOrcHome('llvm-'), 'bin')
export const playwright = () => inOrcHome('playwright-core-')
export const browser = () => {
  const walk = (folder) => {
    for (const entry of readdirSync(folder, { withFileTypes: true })) {
      const path = join(folder, entry.name)
      if (entry.isDirectory()) { const found = walk(path); if (found) return found }
      else if (/^chrome-headless-shell(\.exe)?$/.test(entry.name)) return path
    }
  }
  return walk(inOrcHome('chrome-headless-shell'))
}

export const orc = (game, args, options) => run(process.execPath, [tool('orc', 'cli', 'orc.mjs'), ...args], { cwd: at('games', game), ...options })
export const blood = (args, options) => run(tool(`blood-${pins.blood.version}`, 'blood'), args, options)
export function tool(...parts) {
  const path = stack(...parts)
  return existsSync(path) ? path : stop(`${parts[0]} is not here yet. Run: npm run setup${parts[0] === 'bloodlathe' ? ' -- --characters' : ''}`)
}

/** Every folder in games/ that holds a game.json, in the order they are shown. */
export function games(only) {
  const all = readdirSync(at('games')).filter((key) => existsSync(at('games', key, 'game.json')))
    .map((key) => ({ key, ...json('games', key, 'game.json') }))
    .sort((a, b) => (a.order ?? 99) - (b.order ?? 99) || a.key.localeCompare(b.key))
  if (!only) return all
  const found = all.filter((game) => game.key === only)
  return found.length ? found : stop(`There is no game "${only}". There are: ${all.map((game) => game.key).join(', ')}`)
}
