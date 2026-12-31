// Opens every game of dist/ the way a visitor does, in a browser without a window, and keeps a picture of each.
// WebGPU is drawn in software here, so this says whether a game starts, never how fast it is.
import { createRequire } from 'node:module'
import { mkdirSync } from 'node:fs'
import { join } from 'node:path'
import { built, host } from './files.mjs'
import { browser, games, playwright, stack, stop } from './stack.mjs'

// These belong together. Without the software Vulkan the browser's graphics process dies on a bare Linux, and every
// shader then fails with "Instance dropped". See docs/solutions.
const FLAGS = ['--enable-unsafe-webgpu', '--use-webgpu-adapter=swiftshader', '--enable-unsafe-swiftshader', '--use-angle=swiftshader', '--mute-audio',
  ...(process.platform === 'linux' ? ['--use-vulkan=swiftshader', '--enable-features=Vulkan', '--disable-vulkan-surface', '--no-sandbox'] : [])]

export default async function look([only]) {
  built()
  const { chromium } = createRequire(import.meta.url)(playwright())
  const { server, url } = await host(), window = await chromium.launch({ executablePath: browser(), args: FLAGS }), faults = []
  mkdirSync(stack('look'), { recursive: true })
  try {
    for (const { key, kind } of games(only)) {
      const page = await window.newPage({ viewport: { width: 720, height: 760 } }), said = []
      page.on('pageerror', (error) => said.push(error.message))
      page.on('response', (answer) => answer.status() >= 400 && !answer.url().endsWith('/favicon.ico') && said.push(`${answer.status()} ${answer.url()}`))
      await page.goto(`${url}#${key}`)
      if (kind === '2d') {
        const inside = await (await page.waitForSelector('iframe')).contentFrame()
        const drew = await inside.waitForFunction(() => window.game?.commands > 0, null, { timeout: 20000 }).catch(() => null)
        if (!drew) said.push('the game drew nothing in 20 seconds')
        await page.mouse.click(360, 420)
        await page.waitForTimeout(700)
      }
      const picture = join(stack('look'), `${key}.png`)
      // A black frame is a few kilobytes. A 3D scene with light on it is far more.
      let bytes = 0
      for (const until = Date.now() + (kind === '3d' ? 60000 : 1000); !said.length && Date.now() < until; await page.waitForTimeout(1000)) {
        bytes = (await page.screenshot({ path: picture, timeout: 60000 })).length
        if (kind === '2d' || bytes > 200_000) break
      }
      if (kind === '3d' && !said.length && bytes <= 200_000) said.push(`the picture is still nearly empty after a minute (${bytes} bytes)`)
      if (said.length) { faults.push(key); await page.screenshot({ path: picture }).catch(() => {}) }
      console.log(`${said.length ? 'WRONG   ' : 'ok      '} ${key}  ${picture}${said.map((line) => `\n         ${line}`).join('')}`)
      await page.close()
    }
  } finally { await window.close(); server.close() }
  if (faults.length) stop(`These did not start: ${faults.join(', ')}`)
}
