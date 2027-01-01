"""Makes the patches of mud lighter to send: python art/slim_mud.py. Nobody sees two millimetres in mud, and rounder numbers pack
far better: places to 1/512 m, normals to 1/16, colours to 32 steps. It can be done again without harm."""
import json, pathlib, struct, zlib
import numpy as np

MUD = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'mud'
was = now = 0
for f in sorted(MUD.glob('*.glb')):
    b = bytearray(f.read_bytes())
    was += len(zlib.compress(bytes(b), 9))
    n = struct.unpack('<I', b[12:16])[0]
    j, start = json.loads(bytes(b[20:20 + n])), 28 + n
    for m in j['meshes']:
        for p in m['primitives']:
            for kind, a in p['attributes'].items():
                acc = j['accessors'][a]
                at = start + j['bufferViews'][acc['bufferView']].get('byteOffset', 0) + acc.get('byteOffset', 0)
                wide = int(acc['type'][3])
                many = acc['count'] * wide
                if acc['componentType'] == 5126:
                    v = np.frombuffer(bytes(b[at:at + many * 4]), '<f4')
                    step = 1 / 512 if kind == 'POSITION' else 1 / 16
                    v = (np.round(v / step) * step + 0.0).reshape(-1, wide)
                    if kind == 'NORMAL':
                        v[np.abs(v).sum(1) == 0] = (0, 1, 0)
                    b[at:at + many * 4] = v.astype('<f4').tobytes()
                    if kind == 'POSITION' and (v.min(0) < np.array(acc['min']) - 1e-6).any() | (v.max(0) > np.array(acc['max']) + 1e-6).any():
                        # the frame said in the header has to hold what is in it: keep the header's length
                        lo, hi = np.maximum(v, acc['min']), acc['max']
                        b[at:at + many * 4] = np.minimum(lo, hi).astype('<f4').tobytes()
                elif acc['componentType'] == 5123 and kind.startswith('COLOR'):
                    v = np.frombuffer(bytes(b[at:at + many * 2]), '<u2').astype(float)
                    b[at:at + many * 2] = np.round(np.round(v / 65535 * 31) / 31 * 65535).astype('<u2').tobytes()
    now += len(zlib.compress(bytes(b), 9))
    f.write_bytes(b)
print(was // 1000, '->', now // 1000, 'KB packed')
