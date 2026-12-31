// Everything about making games in Blood that was found so far: library.json is the list, docs/library.md shows it.
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { at, json, run, stack, stop } from './stack.mjs'

export const STATES = {
  'built in': 'The stack uses it.',
  optional: 'The stack can fetch it, and it was run here.',
  tried: 'It was run here, and the stack does not use it.',
  read: 'It was read, not run.',
  new: 'Added, and nobody looked yet.',
  no: 'Looked at, and not for this stack. The note says why.',
}

export function page(list) {
  const cell = (words) => String(words).replaceAll('|', '\\|').replaceAll('\n', ' ')
  const rows = Object.keys(STATES).flatMap((state) => list.filter((item) => item.state === state))
    .map(({ name, source, commit, licence, what, state, note }) => `| [${cell(name)}](${source}) | ${cell(what)} | ${state} | ${cell(licence)} | \`${commit.slice(0, 7)}\` | ${cell(note)} |`)
  return `# Library

What was found so far for making games in Blood. This page is made from \`library.json\`
by \`npm run library\`; do not edit it by hand. Add to it: \`npm run add -- URL "what it is"\`.

| What | For | State | Licence | Looked at | Note |
| --- | --- | --- | --- | --- | --- |
${rows.join('\n')}

## States

${Object.entries(STATES).map(([state, words]) => `- **${state}**: ${words}`).join('\n')}
`
}

export const write = (list) => {
  writeFileSync(at('library.json'), `${JSON.stringify(list, null, 2)}\n`)
  writeFileSync(at('docs', 'library.md'), page(list))
}

/** The name of a licence, read from the first lines of its file. A guess, so it is written down as one to check. */
export function licenceOf(text) {
  const named = [[/GNU AFFERO GENERAL PUBLIC/i, 'AGPL-3.0'], [/GNU LESSER GENERAL PUBLIC/i, 'LGPL'], [/GNU GENERAL PUBLIC/i, 'GPL'], [/Apache License/i, 'Apache-2.0'], [/Mozilla Public/i, 'MPL-2.0'], [/MIT License|Permission is hereby granted, free of charge/i, 'MIT'], [/CC0|Creative Commons Zero/i, 'CC0']]
  return named.find(([words]) => words.test(text.slice(0, 1500)))?.[1] ?? 'not recognised: read it'
}

/** Fetches a repository to read it, into .stack/library. Nothing of it is run. */
export function fetchTo(name, source, commit = 'HEAD') {
  const folder = stack('library', name)
  rmSync(folder, { recursive: true, force: true }); mkdirSync(folder, { recursive: true })
  run('git', ['init', '-q'], { cwd: folder })
  run('git', ['fetch', '-q', '--depth', '1', source, commit], { cwd: folder })
  run('git', ['-c', 'core.hooksPath=/dev/null', 'checkout', '-q', 'FETCH_HEAD'], { cwd: folder })
  return folder
}

export function add([url, ...words]) {
  const [, owner, repo] = /^https:\/\/github\.com\/([\w.-]+)\/([\w.-]+?)(?:\.git)?\/?$/.exec(url ?? '') ?? stop('Say it like this: npm run add -- https://github.com/owner/repo "what it is"')
  const list = json('library.json'), source = `https://github.com/${owner}/${repo}`
  const there = list.find((item) => item.source.toLowerCase() === source.toLowerCase())
  if (there) stop(`${there.name} is in the library already, as "${there.state}".`)
  const name = list.some((item) => item.name === repo) ? `${owner}-${repo}` : repo
  const folder = fetchTo(name, source), commit = run('git', ['rev-parse', 'HEAD'], { cwd: folder, quiet: true }).trim()
  const file = readdirSync(folder).find((path) => /^(licen[cs]e|copying)/i.test(path))
  const licence = file ? licenceOf(readFileSync(`${folder}/${file}`, 'utf8')) : 'none found: ask before using'
  write([...list, { name, source, commit, licence, what: words.join(' ') || 'not said yet', state: 'new', note: '' }])
  console.log(`${name} is in the library at ${commit.slice(0, 7)}, licence ${licence}.\nIt lies in .stack/library/${name} to be read. Nothing of it was run.\nNext: read it, try it, then write its state and note into library.json and run npm run library.`)
}

export default function library([name]) {
  const list = json('library.json')
  if (name) {
    const { source, commit } = list.find((item) => item.name === name) ?? stop(`There is no "${name}" in library.json.`)
    if (!existsSync(stack('library', name))) fetchTo(name, source, commit)
    return console.log(stack('library', name))
  }
  write(list)
  for (const item of list) console.log(`${item.state.padEnd(9)} ${item.name.padEnd(18)} ${item.what}`)
}
