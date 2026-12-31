// The files of dist/, as a server and an upload see them.
import { createServer } from 'node:http'
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs'
import { extname, join, relative, resolve, sep } from 'node:path'
import { at, stop } from './stack.mjs'

const TYPES = { '.html': 'text/html; charset=utf-8', '.mjs': 'text/javascript', '.js': 'text/javascript', '.json': 'application/json', '.wasm': 'application/wasm', '.png': 'image/png', '.webp': 'image/webp', '.wav': 'audio/wav', '.txt': 'text/plain; charset=utf-8' }
export const dist = at('dist')
export const built = () => existsSync(join(dist, 'index.html')) || stop('There is no dist/ yet. Run: npm run build')
export const files = () => readdirSync(dist, { recursive: true, withFileTypes: true }).filter((entry) => entry.isFile())
  .map((entry) => join(entry.parentPath, entry.name)).sort().map((path) => ({ as: relative(dist, path).split(sep).join('/'), path, bytes: statSync(path).size }))

/** Serves dist/ to this computer alone, and answers the address. */
export function host(port = 0) {
  const server = createServer((ask, answer) => {
    const path = resolve(dist, `.${decodeURIComponent(new URL(ask.url, 'http://here').pathname).replace(/\/$/, '/index.html')}`)
    if (!path.startsWith(dist + sep) || !existsSync(path) || !statSync(path).isFile()) return answer.writeHead(404).end()
    answer.writeHead(200, { 'content-type': TYPES[extname(path)] ?? 'application/octet-stream', 'cache-control': 'no-store' }).end(readFileSync(path))
  })
  return new Promise((done, failed) => server.once('error', failed).listen(port, '127.0.0.1', () => done({ server, url: `http://127.0.0.1:${server.address().port}/` })))
}
