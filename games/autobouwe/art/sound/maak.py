"""Makes every sound of the game: python art/sound/maak.py KKF [NAME ...] renders the .kkf files here with Kkfonie,
cuts them to length, lets the loops go round, brings them to one loudness and writes assets/sound/.
It needs the command `kkf` with its source folder, ffmpeg and numpy, and the folder kkfonie-plugins beside this repository."""
import subprocess, sys, pathlib, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
HERE = pathlib.Path(__file__).parent; OUT = HERE.parents[1] / 'assets' / 'sound'; OUT.mkdir(exist_ok=True)
KKF, only = sys.argv[1], sys.argv[2:]
LOOPS = {'motor': 2, 'gas': 2, 'diesel_groot': 2, 'pruttel': 2, 'rups': 2, 'rol': 4, 'straal': 3, 'borstels': 3, 'hydro': 2, 'sirene': 2, 'krekels': 2, 'wieken': 2, 'stoom': 2, 'straalmotor': 3, 'politie': 2, 'autoalarm': 2}
ONCE = {'toeter': 1.1, 'luchthoorn': 1.8, 'kleintoet': .7, 'piep': .35, 'starten': 1.98, 'sissen': .9, 'moersleutel': 1.1, 'verfspuit': 1.1, 'knop': .16, 'bots': .9, 'munt': 1.3, 'kassa': 1.6,
        'splat:take=1': .55, 'splat:take=2': .55, 'splat:take=3': .55, 'plop:take=1': .3, 'plop:take=2': .3, 'klonk:take=1': 1.1, 'klonk:take=2': 1.1, 'schoon.kkf': 2.6, 'goed.kkf': 1.5, 'klok_1.kkf': 9, 'klok_2.kkf': 8, 'klok_3.kkf': 7, 'fout.kkf': .9,
        'kraak': 1.9, 'plank': .6, 'boing': .9, 'fluit': .85, 'koe:take=1': 1.5, 'koe:take=2': 1.5, 'schaap': .85, 'kip': .85, 'kakel': .85, 'hond': .5, 'eend': .7, 'uil': 2.35,
        'scheet:take=1': .62, 'scheet:take=2': .85, 'scheet:take=3': 1.1, 'roep:take=1': .42, 'roep:take=2': .42, 'roep:take=3': .42, 'oei:take=1': .6, 'oei:take=2': .6, 'oei:take=3': .6,
        'lach:take=1': 1.1, 'lach:take=2': 1.1, 'lach:take=3': 1.1, 'wc': 1.9, 'plons': .7, 'stort': 1.1, 'puin': 1.15, 'stoomfluit': 1.7, 'scheepshoorn': 1.75, 'bel': 1.3, 'tel': .2, 'ijsco': 6.5}
MUSIC = {'werkplaats.kkf': 16 * 4 * 60 / 104, 'onderweg.kkf': 24 * 4 * 60 / 132, 'monniken.kkf': 24}
R = 48000
def read(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-f', 'f32le', '-ac', '2', '-ar', str(R), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
def render(name, seconds):
    """Every take gets a folder of its own, so that they can be made side by side."""
    d = pathlib.Path(tempfile.mkdtemp())
    if name.endswith('.kkf'): src, what = HERE / name, str(HERE / name)
    else:
        effect, _, knob = name.partition(':'); text = (HERE / 'geluiden.kkf').read_text()
        if knob:
            k, v = knob.split('='); at = text.index(f'effect {effect} '); text = text[:at] + text[at:].replace(f'  {k} = 1\n', f'  {k} = {v}\n', 1)
        (d / 'geluiden.kkf').write_text(text); what = f"{d / 'geluiden.kkf'}:{effect}"
    r = subprocess.run([KKF, 'render', what, str(max(1, round(seconds + .05, 2)))], capture_output=True, text=True, cwd=d)
    f = [l.split('listen:')[1].strip() for l in r.stdout.split('\n') if 'listen:' in l]
    if not f: sys.exit(name + ': ' + r.stdout + r.stderr)
    return read(f[0])
def write(name, x, rate, kind, *how):
    n = 1 if x.ndim == 1 else x.shape[1]; f = OUT / f'{name}.{kind}'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', str(n), '-ar', str(R), '-i', '-', '-map_metadata', '-1', '-fflags', '+bitexact', '-flags:a', '+bitexact', '-ar', str(rate), *how, str(f)], input=x.astype(np.float32).tobytes(), check=True)
    print(f'{f.name:20} {len(x) / R:6.2f} s  peak {20 * np.log10(abs(x).max()):6.1f}  rms {10 * np.log10((x ** 2).mean()):6.1f}  {f.stat().st_size // 1024} KB')
def heard(x):
    """What a tablet lets one hear of it: hardly anything lies below 200 Hz."""
    f = np.fft.rfftfreq(len(x), 1 / R); return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (200 / np.maximum(f, 1)) ** 4), len(x))
def light(x):
    """Without what lies below 35 Hz: nobody hears it, and it knocks at the ends."""
    f = np.fft.rfftfreq(len(x), 1 / R); return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (35 / np.maximum(f, .1)) ** 6), len(x))
def round_(x, a, n, soft):
    """n samples from a on that go round: what comes behind them fades into their beginning."""
    out = x[a:a + n].copy(); k = np.linspace(0, 1, soft); k = k if x.ndim == 1 else k[:, None]
    out[:soft] = out[:soft] * k + x[a + n:a + n + soft] * (1 - k); return out
def loop(name):
    s = LOOPS[name]; x = light(render(name, s + 1.3).mean(1)); y = round_(x, R * 11 // 10, s * R, R // 20)
    y *= 10 ** (-20 / 20) / np.sqrt((heard(y) ** 2).mean()); y *= min(1, .89 / abs(y).max()); write(name, y, 32000, 'wav', '-c:a', 'pcm_s16le')
def once(name):
    s = ONCE[name]; x = light(render(name, s + .2).mean(1))[:int(s * R)]
    first = np.argmax(abs(x) > abs(x).max() * .01); x = x[max(0, first - 48):].copy(); e = R * 2 if name.startswith('klok_') else R // 25; x[-e:] *= np.linspace(1, 0, e)
    w = R // 20; loud = np.sqrt(np.convolve(heard(x) ** 2, np.ones(w) / w).max()); x *= 10 ** (-14 / 20) / loud; x = np.where(abs(x) > .6, np.sign(x) * (.6 + .3 * np.tanh((abs(x) - .6) / .3)), x)
    write(name.replace(':take=', '_').replace('.kkf', ''), x, 44100, 'mp3', '-c:a', 'libmp3lame', '-q:a', '3')
def music(name):
    """The second time round has the end of the first in its beginning. An mp3 gets a tenth of a second more on both sides."""
    s = MUSIC[name]; x = render(name, 2 * s); n = round(s * R); y = x[n:2 * n]; e = R * 12 // 100
    write(name[:-4], np.concatenate([y[-e:], y, y[:e]]), 44100, 'mp3', '-c:a', 'libmp3lame', '-q:a', '5'); print(f'{name}: one round is {n / R:.4f} s')
def birds(_):
    x = render('vogels.kkf', 34); y = round_(x, 8 * R, 24 * R, R * 3 // 2); y *= 10 ** (-24 / 20) / np.sqrt((y ** 2).mean()); y = np.tanh(y); e = R * 12 // 100
    write('vogels', np.concatenate([y[-e:], y, y[:e]]), 44100, 'mp3', '-c:a', 'libmp3lame', '-q:a', '6')
jobs = [(loop, n) for n in LOOPS] + [(once, n) for n in ONCE] + [(music, n) for n in MUSIC] + [(birds, 'vogels.kkf')]
with ThreadPoolExecutor(4) as pool: list(pool.map(lambda j: j[0](j[1]), [j for j in jobs if not only or any(j[1].startswith(o) for o in only)]))
