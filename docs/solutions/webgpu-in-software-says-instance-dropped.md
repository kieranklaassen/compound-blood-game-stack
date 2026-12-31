---
title: WebGPU without a graphics card says "Instance dropped"
module: testing
date: 2026-12-31
problem_type: gotcha
component: bin/lib/look.mjs
tags: [webgpu, playwright, swiftshader, linux, ci]
applies_when: A 3D game is opened in a browser without a window, on a computer without a graphics card.
---

## Problem

A 3D game that `orc publish` had just opened did not start in our own Playwright run. The page said
`Instance dropped in popErrorScope`, and `Instance dropped error in getCompilationInfo` once for every shader.
It read like a broken shader.

## Cause

The browser's graphics process had died. `--use-webgpu-adapter=swiftshader` alone draws WebGPU in software, but the
page around it still goes through a graphics driver that a bare Linux does not have.

## Solution

The whole set of flags in `bin/lib/look.mjs`. On Linux `--use-vulkan=swiftshader`, `--enable-features=Vulkan` and
`--disable-vulkan-surface` go with `--use-angle=swiftshader`. The same page then drew within 20 seconds.

## Prevention

Take the flags from `look.mjs` for any other script. They follow ORC BLOOD's own list in `cli/lib/browser.mjs`.
