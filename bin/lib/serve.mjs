import { spawn } from 'node:child_process'
import { built, host } from './files.mjs'
import { stop } from './stack.mjs'

export default async function serve([port = '4300']) {
  built()
  const { url } = await host(Number(port)).catch((error) => stop(`The port ${port} is not free (${error.code}). Try: npm run serve -- 4301`))
  console.log(`${url}   (Ctrl+C ends it)`)
  if (process.stdout.isTTY) spawn(process.platform === 'darwin' ? 'open' : 'xdg-open', [url], { stdio: 'ignore' }).on('error', () => {})
}
