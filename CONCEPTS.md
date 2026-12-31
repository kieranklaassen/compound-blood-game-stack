# Concepts

The words this stack uses, each with one meaning.

- **Game.** A folder in `games/` with a `game.json`. Its folder name is its **key**.
- **Kind.** `3d` (ORC BLOOD) or `2d` (blood2D).
- **Engine.** What a game is built on. A 3D game holds its engine; the 2D games share one in `engines/`.
- **Host.** The part outside the game that draws, plays sound and passes touches on. For 2D it is `host/`.
- **Play.** A written list of what the player presses, in a 3D game's `plays/`. The check plays it again.
- **Look.** A picture of a game in a browser without a window, drawn in software.
- **Site.** `dist/`: every game on one page.
- **Recipe.** A small JSON file that bloodrig turns into a model.
- **Figure.** A model with bones and moves.
- **Pin.** The exact commit or sum in `stack.json` that setup fetches.
- **Find.** A repository in the library, with a state that says how far somebody looked.
- **Module.** A named part of this stack with a doc and a line in `.template-manifest.yml`.
- **Doc-first module.** A module that is a written practice with no code here yet (`characters`).
