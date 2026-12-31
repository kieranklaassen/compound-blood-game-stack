"""Numbers the models for the game: python art/files.py writes game/files.blood from what lies in assets/ and from game/dirt.blood."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
first = [f'tractor_{k}' for k in ('paint', 'frame', 'cab', 'glass')] + ['rim', 'tyre_field', 'tyre_road', 'tyre_mud', 'portal', 'brush']
names = first + sorted(f.stem for f in (ROOT / 'assets').glob('*.glb') if f.stem not in first)
files = [f'{n}.glb' for n in names] + ['mud/tyre.glb']
(ROOT / 'game' / 'files.blood').write_text('/// The models by their numbers. Made by art/files.py.\nnamespace game\n\n'
    + ''.join(f'pub const F_{n.upper()}: u32 = {k}\n' for k, n in enumerate(names))
    + f'pub const F_TYRE_DIRT: u32 = {len(names)}\n/// The patches of dirt.blood come after these.\npub const F_DIRT: u32 = {len(files)}\n'
    + f'pub const FILES: [str; {len(files)}] = [{", ".join(chr(34) + f + chr(34) for f in files)}]\n'
    + '/// What the first picture can do without.\npub fn late_files() -> Vec<str> { [' + ', '.join(f'"{f}"' for f in files[len(first):-1]) + '] }\n')
# whose the files are: one line for all of them
credits = ROOT / 'CREDITS.md'
all_ = ', '.join(sorted(f.relative_to(ROOT).as_posix() for f in (ROOT / 'assets').rglob('*.glb')))
sounds = ', '.join(sorted(f.relative_to(ROOT).as_posix() for f in (ROOT / 'assets' / 'sound').glob('*.*')))
ui = ', '.join(sorted(f.relative_to(ROOT).as_posix() for f in (ROOT / 'assets' / 'ui').glob('*.webp')))
credits.write_text('\n'.join(f'- {all_}: made for Autobouwe, MIT' if l.startswith('- assets/') and '.glb' in l else f'- {sounds}: made for Autobouwe with Kkfonie by Kieran Klaassen, MIT' if l.startswith('- assets/sound/') else f'- {ui}: drawn for Autobouwe by art/ui.py, MIT' if l.startswith('- assets/ui/') else l for l in credits.read_text().split('\n')))
