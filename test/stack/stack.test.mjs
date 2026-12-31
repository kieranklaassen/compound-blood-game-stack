// The stack's own rules, with no engine fetched.
import assert from 'node:assert/strict'
import { existsSync, readdirSync, readFileSync } from 'node:fs'
import { test } from 'node:test'
import { LIMITS, problems } from '../../bin/lib/artifact.mjs'
import { licenceOf, page, STATES } from '../../bin/lib/library.mjs'
import { at, games, json, pins, read } from '../../bin/lib/stack.mjs'

const folders = readdirSync(at('games'), { withFileTypes: true }).filter((entry) => entry.isDirectory()).map((entry) => entry.name)

for (const key of folders) test(`games/${key} can be shown and credited`, () => {
  assert.match(key, /^[a-z][a-z0-9]*(-[a-z0-9]+)*$/)
  const [game] = games(key)
  assert.ok(game.name && game.how, 'game.json needs a name and a how')
  assert.ok(['2d', '3d'].includes(game.kind))
  if (game.kind === '2d') assert.ok(read('workspace.blood').includes(`"games/${key}"`), 'a 2D game is a member of workspace.blood')
  else assert.equal(JSON.parse(read('games', key, 'engine', 'sums.json')).commit, pins.engines.orc.commit, 'its engine is another one than stack.json names')
})

test('a 2D game and the tools name the same Blood', () => {
  assert.equal(/toolchain: "([^"]+)"/.exec(read('workspace.blood'))[1], pins.blood.version)
})

test('every pin is a whole commit or a whole sum', () => {
  for (const { commit } of Object.values(pins.engines)) assert.match(commit, /^[0-9a-f]{40}$/)
  for (const [, sum] of Object.values(pins.blood.archives)) assert.match(sum, /^[0-9a-f]{64}$/)
})

test('docs/library.md shows library.json', () => {
  assert.equal(read('docs', 'library.md'), page(json('library.json')), 'run: npm run library')
})

test('the library is whole, and its engines are at their pins', () => {
  const list = json('library.json')
  assert.equal(new Set(list.map(({ name }) => name)).size, list.length)
  for (const { name, source, commit, licence, what, state, note } of list) {
    assert.match(source, /^https:\/\/github\.com\/[\w.-]+\/[\w.-]+$/, name)
    assert.match(commit, /^[0-9a-f]{40}$/, name)
    assert.ok(licence && what && state in STATES, name)
    if (state === 'no' || state === 'tried') assert.ok(note, `${name} is "${state}" and does not say why`)
    const engine = Object.values(pins.engines).find((pin) => pin.source === source)
    if (engine) assert.equal(commit, engine.commit, `${name} is at another commit than stack.json names`)
  }
})

test('a licence is told from its first lines', () => {
  assert.equal(licenceOf('MIT License\n\nCopyright'), 'MIT')
  assert.equal(licenceOf('  GNU AFFERO GENERAL PUBLIC LICENSE'), 'AGPL-3.0')
  assert.equal(licenceOf('All rights reserved.'), 'not recognised: read it')
})

test('an upload that is too large is named', () => {
  const one = (bytes) => ({ as: 'a.wasm', bytes })
  assert.deepEqual(problems([one(10)]), [])
  assert.equal(problems([one(LIMITS.file + 1)]).length, 1)
  assert.equal(problems(Array.from({ length: LIMITS.count + 1 }, () => one(1))).length, 1)
  assert.equal(problems([one(LIMITS.file), one(LIMITS.file), one(1)]).length, 1)
})

test('what a visitor loads asks no other address', () => {
  for (const file of ['host/blood2d.mjs', 'host/blood2d.html', 'site/index.html'])
    assert.doesNotMatch(readFileSync(at(file), 'utf8'), /(?:src|href)=["']https?:|fetch\(["'`]https?:|import[^\n]*["']https?:/, file)
})

test('the AGPL engine is not in the repository', () => {
  assert.ok(!existsSync(at('engines', 'bloodrig')))
})
