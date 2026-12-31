// The browser side of a blood2D game: what its Android runtime does in C++ (Vulkan, AAudio, touch, saves).
// The game is the same Blood source, built to WebAssembly, and it imports nothing. docs/modules/browser_host.md
// has the whole contract between the two.
const VS = `#version 300 es
in vec2 p; in vec2 t; in vec4 c; uniform vec2 s; out vec2 vt; out vec4 vc;
void main(){ vt=t; vc=c; gl_Position=vec4(p.x/s.x*2.-1., 1.-p.y/s.y*2., 0., 1.); }`;
const FS = `#version 300 es
precision highp float; in vec2 vt; in vec4 vc; uniform sampler2D tex; uniform int kind; out vec4 o;
void main(){ vec4 q=texture(tex,vt);
  if(kind==0) o=vc;
  else if(kind==2){ float w=max(fwidth(q.a)*.75,.004); o=vec4(vc.rgb, vc.a*smoothstep(.5-w,.5+w,q.a)); }
  else o=q*vc; }`;
const MAX = 2048, CMD = 72;

export async function start(canvas, key) {
  const base = `./${key}/`;
  const [manifest, wasm] = await Promise.all([
    fetch(base + 'manifest.json').then(r => r.json()),
    fetch(base + 'game.wasm').then(r => r.arrayBuffer()).then(b => WebAssembly.instantiate(b, {})),
  ]);
  const x = wasm.instance.exports, mem = () => x.memory.buffer;
  x.__wasm_call_ctors?.();

  // ---- picture
  const gl = canvas.getContext('webgl2', { alpha: false, antialias: false });
  if (!gl) throw new Error('This browser has no WebGL2.');
  const prog = gl.createProgram();
  for (const [type, src] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) {
    const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    gl.attachShader(prog, s);
  }
  gl.linkProgram(prog); gl.useProgram(prog);
  const uS = gl.getUniformLocation(prog, 's'), uKind = gl.getUniformLocation(prog, 'kind');
  const verts = new Float32Array(MAX * 6 * 8);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, verts.byteLength, gl.DYNAMIC_DRAW);
  for (const [name, n, off] of [['p', 2, 0], ['t', 2, 8], ['c', 4, 16]]) {
    const l = gl.getAttribLocation(prog, name);
    gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, n, gl.FLOAT, false, 32, off);
  }
  gl.enable(gl.BLEND);
  gl.blendFuncSeparate(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA, gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  const tex = { 0: gl.createTexture() };
  gl.bindTexture(gl.TEXTURE_2D, tex[0]);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([255, 255, 255, 255]));
  await Promise.all(manifest.pages.map(async pg => {
    const img = await createImageBitmap(await (await fetch(base + pg.file)).blob(), { premultiplyAlpha: 'none' });
    const t = tex[pg.slot] = gl.createTexture(), f = pg.filter === 'nearest' ? gl.NEAREST : gl.LINEAR;
    gl.bindTexture(gl.TEXTURE_2D, t);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
    for (const k of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, k, f);
    for (const k of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE);
  }));

  // ---- tell the game about its assets
  const put = bytes => { const p = x.blood_alloc(Math.max(bytes.length, 1), 8); new Uint8Array(mem(), p, bytes.length).set(bytes); return p; };
  const str = s => { const b = new TextEncoder().encode(s); return [put(b), b.length]; };
  const register = () => {
    for (const a of manifest.assets) {
      const [p, n] = str(a.path);
      x.game_register_asset(a.slot, p, n, a.width, a.height, a.frame_count, a.frame_duration_ms, a.loop_mode, a.u0, a.v0, a.u1, a.v1);
      a.frames.forEach((f, i) => x.game_register_frame(a.slot, p, n, a.width, a.height, a.frame_count, a.frame_duration_ms,
        a.loop_mode, i, f.u0, f.v0, f.u1, f.v1, f.x, f.y, f.w, f.h, f.flags));
      for (const t of a.tags ?? []) x.game_register_tag(p, n, ...str(t.name), t.from, t.to, t.direction);
    }
    for (const f of manifest.fonts) {
      const adv = new Uint16Array(f.advances_units), off = new Int16Array(f.offsets_units);
      x.game_register_font(...str(f.path), f.cols, f.rows, f.first_char, f.char_count, f.cell_w, f.cell_h, f.line_gap, f.is_sdf ? 1 : 0,
        put(new Uint8Array(adv.buffer)), adv.length, put(new Uint8Array(off.buffer)), off.length);
    }
  };
  const size = () => {
    const r = canvas.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2);
    return [Math.max(1, Math.round(r.width * d)), Math.max(1, Math.round(r.height * d))];
  };
  [canvas.width, canvas.height] = size();
  x.game_init(canvas.width, canvas.height); register();
  const cmds = x.blood_alloc(MAX * CMD, 8), snap = x.blood_alloc(96, 8);

  // ---- saves: the game writes bytes when something changed, and reads them once at the start
  const SAVE = 65536, slot = `blood2d:${key}`, room = x.blood_alloc(SAVE, 8);
  const keep = () => {
    const n = x.game_save_export?.(room, SAVE) ?? 0;
    if (n > 0 && n <= SAVE) try { localStorage.setItem(slot, btoa(String.fromCharCode(...new Uint8Array(mem(), room, n)))); } catch { /* a page may be refused storage */ }
  };
  try {
    const kept = localStorage.getItem(slot);
    if (kept) { const bytes = Uint8Array.from(atob(kept), c => c.charCodeAt(0)); x.game_save_load?.(put(bytes), bytes.length); }
  } catch { /* no storage, or not a save */ }

  // ---- sound: made on the first touch, because a browser allows it only then
  let ac, sounds = {}, song = null, wantSong = null, sfxBus, musicBus, mute = false;
  const openSound = () => {
    if (ac) { if (ac.state !== 'running') ac.resume(); return; }
    ac = new AudioContext(); ac.resume();
    sfxBus = ac.createGain(); musicBus = ac.createGain();
    sfxBus.connect(ac.destination); musicBus.connect(ac.destination);
    for (const a of manifest.audio) fetch(base + a.path).then(r => r.arrayBuffer()).then(b => ac.decodeAudioData(b))
      .then(b => { sounds[a.slot] = b; if (wantSong?.slot === a.slot) play(wantSong); });
  };
  const play = w => { song?.stop(); song = null; if (!ac || !sounds[w.slot]) return;
    song = ac.createBufferSource(); song.buffer = sounds[w.slot]; song.loop = w.loop; song.connect(musicBus); song.start(); };

  // ---- fingers (0 down, 1 up, 2 move, 3 cancel, in screen pixels)
  const ids = new Map();
  const touch = (action, e) => {
    if (action === 0) { let i = 0; while ([...ids.values()].includes(i)) i++; ids.set(e.pointerId, i); canvas.setPointerCapture(e.pointerId); openSound(); }
    if (!ids.has(e.pointerId)) return;
    const r = canvas.getBoundingClientRect();
    x.game_touch(action, ids.get(e.pointerId), (e.clientX - r.left) / r.width * canvas.width, (e.clientY - r.top) / r.height * canvas.height);
    if (action === 1 || action === 3) ids.delete(e.pointerId);
    e.preventDefault();
  };
  canvas.addEventListener('pointerdown', e => touch(0, e)); canvas.addEventListener('pointerup', e => touch(1, e));
  canvas.addEventListener('pointermove', e => touch(2, e)); canvas.addEventListener('pointercancel', e => touch(3, e));

  // ---- one frame
  const state = { fps: 0, commands: 0, scene: 0, x };
  const CORNERS = [0, 1, 2, 1, 3, 2];
  function draw() {
    const n = x.game_render_commands(cmds, MAX); state.commands = n;
    const f = new Float32Array(mem(), cmds, n * 18), u = new Uint32Array(mem(), cmds, n * 18);
    const W = canvas.width, H = canvas.height, runs = []; let v = 0;
    for (let i = 0; i < n; i++) {
      const b = i * 18, kind = u[b + 16], t = u[b + 15];
      if (kind === 3 || kind === 4) { runs.push({ kind, clip: [f[b], f[b + 1], f[b + 2], f[b + 3]] }); continue; }
      const last = runs.at(-1);
      if (last && last.kind === kind && last.t === t) last.n += 6; else runs.push({ kind, t, at: v / 8, n: 6 });
      const X = f[b], Y = f[b + 1], w = f[b + 2], h = f[b + 3], u0 = f[b + 4], v0 = f[b + 5], u1 = f[b + 6], v1 = f[b + 7];
      const rot = f[b + 12], px = f[b + 13], py = f[b + 14], fl = u[b + 17], cs = Math.cos(rot), sn = Math.sin(rot);
      for (const k of CORNERS) {
        const cx = k & 1, cy = k >> 1, tx = fl & 2 ? 1 - cx : cx, ty = fl & 4 ? 1 - cy : cy;
        const lx = w * (cx - px), ly = h * (cy - py);
        verts[v++] = X + w * px + lx * cs - ly * sn; verts[v++] = Y + h * py + lx * sn + ly * cs;
        if (fl & 1) { verts[v++] = u1 + (u0 - u1) * ty; verts[v++] = v0 + (v1 - v0) * tx; }
        else { verts[v++] = u0 + (u1 - u0) * tx; verts[v++] = v0 + (v1 - v0) * ty; }
        verts[v++] = f[b + 8]; verts[v++] = f[b + 9]; verts[v++] = f[b + 10]; verts[v++] = f[b + 11];
      }
    }
    gl.viewport(0, 0, W, H); gl.disable(gl.SCISSOR_TEST);
    gl.clearColor(.059, .067, .082, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniform2f(uS, W, H); gl.bufferSubData(gl.ARRAY_BUFFER, 0, verts, 0, v);
    for (const r of runs) {
      if (r.kind === 3) { const [a, b, w, h] = r.clip; gl.enable(gl.SCISSOR_TEST); gl.scissor(a, H - b - h, Math.max(0, w), Math.max(0, h)); continue; }
      if (r.kind === 4) { gl.disable(gl.SCISSOR_TEST); continue; }
      gl.uniform1i(uKind, r.kind); gl.bindTexture(gl.TEXTURE_2D, tex[r.t] ?? tex[0]); gl.drawArrays(gl.TRIANGLES, r.at, r.n);
    }
  }
  function listen() {
    x.game_snapshot(snap);
    const f = new Float32Array(mem(), snap, 24), u = new Uint32Array(mem(), snap, 24);
    state.scene = u[18];
    if (u[21] === 1) { wantSong = { slot: u[20], loop: !!u[22] }; play(wantSong); }
    else if (u[21] === 2) { wantSong = null; song?.stop(); song = null; }
    else if (u[21] === 3 && song) song.playbackRate.value = 0;
    else if (u[21] === 4 && song) song.playbackRate.value = 1;
    if (!ac) return;
    const on = u[23] || mute ? 0 : f[9];
    musicBus.gain.value = on * f[10]; sfxBus.gain.value = on * f[11];
    for (let i = 0; i < 32; i++) if (u[19] >>> i & 1 && sounds[i]) { const s = ac.createBufferSource(); s.buffer = sounds[i]; s.connect(sfxBus); s.start(); }
  }
  let before = 0, frames = 0, since = 0, id = 0, running = false;
  function tick(now) {
    if (!running) return;
    id = requestAnimationFrame(tick);
    const [w, h] = size();
    if (w !== canvas.width || h !== canvas.height) { canvas.width = w; canvas.height = h; x.game_init(w, h); }
    x.game_update(Math.min((now - before) / 1000, .05)); before = now; listen(); draw();
    if (++frames && now - since > 500) { state.fps = Math.round(frames * 1000 / (now - since)); frames = 0; since = now; keep(); }
  }
  const go = () => { if (running) return; running = true; x.game_resume?.(); if (ac) ac.resume(); before = since = performance.now(); frames = 0; id = requestAnimationFrame(tick); };
  const halt = () => { if (!running) return; running = false; cancelAnimationFrame(id); keep(); x.game_pause?.(); ac?.suspend(); };
  document.addEventListener('visibilitychange', () => document.hidden ? halt() : go());
  go();
  return Object.assign(state, { go, halt, mute: v => mute = v });
}
