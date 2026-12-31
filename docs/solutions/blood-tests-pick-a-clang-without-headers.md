---
title: A 2D game's tests stop at 'stddef.h' file not found
module: blood2d
date: 2026-12-31
problem_type: gotcha
component: bin/lib/check.mjs
tags: [clang, path, tests, wasi]
applies_when: blood test refuses a 2D game because a C header is missing, while the game itself builds.
---

## Problem

`npm run build` worked and `blood test games/gem-catcher` refused with
`game_slot.c: fatal error: 'stddef.h' file not found`.

## Cause

blood2D holds one small C file. The build makes WebAssembly, and ORC BLOOD's clang is right for that. The tests run on
your computer, and that clang has no headers for it. It was on the `PATH` for both, and Blood took it although the
computer's own clang stood before it.

## Solution

The build puts ORC BLOOD's linker folder on the `PATH`. The tests do not.

## Prevention

A comment in `bin/lib/check.mjs`. Set the `PATH` for one command, never for the whole script.
