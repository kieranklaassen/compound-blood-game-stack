# Module: browser_host

`host/blood2d.mjs` does for a browser what blood2D's Android runtime does in C++ and Kotlin.
No dependencies, and nothing outside its own folder is fetched.

## What this module is

The host calls the game's exports in this order:

1. `__wasm_call_ctors`, then `game_init(w, h)` in screen pixels, again after each resize.
2. `game_register_asset`, `_frame`, `_tag` and `_font` for what the manifest lists.
3. `game_save_load(ptr, len)` once, with the kept bytes.
4. Each frame: `game_update(seconds)`, `game_snapshot(ptr)`, `game_render_commands(ptr, max)`.
5. `game_touch(action, finger, x, y)`: 0 down, 1 up, 2 move, 3 cancel.
6. `game_save_export(ptr, max)` twice a second and when the page is hidden. 0 means nothing changed.
7. `game_pause` and `game_resume` when the page is hidden and shown.

Memory for text and bytes comes from `blood_alloc(size, align)`.

- A draw command is 72 bytes: 15 floats (`x y w h`, `u0 v0 u1 v1`, `r g b a`, turn, pivot `x y`), then
  three whole numbers: texture, kind (0 plain, 1 sprite, 2 distance-field text, 3 clip, 4 end of clip),
  flags (1 stored turned in the atlas, 2 flipped sideways, 4 flipped upside down).
- The snapshot is 24 numbers of 4 bytes. From 9: three volumes. From 18: scene, sounds to play
  as bits, music slot, music order (1 play, 2 stop, 3 pause, 4 go on), loop, mute.
- Sound opens at the first touch, because a browser allows it only then.
- Saves lie in `localStorage` under `blood2d:KEY`. Where a page is refused storage, the game plays without.

## Files (the module boundary)

- `host/blood2d.mjs`: the host.
- `host/blood2d.html`: the page. `blood2d.html#KEY` opens a game.

## Adopt into an existing app

1. Copy both files next to a folder `KEY/` with `game.wasm`, `manifest.json`, the atlases and the sounds.
2. Serve them. A browser opens no module from a `file:` address.

## Verify adoption

`npm run look -- KEY` says `ok`. In the page, `window.game.fps` and `window.game.commands` say how it runs.

## Gotcha: custom shaders are not drawn

blood2D lets a game bring its own shader as kind 16 and up. The host draws such a command as a
plain sprite. No example uses one.

## Gotcha: built for one version

The numbers above are ABI 12, blood2D at the commit in `stack.json`. After raising that pin,
compare its `runtime/android/app/src/main/cpp/game_jni.cpp` with the host.
