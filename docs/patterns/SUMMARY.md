# Patterns

The habits that recur here, each with the file that shows it best.

| Pattern | What it is | Where to see it |
| --- | --- | --- |
| Pinned, then fetched | Every tool has a commit or a sum, and a wrong sum stops setup. | `stack.json`, `bin/lib/setup.mjs` |
| The game imports nothing | A game says what to draw as plain numbers in its memory, and the host reads them. One game runs on Android and in a browser. | `host/blood2d.mjs` |
| One command, small files | `bin/stack.mjs` picks the file, and each command is one function. | `bin/stack.mjs` |
| A fault says what to do | An expected fault is a sentence with the next command in it. Any other shows its stack. | `Stop` in `bin/lib/stack.mjs` |
| Look, then say | A game is opened as a visitor does and its picture is kept. | `bin/lib/look.mjs` |
| Fetched, not copied | A tool with a licence that spreads stays outside git. | `bin/lib/model.mjs` |
| Say what was not checked | Each check ends with what it left out. | `docs/modules/testing.md` |
