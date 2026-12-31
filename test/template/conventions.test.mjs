// Conventions a clone inherits and an edit can quietly break.
import assert from 'node:assert/strict'
import { lstatSync, readdirSync, readlinkSync } from 'node:fs'
import { test } from 'node:test'
import { at, filesOf, root, text } from './support.mjs'

test('CLAUDE.md is a symlink to AGENTS.md', () => {
  assert.ok(lstatSync(at('CLAUDE.md')).isSymbolicLink())
  assert.equal(readlinkSync(at('CLAUDE.md')), 'AGENTS.md')
})

test('each action of a workflow is pinned to a whole commit', () => {
  const used = filesOf('.github/workflows', '.yml').flatMap((name) => [...text('.github/workflows', name).matchAll(/uses:\s*(\S+)/g)].map(([, action]) => action))
  assert.ok(used.length > 0)
  assert.deepEqual(used.filter((action) => !/@[0-9a-f]{40}$/.test(action)), [])
})

test('every link between the docs leads somewhere', () => {
  const docs = ['README.md', 'AGENTS.md', 'CONCEPTS.md', 'CHANGELOG.md', ...readdirSync(at('docs'), { recursive: true }).filter((name) => name.endsWith('.md')).map((name) => `docs/${name}`)]
  const lost = []
  for (const doc of docs) for (const [, link] of text(doc).matchAll(/\]\(([^)\s]+)\)/g)) {
    if (/^(https?:|#)/.test(link)) continue
    const target = new URL(link.split('#')[0], `file://${root}/${doc}`).pathname
    if (!lstatSync(target, { throwIfNoEntry: false })) lost.push(`${doc}: ${link}`)
  }
  assert.deepEqual(lost, [])
})
