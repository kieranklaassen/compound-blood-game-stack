// Each game's own checks: ORC BLOOD's for a 3D game with its kept plays, Blood's tests for a 2D game.
import { blood, games, has, orc, stop } from './stack.mjs'

export default function check([only]) {
  const faults = []
  for (const { key, kind } of games(only)) {
    console.log(`\n== ${key}`)
    try {
      if (kind === '3d') orc(key, ['check'])
      // Blood's tests run on this computer, not in a browser, so they need its own clang with its C headers.
      // ORC BLOOD's clang has none, and Blood picks it wherever it stands in PATH: see docs/solutions.
      else if (has('clang')) blood(['test', `games/${key}`])
      else { blood(['check', `games/${key}`]); console.log('NOT TESTED: the unit tests need clang. Only the types were checked.') }
    } catch (error) { console.error(error.message); faults.push(key) }
  }
  if (faults.length) stop(`Not right yet: ${faults.join(', ')}`)
}
