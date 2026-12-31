// Fetches every tool at the version in stack.json. Run it again after stack.json changed: what is right stays.
import { createHash } from 'node:crypto'
import { existsSync, mkdirSync, renameSync, rmSync, writeFileSync } from 'node:fs'
import { has, pins, run, stack, stop } from './stack.mjs'

function clone(name, { source, commit }) {
  const folder = stack(name)
  if (!existsSync(folder)) { mkdirSync(folder, { recursive: true }); run('git', ['init', '-q'], { cwd: folder }); run('git', ['remote', 'add', 'origin', source], { cwd: folder }) }
  let now = ''
  try { now = run('git', ['rev-parse', 'HEAD'], { cwd: folder, quiet: true }).trim() } catch { /* nothing is checked out yet */ }
  if (now === commit) return console.log(`ok       ${name} at ${commit.slice(0, 7)}`)
  console.log(`fetch    ${name} at ${commit.slice(0, 7)}`)
  run('git', ['fetch', '-q', '--depth', '1', 'origin', commit], { cwd: folder })
  run('git', ['checkout', '-q', commit], { cwd: folder })
}

async function language({ version, from, archives }) {
  const folder = stack(`blood-${version}`), system = `${process.platform}-${process.arch}`
  if (existsSync(folder)) return console.log(`ok       Blood ${version}`)
  const [name, sum] = archives[system] ?? stop(`There is no Blood ${version} in stack.json for ${system}. It lists: ${Object.keys(archives).join(', ')}`)
  console.log(`fetch    Blood ${version} (about 150 MB)`)
  const answer = await fetch(`${from}/v${version}/${name}`).catch((error) => stop(`Blood could not be fetched: ${error.cause?.message ?? error.message}`))
  if (!answer.ok) stop(`Blood could not be fetched: HTTP ${answer.status}`)
  const bytes = Buffer.from(await answer.arrayBuffer()), got = createHash('sha256').update(bytes).digest('hex')
  if (got !== sum) stop(`${name} is not the file stack.json names: its sha256 is ${got}`)
  const half = `${folder}.half`, archive = `${folder}.tar.gz`
  rmSync(half, { recursive: true, force: true }); mkdirSync(half, { recursive: true }); writeFileSync(archive, bytes)
  run('tar', ['xzf', archive, '-C', half]); rmSync(archive)
  if (!existsSync(`${half}/blood`)) stop(`${name} holds no program called blood`)
  renameSync(half, folder)
}

export default async function setup(args) {
  for (const program of ['git', 'tar', 'python3']) if (!has(program)) stop(`This needs ${program}, and it is not installed.`)
  mkdirSync(stack(), { recursive: true })
  for (const [name, engine] of Object.entries(pins.engines)) {
    if (engine.vendored || (engine.optional && !args.includes('--characters'))) continue
    clone(name, engine)
  }
  await language(pins.blood)
  run(process.execPath, [stack('orc', 'cli', 'orc.mjs'), 'doctor', '--install'])
  if (args.includes('--characters')) run('./bloodlathe', ['setup'], { cwd: stack('bloodlathe') })
  if (!has('clang')) console.log('\nnote     clang is not installed. 2D games build without it, but their unit tests need it.')
  console.log('\nReady. Next: npm run build && npm run serve')
}
