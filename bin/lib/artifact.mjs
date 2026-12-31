// What a Claude artifact is made of: every file of dist/ with the path it is served at.
import { built, files } from './files.mjs'
import { stop } from './stack.mjs'

const MB = 1024 * 1024
export const LIMITS = { count: 256, file: 32 * MB, all: 64 * MB }

export function problems(list) {
  const all = list.reduce((sum, { bytes }) => sum + bytes, 0)
  return [
    list.length > LIMITS.count && `${list.length} files, and one upload holds ${LIMITS.count}. Send the rest in a second one.`,
    ...list.filter(({ bytes }) => bytes > LIMITS.file).map(({ as }) => `${as} is larger than 32 MB.`),
    all > LIMITS.all && `${Math.round(all / MB)} MB in all, and one upload holds 64 MB.`,
  ].filter(Boolean)
}

export default function artifact() {
  built()
  const list = files(), wrong = problems(list)
  console.log(JSON.stringify(list.map(({ as, path }) => ({ as, path }))))
  if (wrong.length) stop(wrong.join('\n'))
}
