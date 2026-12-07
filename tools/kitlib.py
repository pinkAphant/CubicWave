"""cubicwave kit library: deterministic glTF 2.0 writer, modular geometry, flat-shaded previewer.

Conventions (see docs/COORDINATES.md):
  units      metres
  up         +Y
  facing     +Z points at the operator (screen-normal)
  origin     Y = 0 is the floor plane
  lattice    integer millimetres; all rotations are multiples of 90 degrees about Y

Design note: the modular kit never needs continuous SO(3) interpolation. Placement lives in
Z^3 (millimetres) crossed with C4 (quarter turns about Y), a discrete group whose composition is
exact integer arithmetic. No quaternions are stored, so there is no double cover ambiguity, no
gimbal path, and no holonomy when a wall ring closes on itself.

Requires Pillow for preview rendering only; the .glb writer is pure stdlib.
"""

import json
import struct

# ----------------------------------------------------------------------------- glb writer


_C = {"f32": 5126, "u16": 5123, "u32": 5125}
_A = {"VEC3": 3, "VEC2": 2, "SCALAR": 1}


class Gltf:
    """Minimal, correct glTF 2.0 binary container writer."""

    def __init__(self, generator="cubicwave-kit/0.1"):
        self.generator = generator
        self.bin = bytearray()
        self.views = []
        self.accessors = []
        self.meshes = []
        self.nodes = []
        self.materials = []
        self.textures = []
        self.images = []
        self.samplers = []
        self.root = []

    # -- primitives ---------------------------------------------------------
    def _view(self, data, target=None):
        while len(self.bin) % 4:
            self.bin.append(0)
        off = len(self.bin)
        self.bin.extend(data)
        view = {"buffer": 0, "byteOffset": off, "byteLength": len(data)}
        if target is not None:
            view["target"] = target
        self.views.append(view)
        return len(self.views) - 1

    def _accessor(self, view, ctype, count, atype, extra=None):
        acc = {"bufferView": view, "componentType": _C[ctype], "count": count, "type": atype}
        if extra:
            acc.update(extra)
        self.accessors.append(acc)
        return len(self.accessors) - 1

    # -- content ------------------------------------------------------------
    def add_texture(self, png_bytes):
        view = self._view(png_bytes)
        self.images.append({"bufferView": view, "mimeType": "image/png", "name": "grid"})
        self.samplers.append({
            "magFilter": 9729, "minFilter": 9987, "wrapS": 10497, "wrapT": 10497,
        })
        self.textures.append({"sampler": len(self.samplers) - 1, "source": len(self.images) - 1})
        return len(self.textures) - 1

    def add_material(self, name, texture, base=(1.0, 1.0, 1.0), roughness=0.86, metallic=0.0):
        mat = {
            "name": name,
            "pbrMetallicRoughness": {
                "baseColorFactor": [base[0], base[1], base[2], 1.0],
                "metallicFactor": metallic,
                "roughnessFactor": roughness,
            },
            "doubleSided": False,
        }
        if texture is not None:
            mat["pbrMetallicRoughness"]["baseColorTexture"] = {"index": texture}
        self.materials.append(mat)
        return len(self.materials) - 1

    def add_mesh(self, name, geom, material):
        pos, nrm, uv, idx = geom["pos"], geom["nrm"], geom["uv"], geom["idx"]
        vb = lambda seq, n: b"".join(struct.pack("<%df" % n, *v) for v in seq)
        code = "u16" if len(pos) < 65536 else "u32"
        ifmt = "<H" if code == "u16" else "<I"
        vp = self._view(vb(pos, 3), 34962)
        vn = self._view(vb(nrm, 3), 34962)
        vt = self._view(vb(uv, 2), 34962)
        vi = self._view(b"".join(struct.pack(ifmt, i) for i in idx), 34963)
        lo = [min(p[k] for p in pos) for k in range(3)]
        hi = [max(p[k] for p in pos) for k in range(3)]
        ap = self._accessor(vp, "f32", len(pos), "VEC3", {"min": lo, "max": hi})
        an = self._accessor(vn, "f32", len(nrm), "VEC3")
        at = self._accessor(vt, "f32", len(uv), "VEC2")
        ai = self._accessor(vi, code, len(idx), "SCALAR")
        self.meshes.append({
            "name": name,
            "primitives": [{
                "attributes": {"POSITION": ap, "NORMAL": an, "TEXCOORD_0": at},
                "indices": ai,
                "material": material,
                "mode": 4,
            }],
        })
        return len(self.meshes) - 1

    def add_node(self, name, mesh, translation=(0.0, 0.0, 0.0)):
        self.nodes.append({
            "name": name,
            "mesh": mesh,
            "translation": [round(t, 6) for t in translation],
        })
        self.root.append(len(self.nodes) - 1)

    # -- output -------------------------------------------------------------
    def write(self, path):
        doc = {
            "asset": {"version": "2.0", "generator": self.generator},
            "scene": 0,
            "scenes": [{"name": "kit", "nodes": self.root}],
            "nodes": self.nodes,
            "meshes": self.meshes,
            "materials": self.materials,
            "accessors": self.accessors,
            "bufferViews": self.views,
            "buffers": [{"byteLength": len(self.bin)}],
        }
        if self.textures:
            doc["textures"] = self.textures
            doc["images"] = self.images
            doc["samplers"] = self.samplers
        js = json.dumps(doc, separators=(",", ":"), sort_keys=True).encode("utf-8")
        while len(js) % 4:
            js += b" "
        body = bytearray(self.bin)
        while len(body) % 4:
            body.append(0)
        total = 12 + 8 + len(js) + 8 + len(body)
        with open(path, "wb") as fh:
            fh.write(struct.pack("<III", 0x46546C67, 2, total))
            fh.write(struct.pack("<II", len(js), 0x4E4F534A))
            fh.write(js)
            fh.write(struct.pack("<II", len(body), 0x004E4942))
            fh.write(body)
        return total


# ----------------------------------------------------------------------------- geometry


def _quad(p0, p1, p2, p3, n, uv, out):
    """Append one outward-facing quad as two triangles."""
    base = len(out["pos"])
    for p, t in zip((p0, p1, p2, p3), uv):
        out["pos"].append((round(p[0], 6), round(p[1], 6), round(p[2], 6)))
        out["nrm"].append(n)
        out["uv"].append(t)
    out["idx"] += [base, base + 1, base + 2, base, base + 2, base + 3]
    out["faces"].append({"p": (p0, p1, p2, p3), "n": n})


def box(x0, x1, y0, y1, z0, z1, uvs=1.0):
    """Axis-aligned box with world-space planar UVs (1 UV unit == 1 metre)."""
    out = {"pos": [], "nrm": [], "uv": [], "idx": [], "faces": []}
    s = uvs
    # +Z, -Z, +X, -X, +Y, -Y
    _quad((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), (0, 0, 1),
          [(x0 * s, y0 * s), (x1 * s, y0 * s), (x1 * s, y1 * s), (x0 * s, y1 * s)], out)
    _quad((x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (0, 0, -1),
          [(-x1 * s, y0 * s), (-x0 * s, y0 * s), (-x0 * s, y1 * s), (-x1 * s, y1 * s)], out)
    _quad((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (1, 0, 0),
          [(-z1 * s, y0 * s), (-z0 * s, y0 * s), (-z0 * s, y1 * s), (-z1 * s, y1 * s)], out)
    _quad((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0), (-1, 0, 0),
          [(z0 * s, y0 * s), (z1 * s, y0 * s), (z1 * s, y1 * s), (z0 * s, y1 * s)], out)
    _quad((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0), (0, 1, 0),
          [(x0 * s, -z1 * s), (x1 * s, -z1 * s), (x1 * s, -z0 * s), (x0 * s, -z0 * s)], out)
    _quad((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), (0, -1, 0),
          [(x0 * s, z0 * s), (x1 * s, z0 * s), (x1 * s, z1 * s), (x0 * s, z1 * s)], out)
    return out


def merge(*geoms):
    """Concatenate geometries into one mesh, offsetting indices. No overlap removal."""
    out = {"pos": [], "nrm": [], "uv": [], "idx": [], "faces": []}
    for g in geoms:
        base = len(out["pos"])
        out["pos"].extend(g["pos"])
        out["nrm"].extend(g["nrm"])
        out["uv"].extend(g["uv"])
        out["idx"].extend(i + base for i in g["idx"])
        out["faces"].extend(g["faces"])
    return out


def triangular_panel(side, z0, z1, base_y=0.0):
    """Equilateral triangle panel (side metres), flat in XY, thickness along Z."""
    h = side * 3 ** 0.5 / 2.0
    a = (-side / 2.0, base_y, 0.0)
    b = (side / 2.0, base_y, 0.0)
    c = (0.0, base_y + h, 0.0)
    out = {"pos": [], "nrm": [], "uv": [], "idx": [], "faces": []}

    def put(p, z, uv):
        out["pos"].append((round(p[0], 6), round(p[1], 6), round(z, 6)))
        out["uv"].append(uv)

    # front (+Z) and back (-Z) triangles
    n0 = len(out["pos"])
    for p in (a, b, c):
        put(p, z1, (p[0], p[1]))
        out["nrm"].append((0, 0, 1))
    out["idx"] += [n0, n0 + 1, n0 + 2]
    out["faces"].append({"p": (a + (z1,), b + (z1,), c + (z1,)), "n": (0, 0, 1)})

    n1 = len(out["pos"])
    for p in (c, b, a):
        put(p, z0, (-p[0], p[1]))
        out["nrm"].append((0, 0, -1))
    out["idx"] += [n1, n1 + 1, n1 + 2]
    out["faces"].append({"p": (c + (z0,), b + (z0,), a + (z0,)), "n": (0, 0, -1)})

    # three side walls
    edges = [(b, a), (c, b), (a, c)]
    for p, q in edges:
        ex, ey = q[0] - p[0], q[1] - p[1]
        nrm = (round(ey / ((ex * ex + ey * ey) ** 0.5), 6), round(-ex / ((ex * ex + ey * ey) ** 0.5), 6), 0.0)
        n0 = len(out["pos"])
        pz, qz = p + (z1,), q + (z1,)
        pz0, qz0 = p + (z0,), q + (z0,)
        for pt, uv in ((pz, (0, 0)), (qz, (1, 0)), (qz0, (1, 1)), (pz0, (0, 1))):
            out["pos"].append((round(pt[0], 6), round(pt[1], 6), round(pt[2], 6)))
            out["uv"].append(uv)
            out["nrm"].append(nrm)
        out["idx"] += [n0, n0 + 1, n0 + 2, n0, n0 + 2, n0 + 3]
        out["faces"].append({"p": (pz, qz, qz0, pz0), "n": nrm})
    return out


# ----------------------------------------------------------------------------- texture


def graph_paper(size=512, metres=1.0, minor=0.25, seed=67):
    """Cute graph-paper placeholder texture. 1 texture tile == `metres` of surface."""
    from PIL import Image, ImageDraw

    rnd = _Rng(seed)
    img = Image.new("RGB", (size, size), (243, 240, 231))
    px = img.load()
    for y in range(size):  # paper grain
        for x in range(size):
            n = rnd.next_int(9) - 4
            r, g, b = px[x, y]
            px[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)), max(0, min(255, b + n)))

    d = ImageDraw.Draw(img, "RGBA")
    step = size * minor / metres
    i = 0
    x = 0.0
    while x < size + 0.5:
        col = (146, 163, 178, 110) if i % 4 else (108, 128, 146, 165)
        w = 1 if i % 4 else 2
        d.line([(x, 0), (x, size)], fill=col, width=w)
        d.line([(0, x), (size, x)], fill=col, width=w)
        x += step
        i += 1
    # corner registration ticks: reads as "I am a placeholder, please replace me"
    m = int(size * 0.06)
    for (cx, cy, dx, dy) in ((0, 0, 1, 1), (size - 1, 0, -1, 1), (0, size - 1, 1, -1), (size - 1, size - 1, -1, -1)):
        d.line([(cx, cy), (cx + dx * m, cy)], fill=(214, 122, 92, 200), width=3)
        d.line([(cx, cy), (cx, cy + dy * m)], fill=(214, 122, 92, 200), width=3)
    return img


class _Rng:
    """Tiny deterministic xorshift; identical output on every machine."""

    def __init__(self, seed=67):
        self.s = seed & 0xFFFFFFFF or 0x9E3779B9

    def next_int(self, n):
        s = self.s
        s ^= (s << 13) & 0xFFFFFFFF
        s ^= s >> 17
        s ^= (s << 5) & 0xFFFFFFFF
        self.s = s & 0xFFFFFFFF
        return self.s % n


# ----------------------------------------------------------------------------- preview


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _norm(a):
    m = _dot(a, a) ** 0.5 or 1.0
    return (a[0] / m, a[1] / m, a[2] / m)


def render(items, path, size=(1500, 940), az=-33.0, el=17.0, dist=15.5,
           target=(0.0, 1.45, 0.0), ss=2, title=""):
    """Flat-shaded painter's-algorithm preview with grid lines and a floor plane."""
    from PIL import Image, ImageDraw, ImageFont

    W, H = size[0] * ss, size[1] * ss
    azr, elr = az * 3.141592653589793 / 180.0, el * 3.141592653589793 / 180.0
    eye = (
        target[0] + dist * __import__("math").cos(elr) * __import__("math").sin(azr),
        target[1] + dist * __import__("math").sin(elr),
        target[2] + dist * __import__("math").cos(elr) * __import__("math").cos(azr),
    )
    fwd = _norm(_sub(target, eye))
    right = _norm(_cross(fwd, (0.0, 1.0, 0.0)))
    up = _cross(right, fwd)
    focal = 1.55 * W

    def project(p):
        v = _sub(p, eye)
        z = _dot(v, fwd)
        if z <= 0.05:
            return None
        return (W / 2 + focal * _dot(v, right) / z, H / 2 - focal * _dot(v, up) / z, z)

    img = Image.new("RGB", (W, H), (27, 30, 36))
    d = ImageDraw.Draw(img, "RGBA")

    # background wash
    for y in range(0, H, 4):
        t = y / H
        c = (int(27 + 16 * t), int(30 + 17 * t), int(36 + 20 * t))
        d.rectangle([0, y, W, y + 4], fill=c)

    # floor grid, 1 m cells over a 20 m square
    light = _norm((0.42, 0.86, 0.52))
    for i in range(-10, 11):
        for a, b in (((i, 0, -10), (i, 0, 10)), ((-10, 0, i), (10, 0, i))):
            pa, pb = project(a), project(b)
            if pa and pb:
                d.line([pa[:2], pb[:2]], fill=(120, 134, 150, 58), width=max(1, ss // 2))
    # floor fill under the kit
    fp = [project((-8, 0, -8)), project((8, 0, -8)), project((8, 0, 8)), project((-8, 0, 8))]
    if all(fp):
        d.polygon([p[:2] for p in fp], fill=(46, 51, 58, 190))

    faces = []
    for it in items:
        for f in it["faces"]:
            pts = f["p"]
            if len(pts) == 3:
                pts = list(pts) + [pts[2]]
            pr = [project(p) for p in pts]
            if any(p is None for p in pr):
                continue
            depth = sum(p[2] for p in pr) / len(pr)
            faces.append((depth, pr, f["n"], it.get("rgba", (232, 226, 213, 255)), it.get("grid", 0.25)))
    faces.sort(key=lambda x: -x[0])

    for depth, pr, n, base, grid in faces:
        sh = 0.60 + 0.40 * max(0.0, _dot(_norm(n), light))
        col = (int(base[0] * sh), int(base[1] * sh), int(base[2] * sh), 255)
        d.polygon([p[:2] for p in pr], fill=col)
        if grid:
            # in-plane grid lines every `grid` metres
            p0, p1, p2, p3 = [p[:2] for p in pr]
            e1 = ((pr[1][0] - pr[0][0]), (pr[1][1] - pr[0][1]))
            for t in (1, 2, 3):
                f01 = t / 4.0
                a = (p0[0] + (p1[0] - p0[0]) * f01, p0[1] + (p1[1] - p0[1]) * f01)
                b = (p3[0] + (p2[0] - p3[0]) * f01, p3[1] + (p2[1] - p3[1]) * f01)
                d.line([a, b], fill=(96, 118, 136, 92), width=max(1, ss // 2))
                c = (p0[0] + (p3[0] - p0[0]) * f01, p0[1] + (p3[1] - p0[1]) * f01)
                e = (p1[0] + (p2[0] - p1[0]) * f01, p1[1] + (p2[1] - p1[1]) * f01)
                d.line([c, e], fill=(96, 118, 136, 92), width=max(1, ss // 2))
        d.line([p[:2] for p in pr] + [pr[0][:2]], fill=(24, 27, 32, 140), width=max(1, ss // 2))

    if title:
        try:
            font = ImageFont.load_default(size=22 * ss)
        except TypeError:
            font = ImageFont.load_default()
        d.text((26 * ss, 22 * ss), title, fill=(214, 219, 226, 235), font=font)

    out = img.resize(size, Image.LANCZOS)
    out.save(path)
    return path
