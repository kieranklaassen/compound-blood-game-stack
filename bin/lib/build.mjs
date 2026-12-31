// Makes dist/: one page with every game on it, plain files that any web host or a Claude artifact can hold.
import { cpSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { delimiter } from 'node:path'
import { at, blood, games, linker, orc, read, run, tool } from './stack.mjs'

const dist = (...parts) => at('dist', ...parts)
const safe = (words) => words.replace(/[&<>"]/g, (sign) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[sign])

/** The game's own part goes in first: a script of its must run before the engine's. */
export const withOwn = (page, own) => page.replace(/<meta charset[^>]*>/i, (first) => first + "\n" + own)

const make = {
  '3d'({ key }) {
    orc(key, ['publish', '--one-file', '--out', dist(`${key}.html`)])
    // what a game wants on its own page besides the engine's: a controller, a hint to turn the tablet
    const own = at('games', key, 'page.html')
    if (existsSync(own)) writeFileSync(dist(`${key}.html`), withOwn(readFileSync(dist(`${key}.html`), 'utf8'), readFileSync(own, 'utf8')))
    return `${key}.html`
  },
  '2d'({ key }) {
    rmSync(dist(key), { recursive: true, force: true }); mkdirSync(dist(key), { recursive: true })
    mkdirSync(at('games', key, 'assets'), { recursive: true }) // git keeps no empty folder
    run('python3', ['-I', at('engines', 'pack-assets.py'), '--assets', at('games', key, 'assets'), '--config', at('games', key, 'info.json'), '--out', dist(key)])
    rmSync(dist(key, 'fonts'), { recursive: true, force: true }) // the manifest holds the same numbers
    // ORC BLOOD's linker comes first, so that a Mac needs no LLVM of its own.
    blood(['build', `games/${key}`, '--release', '--opt', 's', '--emit', 'cdylib', '--target', 'wasm32-unknown-unknown', '-o', dist(key, 'game.wasm')], { env: { PATH: `${linker()}${delimiter}${process.env.PATH}` } })
    cpSync(at('host', 'blood2d.mjs'), dist('blood2d.mjs')); cpSync(at('host', 'blood2d.html'), dist('blood2d.html'))
    cpSync(at('engines', 'blood2d', 'LICENSE'), dist('blood2d-LICENSE.txt'))
    return `blood2d.html#${key}`
  },
}

/** bloodrig's studio as it was published. Its engine is AGPL-3.0: whoever shares a page with it shares its source too. */
function studio() {
  const from = (...parts) => tool('bloodrig', ...parts)
  for (const part of ['web', 'recipes']) cpSync(from(part), dist('studio', part), { recursive: true, filter: (path) => !/\.d\.ts$|\/three\.js$/.test(path) })
  for (const part of ['LICENSE', 'LICENSE-EXCEPTION']) cpSync(from(part), dist('studio', `${part}.txt`))
  return { key: 'studio', name: 'Model studio', how: 'Choose a character and move the sliders. It is built again on this device while you drag.', src: 'studio/web/index.html' }
}

function credits(all, withStudio) {
  const parts = all.map(({ key, name }) => `<h2>${safe(name)}</h2><pre>${safe(existsSync(at('games', key, 'CREDITS.md')) ? read('games', key, 'CREDITS.md').replace(/^# .*\n+/, '') : 'No CREDITS.md yet.')}</pre>`)
  const engines = ['<li>The 3D games run on <a href="https://github.com/TheOrcDev/orc-blood" target="_blank" rel="noopener">ORC BLOOD</a>, MIT or Apache-2.0. Each 3D game carries its licences inside.</li>',
    '<li>The 2D games run on <a href="https://github.com/sapatevaibhav/blood2D" target="_blank" rel="noopener">blood2D</a>, <a href="blood2d-LICENSE.txt">MIT</a>.</li>']
  const kinds = new Set(all.map(({ kind }) => kind)), used = engines.filter((_, i) => kinds.has(['3d', '2d'][i]))
  if (withStudio) used.push('<li>The model studio is <a href="https://github.com/Eliasdevai/bloodrig" target="_blank" rel="noopener">bloodrig</a>, unchanged, <a href="studio/LICENSE.txt">AGPL-3.0</a>. Its source is at that link.</li>')
  return read('site', 'credits.html').replace('<!--GAMES-->', () => parts.join('\n')).replace('<!--ENGINES-->', () => used.join('\n'))
}

export default function build(args) {
  const only = args.find((word) => !word.startsWith('--')), withStudio = args.includes('--studio'), all = games(only)
  if (!only) rmSync(dist(), { recursive: true, force: true })
  mkdirSync(dist(), { recursive: true })
  // One game built again takes its place on the page beside those that are there from before.
  for (const game of all) { console.log(`\n== ${game.key}`); make[game.kind](game) }
  const shown = games().filter(({ key, kind }) => existsSync(dist(kind === '3d' ? `${key}.html` : `${key}/game.wasm`)))
  const list = shown.map(({ key, name, kind, how }) => ({ key, name, how, src: kind === '3d' ? `${key}.html` : `blood2d.html#${key}`, ...(kind === '3d' && { needs: ['gpu'] }) }))
  if (withStudio) list.push(studio())
  list.push({ key: 'credits', name: 'Credits', how: '', src: 'credits.html' })
  const title = JSON.parse(readFileSync(at('site', 'site.json'), 'utf8')).title
  writeFileSync(dist('index.html'), read('site', 'index.html').replaceAll('<!--TITLE-->', () => safe(title))
    .replace('<!--ABOUT-->', () => safe(`Games written in Blood: ${shown.map(({ name }) => name).join(', ')}`))
    .replace('/*GAMES*/[]', () => JSON.stringify(list).replaceAll('<', '\\u003c')))
  writeFileSync(dist('credits.html'), credits(shown, withStudio))
  console.log(`\ndist/ holds ${shown.map(({ name }) => name).join(', ')}. See it: npm run serve`)
}
