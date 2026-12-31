"""Makes the models lighter to send: python art/slim.py [name ...]. The page packs every file, and rounded numbers pack far better.

Places to half a millimetre, normals to 1/64, pictures as JPEG of quality 72; that of roughness and metal at half the size of the
colours, that of the lamps at a quarter. A file is done once: it carries a mark."""
import io, json, pathlib, struct, sys
import numpy as np
from PIL import Image

ASSETS = pathlib.Path(__file__).resolve().parent.parent / 'assets'
STEP = dict(POSITION=1 / 2048, NORMAL=1 / 64, TEXCOORD_0=1 / 4096)


def slim(path):
    b = path.read_bytes()
    n = struct.unpack('<I', b[12:16])[0]
    j, data = json.loads(b[20:20 + n]), b[28 + n:]
    if j['asset'].get('extras', {}).get('slim') == 2:
        return
    parts = [bytearray(data[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]) for v in j['bufferViews']]
    done = set()
    for m in j['meshes']:
        for prim in m['primitives']:
            for kind, a in prim['attributes'].items():
                acc = j['accessors'][a]
                if kind not in STEP or acc['componentType'] != 5126 or a in done:
                    continue
                done.add(a)
                assert 'byteStride' not in j['bufferViews'][acc['bufferView']]
                wide = int(acc['type'][3])
                off = acc.get('byteOffset', 0)
                v = np.frombuffer(bytes(parts[acc['bufferView']][off:off + acc['count'] * wide * 4]), '<f4')
                v = np.round(v / STEP[kind]) * STEP[kind] + 0.0
                v = v.reshape(-1, wide)
                if kind == 'NORMAL':
                    flat = np.abs(v).sum(1) == 0
                    v[flat] = (0, 1, 0)
                parts[acc['bufferView']][off:off + acc['count'] * wide * 4] = v.astype('<f4').tobytes()
                if kind == 'POSITION':
                    acc['min'], acc['max'] = v.min(0).tolist(), v.max(0).tolist()
    share = {}
    for m in j.get('materials', []):
        for kind, t in ((2, m.get('pbrMetallicRoughness', {}).get('metallicRoughnessTexture')), (4, m.get('emissiveTexture'))):
            if t:
                share[j['textures'][t['index']]['source']] = kind
    for n, im in enumerate(j.get('images', [])):
        k = im['bufferView']
        if im.get('mimeType') != 'image/jpeg':
            continue
        out = io.BytesIO()
        picture = Image.open(io.BytesIO(bytes(parts[k])))
        if n in share:
            picture = picture.resize([max(128, x // share[n]) for x in picture.size], Image.LANCZOS)
        picture.save(out, 'JPEG', quality=72, optimize=True, progressive=True)
        if len(out.getvalue()) < len(parts[k]):
            parts[k] = bytearray(out.getvalue())
    data = b''
    for v, p in zip(j['bufferViews'], parts):
        v['byteOffset'], v['byteLength'] = len(data), len(p)
        data += bytes(p) + b'\0' * (-len(p) % 4)
    j['buffers'][0]['byteLength'] = len(data)
    j['asset'].setdefault('extras', {})['slim'] = 2
    t = json.dumps(j, separators=(',', ':')).encode()
    t += b' ' * (-len(t) % 4)
    path.write_bytes(struct.pack('<III', 0x46546C67, 2, 28 + len(t) + len(data)) + struct.pack('<II', len(t), 0x4E4F534A) + t + struct.pack('<II', len(data), 0x004E4942) + data)


if __name__ == '__main__':
    for f in ([ASSETS / f'{n}.glb' for n in sys.argv[1:]] or sorted(ASSETS.rglob('*.glb'))):
        slim(f)
