---
title: Blood's install script cannot be reached
module: setup
date: 2026-12-31
problem_type: gotcha
component: bin/lib/setup.mjs
tags: [install, network, cloud]
applies_when: blood-lang.org is refused, as in a cloud session with a list of allowed hosts.
---

## Problem

`curl -fsSL https://blood-lang.org/install.sh` was refused with 403 in a cloud session.

## Cause

The session's network allowed GitHub and did not allow that host.

## Solution

`npm run setup` fetches the archive from the GitHub releases of `anomalyco/blood` and holds it to the sum in `stack.json`.
The sums come from the release's own `SHA256SUMS.txt`.
