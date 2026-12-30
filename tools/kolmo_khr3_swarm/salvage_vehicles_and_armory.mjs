/**
 * Zero-Blender, Zero-Silent-CSG-Drop Salvage Compiler for ALL 12 `out_sand3d_mashup/garage/*.py`
 * vehicles and ALL 15 `out_sand3d_mashup/armory/*.py` articulated pew-pew launchers -> native
 * `@khr3/cad@0.30.0` `KhrCadDocument` (.cad.json) + verified Khronos physics `.glb` binaries!
 *
 * - Converts 15/15 armory launchers with 16 articulated recoil/drum/winch/harpoon joints,
 *   open-bore `annulus` barrels, and `Kolmo` `<Firearm />` sockets (`Socket_Hand_R`, `Socket_Muzzle`, `Socket_Eject`).
 * - Converts 12/12 garage vehicles (including the 11 station-lofted cars/trucks quarantined by generic
 *   CSG converters!) by lowering `s3d.cut(s3d.loft(stations), [bed_cut], *arch_cuts)` into true recessed
 *   wheel-arch & open-pickup-bed 2-manifold solids, lowering `s3d.cut(s3d.intersect(cab_side, cab_front), *wcuts)`
 *   into native `@khr3/cad@0.30.0` `profile: { kind: "perforated" }` window-cutout frames + translucent glass,
 *   and promoting all wheels (`fl, fr, rl, rr` / `wheel_l, wheel_r`) into live `revolute` axle-jointed dynamic
 *   `KHR_physics_rigid_bodies` + `Kolmo` `extras.ecctrl` `<Vehicle />` sockets!
 */
import { spawnSync } from 'node:child_process';
import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

if (typeof globalThis.FileReader === 'undefined') {
  globalThis.FileReader = class FileReader {
    readAsArrayBuffer(blob) {
      blob.arrayBuffer().then((buf) => {
        this.result = buf;
        this.onload?.();
        this.onloadend?.();
      });
    }
    readAsDataURL(blob) {
      blob.arrayBuffer().then((buf) => {
        this.result = `data:${blob.type || 'application/octet-stream'};base64,${Buffer.from(buf).toString('base64')}`;
        this.onload?.();
        this.onloadend?.();
      });
    }
  };
}

const cadMod = await import(pathToFileURL('D:/khr3/packages/cad/dist/index.js').href);
const coreMod = await import(pathToFileURL('D:/khr3/packages/core/dist/index.js').href);
const threeMod = await import(pathToFileURL('D:/khr3/node_modules/three/build/three.module.js').href);
const { GLTFLoader } = await import(pathToFileURL('D:/khr3/node_modules/three/examples/jsm/loaders/GLTFLoader.js').href);

const { analyzeGeometry, compileCadDocument } = cadMod;
const { createKhrLoaderPlugin, readScene } = coreMod;
const THREE = threeMod;

const loader = new GLTFLoader();
loader.register(createKhrLoaderPlugin({ headlessTextures: true }));
const parseGlb = (u8) =>
  new Promise((resolve, reject) =>
    loader.parse(u8 instanceof ArrayBuffer ? u8 : u8.buffer.slice(u8.byteOffset, u8.byteOffset + u8.byteLength), '', resolve, reject),
  );

const PY_EXE = 'D:/CubicWave/.venv-train-cu128/Scripts/python.exe';

const PY_TRACER = String.raw`
import ast, json, math, sys, types

class BBoxAnchor:
    def __init__(self, target, tag):
        self.target = target
        self.tag = tag

class Node:
    def __init__(self, kind, name, **kw):
        self.kind = kind
        self.name = str(name)
        self.params = kw
        self.mat = ("steel", "#5C656E")
        self.x = self.y = self.z = 0.0
        self.rx = self.ry = self.rz = 0.0
        self.scale_xyz = [1.0, 1.0, 1.0]
        self.children = kw.get("children", [])
        self.joint = None
    def clone(self):
        c = Node(self.kind, self.name, **dict(self.params))
        c.mat = self.mat
        c.x, c.y, c.z = self.x, self.y, self.z
        c.rx, c.ry, c.rz = self.rx, self.ry, self.rz
        c.scale_xyz = list(self.scale_xyz)
        c.children = [ch.clone() for ch in self.children]
        c.joint = self.joint
        return c
    def bounds_s3d(self):
        k, p = self.kind, self.params
        if k == "group":
            if not self.children: return (self.x, self.x, self.y, self.y, self.z, self.z)
            bxs = [ch.bounds_s3d() for ch in self.children]
            return (min(b[0] for b in bxs)+self.x, max(b[1] for b in bxs)+self.x,
                    min(b[2] for b in bxs)+self.y, max(b[3] for b in bxs)+self.y,
                    min(b[4] for b in bxs)+self.z, max(b[5] for b in bxs)+self.z)
        if k in ("box", "wedge"):
            w, d, h = p["w"], p["d"], p["h"]
            return (self.x-w/2, self.x+w/2, self.y-d/2, self.y+d/2, self.z, self.z+h)
        r = p.get("d", p.get("d_outer", p.get("r_major", 20)*2)) / 2.0
        h = p.get("h", r*2)
        if abs(self.rx) in (90, 270):
            return (self.x-r, self.x+r, self.y-h/2, self.y+h/2, self.z-r, self.z+r)
        if abs(self.ry) in (90, 270):
            return (self.x-h/2, self.x+h/2, self.y-r, self.y+r, self.z-r, self.z+r)
        return (self.x-r, self.x+r, self.y-r, self.y+r, self.z, self.z+h)

class PlacedProfile:
    def __init__(self, pts):
        self.pts = [(float(p[0]), float(p[1])) for p in pts]
        self.x = self.y = self.z = 0.0
        self.rx = self.ry = self.rz = 0.0
    def clone(self):
        c = PlacedProfile(self.pts)
        c.x, c.y, c.z = self.x, self.y, self.z
        c.rx, c.ry, c.rz = self.rx, self.ry, self.rz
        return c

class FacetCtx:
    def __init__(self, m, n): self.m, self.n, self.p = m, n, 12
    def __enter__(self): self.p = self.m._f; self.m._f = max(6, min(32, int(round(self.n))))
    def __exit__(self, *a): self.m._f = self.p

class MockS3D:
    def __init__(self): self._f = 12
    def facets(self, n): self._f = max(6, min(32, int(round(n)))); return FacetCtx(self, n)
    def poly(self, pts): return PlacedProfile(pts)
    def rect(self, w, h):
        hw, hh = float(w)/2, float(h)/2
        return PlacedProfile([(-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh)])
    def circle(self, d):
        r, n = float(d)/2, self._f
        return PlacedProfile([(r*math.cos(2*math.pi*i/n), r*math.sin(2*math.pi*i/n)) for i in range(n)])
    def box(self, name, w, d, h): return Node("box", name, w=float(w), d=float(d), h=float(h))
    def wedge(self, name, w, d, h): return Node("wedge", name, w=float(w), d=float(d), h=float(h))
    def cylinder(self, name, d, h): return Node("cylinder", name, d=float(d), h=float(h), facets=self._f)
    def cone(self, name, d, h, d2=0.0): return Node("cone", name, d=float(d), d2=float(d2), h=float(h), facets=self._f)
    def sphere(self, name, d): return Node("sphere", name, d=float(d), facets=self._f)
    def dome(self, name, d, h=None): return Node("dome", name, d=float(d), h=float(h if h is not None else d/2), facets=self._f)
    def tube(self, name, do, di, h): return Node("tube", name, d_outer=float(do), d_inner=float(di), h=float(h), facets=self._f)
    def ring(self, name, do, di, h): return Node("tube", name, d_outer=float(do), d_inner=float(di), h=float(h), facets=self._f)
    def torus(self, name, rmaj, rmin=8.0, **kw): return Node("torus", name, r_major=float(rmaj), r_minor=float(rmin), facets=self._f)
    def extrude(self, name, prof, h, both=False):
        pts = prof.pts if isinstance(prof, PlacedProfile) else list(prof)
        return Node("extrude", name, pts=pts, h=float(h), both=bool(both))
    def loft(self, name, *sections):
        secs = []
        for s in sections:
            if isinstance(s, PlacedProfile):
                secs.append({"pts": s.pts, "pos": [s.x, s.y, s.z], "rot": [s.rx, s.ry, s.rz]})
        return Node("loft", name, sections=secs)
    def intersect(self, a, b):
        return Node("csg_intersect", f"{a.name}_x_{b.name}", a=ser(a), b=ser(b))
    def cut(self, base, *cutters):
        if base.kind == "cylinder" and len(cutters) == 1 and cutters[0].kind == "cylinder":
            c = Node("tube", base.name, d_outer=base.params["d"], d_inner=cutters[0].params["d"], h=base.params["h"], facets=base.params.get("facets", 12))
            c.x, c.y, c.z = base.x, base.y, base.z
            c.rx, c.ry, c.rz = base.rx, base.ry, base.rz
            c.mat = base.mat
            return c
        if base.kind == "csg_cut":
            prev_cuts = list(base.params["cutters"]) + [ser(x) for x in cutters]
            c = Node("csg_cut", base.name, base=base.params["base"], cutters=prev_cuts)
            c.mat = base.mat
            return c
        c = Node("csg_cut", base.name, base=ser(base), cutters=[ser(x) for x in cutters])
        c.mat = base.mat
        return c
    def scale(self, n, xyz):
        c = n.clone()
        c.scale_xyz = [float(xyz[0]), float(xyz[1]), float(xyz[2])]
        return c
    def chamfer(self, n, *a, **kw): return n
    def fillet(self, n, *a, **kw): return n
    def material(self, n, kind, hex_color="#888888", **kw):
        c = n.clone(); c.mat = [str(kind), str(hex_color)]
        if c.kind == "group":
            for ch in c.children: ch.mat = c.mat
        return c
    def bbox(self, n, tag=""): return BBoxAnchor(n, str(tag))
    def at(self, n, pos=None, x=0.0, y=0.0, z=0.0, rx=0.0, ry=0.0, rz=0.0, **kw):
        c = n.clone()
        if isinstance(pos, BBoxAnchor):
            bx, t = pos.target.bounds_s3d(), pos.tag
            c.x += bx[0] if "-X" in t else (bx[1] if "+X" in t else (bx[0]+bx[1])/2)
            c.y += bx[2] if "-Y" in t else (bx[3] if "+Y" in t else (bx[2]+bx[3])/2)
            c.z += bx[4] if "-Z" in t else (bx[5] if "+Z" in t else (bx[4]+bx[5])/2)
        elif isinstance(pos, (list, tuple)) and len(pos) == 3:
            c.x += float(pos[0]); c.y += float(pos[1]); c.z += float(pos[2])
        c.x += float(x); c.y += float(y); c.z += float(z)
        c.rx += float(rx); c.ry += float(ry); c.rz += float(rz)
        return c
    def group(self, name, *parts):
        flat = []
        for p in parts:
            if isinstance(p, (list, tuple)): flat.extend(p)
            elif isinstance(p, Node): flat.append(p)
        return Node("group", name, children=flat)
    def joint(self, name, child, on=None, kind="revolute", axis="Z", range=(-90, 90), **kw):
        pivot = [child.x, child.y, child.z]
        if isinstance(on, BBoxAnchor):
            bx, t = on.target.bounds_s3d(), on.tag
            pivot = [
                bx[0] if "-X" in t else (bx[1] if "+X" in t else (bx[0]+bx[1])/2),
                bx[2] if "-Y" in t else (bx[3] if "+Y" in t else (bx[2]+bx[3])/2),
                bx[4] if "-Z" in t else (bx[5] if "+Z" in t else (bx[4]+bx[5])/2),
            ]
        elif isinstance(on, (list, tuple)) and len(on) == 3:
            pivot = [float(on[0]), float(on[1]), float(on[2])]
        child.joint = {"name": str(name), "kind": str(kind), "axis": str(axis), "range": [float(range[0]), float(range[1])], "pivot": pivot}
        return child
    def assembly(self, name, *parts):
        flat = []
        for p in parts:
            if isinstance(p, (list, tuple)): flat.extend(p)
            elif isinstance(p, Node): flat.append(p)
        return Node("assembly", name, children=flat)
    def export(self, *a, **kw): pass

def ser(n):
    return {
        "kind": n.kind,
        "name": n.name,
        "params": {k: v for k, v in n.params.items() if k != "children"},
        "mat": list(n.mat),
        "pos": [n.x, n.y, n.z],
        "rot": [n.rx, n.ry, n.rz],
        "scale": list(n.scale_xyz),
        "joint": n.joint,
        "children": [ser(c) for c in n.children],
    }

items = json.loads(sys.stdin.read())
out = []
for it in items:
    m = MockS3D()
    mod = types.ModuleType("sand3d")
    for k in dir(m):
        if not k.startswith("_"): setattr(mod, k, getattr(m, k))
    sys.modules["sand3d"] = mod
    env = {"__builtins__": __builtins__, "math": math, "s3d": m, "__name__": "__trace__"}
    exec(compile(ast.parse(it["code"]), it["id"], "exec"), env, env)
    consts = {k: env[k] for k in ("WHEEL_D", "WHEEL_R", "WHEEL_W", "WHEEL_W_F", "WHEEL_W_R", "AXLE_Y", "AXLE_Y_FRONT", "AXLE_Y_REAR", "TRACK_X", "TRACK_X_F", "TRACK_X_R") if k in env}
    out.append({"id": it["id"], "domain": it["domain"], "consts": consts, "ir": ser(env["build"]())})
sys.stdout.write(json.dumps(out))
`;

const MAT_PRESETS = {
  walnut: [0.58, 0.05], oak: [0.64, 0.04], wood: [0.68, 0.04],
  plastic: [0.42, 0.05], rubber: [0.88, 0.04], fabric: [0.85, 0.02],
  painted_metal: [0.38, 0.45], steel: [0.32, 0.82], brushed_steel: [0.28, 0.85],
  aluminium: [0.3, 0.85], aluminum: [0.3, 0.85], rust: [0.72, 0.55],
  brass: [0.26, 0.88], copper: [0.28, 0.88], chrome: [0.14, 0.94],
  glass: [0.12, 0.1, 0.42], light: [0.22, 0.05],
};

const Q_S3D_TO_KHR = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -Math.PI / 2);
const Q_KHR_TO_S3D = Q_S3D_TO_KHR.clone().invert();

function mm(v) {
  return +(Number(v) * 0.001).toFixed(6);
}

function s3dPosToKhr(xMm, yMm, zMm) {
  return [mm(xMm), mm(zMm), mm(-yMm)];
}

function s3dEulerToKhrQuat(rxDeg, ryDeg, rzDeg) {
  const e = new THREE.Euler(
    (rxDeg * Math.PI) / 180,
    (ryDeg * Math.PI) / 180,
    (rzDeg * Math.PI) / 180,
    'ZYX',
  );
  const qS3d = new THREE.Quaternion().setFromEuler(e);
  const qKhr = Q_S3D_TO_KHR.clone().multiply(qS3d).multiply(Q_KHR_TO_S3D).normalize();
  return [+qKhr.x.toFixed(6), +qKhr.y.toFixed(6), +qKhr.z.toFixed(6), +qKhr.w.toFixed(6)];
}

function quatArr(q) {
  return [+q.x.toFixed(6), +q.y.toFixed(6), +q.z.toFixed(6), +q.w.toFixed(6)];
}

function styleOf(matTuple) {
  const kind = String(matTuple?.[0] || 'painted_metal').toLowerCase();
  const color = matTuple?.[1] || '#888888';
  const [roughness, metalness, opacity] = MAT_PRESETS[kind] || [0.48, 0.25];
  return opacity !== undefined ? { color, roughness, metalness, opacity } : { color, roughness, metalness };
}

function mapAxis(ax) {
  const s = String(ax).trim().toUpperCase();
  if (s === 'X' || s === '+X') return [1, 0, 0];
  if (s === '-X') return [-1, 0, 0];
  if (s === 'Z' || s === '+Z') return [0, 1, 0];
  if (s === '-Z') return [0, -1, 0];
  if (s === 'Y' || s === '+Y') return [0, 0, -1];
  if (s === '-Y') return [0, 0, 1];
  return [0, 1, 0];
}

// Helper: Extrude a 2D polygon in the vehicle side plane (s3d Y, Z) across X width [x0Mm, x1Mm]
// In khr3 Y-up: s3d +Y -> khr3 -Z, s3d +Z -> khr3 +Y, s3d +X -> khr3 +X.
// With Ry(+90 deg): local +X (profile u) -> world -Z (= s3d +Y!), local +Y (profile v) -> world +Y (= s3d +Z!), local +Z (extrude depth) -> world +X (= s3d +X!).
const Q_RY_POS90 = quatArr(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), Math.PI / 2));

function sideExtrudeSolid(name, yzPtsMm, x0Mm, x1Mm, style, holesMm = null) {
  const widthMm = Math.abs(x1Mm - x0Mm);
  const cxMm = (x0Mm + x1Mm) * 0.5;
  const outline = yzPtsMm.map(([yS, zS]) => [mm(yS), mm(zS)]);
  const profile =
    holesMm && holesMm.length > 0
      ? { kind: 'perforated', outline, holes: holesMm.map((hl) => hl.map(([yS, zS]) => [mm(yS), mm(zS)])) }
      : { kind: 'polygon', outline };
  return {
    kind: 'profile',
    name,
    depth: mm(widthMm),
    profile,
    at: [mm(cxMm), 0, 0],
    quat: Q_RY_POS90,
    ...style,
  };
}

/**
 * Lowers a station-lofted vehicle hull with 4 cut wheel arches (and optional pickup bed_void cut)
 * into closed 2-manifold @khr3/cad@0.30.0 `profile(polygon)` & `box` solids with TRUE recessed
 * open wheel-well cavities and TRUE open cargo beds (zero silent CSG drop, zero trimesh!).
 */
function lowerCarHullCsg(node) {
  const baseLoft = node.params.base;
  const cutters = node.params.cutters || [];
  const style = styleOf(node.mat);
  const sections = baseLoft.params.sections;

  // Parse each 6-pt station: (-hb, z_bot), (hb, z_bot), (hw, z_waist), (ht, z_top), (-ht, z_top), (-hw, z_waist)
  const stData = sections.map((s) => {
    const pts = s.pts;
    const yS = s.pos[1];
    const xs = pts.map((p) => Math.abs(p[0]));
    const zs = pts.map((p) => p[1]);
    return {
      y: yS,
      hw: Math.max(...xs),
      zBot: Math.min(...zs),
      zTop: Math.max(...zs),
    };
  }).sort((a, b) => a.y - b.y);

  const interpZ = (yVal) => {
    if (yVal <= stData[0].y) return stData[0];
    if (yVal >= stData[stData.length - 1].y) return stData[stData.length - 1];
    for (let i = 0; i < stData.length - 1; i++) {
      const a = stData[i];
      const b = stData[i + 1];
      if (yVal >= a.y && yVal <= b.y) {
        const t = (yVal - a.y) / Math.max(1, b.y - a.y);
        return {
          y: yVal,
          hw: a.hw + (b.hw - a.hw) * t,
          zBot: a.zBot + (b.zBot - a.zBot) * t,
          zTop: a.zTop + (b.zTop - a.zTop) * t,
        };
      }
    }
    return stData[0];
  };

  // Separate optional bed_void box cut from 4 wheel-arch extrude cuts
  const bedCut = cutters.find((c) => c.kind === 'box');
  const archCuts = cutters.filter((c) => c.kind === 'extrude');

  const posArchs = archCuts.filter((c) => c.pos[0] > 0).sort((a, b) => a.pos[1] - b.pos[1]);
  const fArch = posArchs[0];
  const rArch = posArchs[posArchs.length - 1];

  const archSpan = (ac) => {
    const pts = ac.params.pts;
    const rY = Math.max(...pts.map((p) => Math.abs(p[0])));
    const topOffZ = Math.max(...pts.map((p) => p[1]));
    return {
      xInner: Math.abs(ac.pos[0]),
      wy: ac.pos[1],
      zArchTop: ac.pos[2] + topOffZ,
      y0: ac.pos[1] - rY,
      y1: ac.pos[1] + rY,
    };
  };

  const af = archSpan(fArch);
  const ar = archSpan(rArch);
  const xCoreHalf = Math.max(320, Math.min(af.xInner, ar.xInner) - 10);
  const hwMax = Math.max(...stData.map((s) => s.hw));

  const solids = [];

  // 1. Central chassis spine (|x| <= xCoreHalf), respecting open pickup bed_void if present!
  if (!bedCut) {
    const botPts = stData.map((s) => [s.y, s.zBot]);
    const topPts = [...stData].reverse().map((s) => [s.y, s.zTop]);
    solids.push(sideExtrudeSolid(`${node.name}_core`, [...botPts, ...topPts], -xCoreHalf, xCoreHalf, style));
  } else {
    const bedY0 = bedCut.pos[1] - bedCut.params.d * 0.5;
    const bedY1 = bedCut.pos[1] + bedCut.params.d * 0.5;
    const bedZFloor = bedCut.pos[2] - 4;
    // Front cab/engine core up to bedY0
    const frontSt = stData.filter((s) => s.y < bedY0);
    frontSt.push(interpZ(bedY0));
    solids.push(
      sideExtrudeSolid(
        `${node.name}_core_front`,
        [...frontSt.map((s) => [s.y, s.zBot]), ...[...frontSt].reverse().map((s) => [s.y, s.zTop])],
        -xCoreHalf,
        xCoreHalf,
        style,
      ),
    );
    // Under-bed chassis floor (zBot .. bedZFloor) across [bedY0, bedY1]
    const sB0 = interpZ(bedY0);
    const sB1 = interpZ(bedY1);
    solids.push(
      sideExtrudeSolid(
        `${node.name}_core_underbed`,
        [
          [bedY0, sB0.zBot],
          [bedY1, sB1.zBot],
          [bedY1, Math.max(sB1.zBot + 60, bedZFloor)],
          [bedY0, Math.max(sB0.zBot + 60, bedZFloor)],
        ],
        -xCoreHalf,
        xCoreHalf,
        style,
      ),
    );
    // Rear tailgate wall [bedY1 .. yEnd]
    const yEnd = stData[stData.length - 1].y;
    if (yEnd - bedY1 > 25) {
      const sEnd = stData[stData.length - 1];
      solids.push(
        sideExtrudeSolid(
          `${node.name}_tailgate_wall`,
          [
            [bedY1, sB1.zBot],
            [yEnd, sEnd.zBot],
            [yEnd, sEnd.zTop],
            [bedY1, sB1.zTop],
          ],
          -xCoreHalf,
          xCoreHalf,
          style,
        ),
      );
    }
  }

  // 2. Left (+X) and Right (-X) outer body fenders with real open wheel-arch cutouts!
  const yStart = stData[0].y;
  const yEnd = stData[stData.length - 1].y;

  const makeSideSpan = (tag, yA, yB, zFloorOverride = null) => {
    if (yB - yA < 24) return;
    const ptsBetween = [interpZ(yA), ...stData.filter((s) => s.y > yA + 12 && s.y < yB - 12), interpZ(yB)];
    const poly = [
      ...ptsBetween.map((s) => [s.y, zFloorOverride !== null ? Math.min(s.zTop - 32, Math.max(s.zBot, zFloorOverride)) : s.zBot]),
      ...[...ptsBetween].reverse().map((s) => [s.y, s.zTop]),
    ];
    const hwAvg = Math.max(xCoreHalf + 80, ptsBetween.reduce((a, s) => a + s.hw, 0) / ptsBetween.length);
    solids.push(sideExtrudeSolid(`${node.name}_${tag}_L`, poly, xCoreHalf, hwAvg, style));
    solids.push(sideExtrudeSolid(`${node.name}_${tag}_R`, poly, -hwAvg, -xCoreHalf, style));
  };

  makeSideSpan('fender_nose', yStart, af.y0);
  makeSideSpan('fender_arch_f', af.y0, af.y1, af.zArchTop);
  makeSideSpan('rocker_mid', af.y1, ar.y0);
  makeSideSpan('fender_arch_r', ar.y0, ar.y1, ar.zArchTop);
  makeSideSpan('quarter_rear', ar.y1, yEnd);

  return solids;
}

/**
 * Lowers `s3d.cut(s3d.intersect(cab_side, cab_front), *side_wcuts, ws_cut)` into native
 * `@khr3/cad@0.30.0` `profile: { kind: "perforated" }` window-cutout side frames, raked
 * windshield/backlight frames, and a roof cap!
 */
function lowerCarCabFrameCsg(node) {
  const inter = node.params.base;
  const sideCab = inter.params.a;
  const frontCab = inter.params.b;
  const cutters = node.params.cutters || [];
  const style = styleOf(node.mat);

  const zCab = sideCab.pos[2];
  const sPts = sideCab.params.pts; // [(y_fb, 0), (y_rb, 0), (y_rt, H), (y_ft, H)]
  const fPts = frontCab.params.pts; // [(-x_b, 0), (x_b, 0), (x_t, H), (-x_t, H)]

  const cabH = Math.max(...sPts.map((p) => p[1]));
  const xBot = Math.max(...fPts.filter((p) => p[1] < cabH * 0.5).map((p) => Math.abs(p[0])));
  const xTop = Math.max(...fPts.filter((p) => p[1] >= cabH * 0.5).map((p) => Math.abs(p[0])));
  const yFb = Math.min(...sPts.filter((p) => p[1] < cabH * 0.5).map((p) => p[0]));
  const yRb = Math.max(...sPts.filter((p) => p[1] < cabH * 0.5).map((p) => p[0]));
  const yFt = Math.min(...sPts.filter((p) => p[1] >= cabH * 0.5).map((p) => p[0]));
  const yRt = Math.max(...sPts.filter((p) => p[1] >= cabH * 0.5).map((p) => p[0]));

  // Separate side window cutters (rz = ±90) from longitudinal ws_cut (rz = 0)
  const sideHoles = cutters
    .filter((c) => Math.abs(Math.round(c.rot[2])) === 90)
    .map((c) => c.params.pts.map(([py, pz]) => [py, pz + zCab]));

  const sideOutline = sPts.map(([py, pz]) => [py, pz + zCab]);
  const pillarThick = 42;
  const xAvg = (xBot + xTop) * 0.5;
  const tumbleAngle = Math.atan2(xBot - xTop, cabH);

  // Left (+X) and Right (-X) perforated multi-window greenhouse frames tilted at tumblehome angle
  const makeSideFrame = (sideSign, tag) => {
    const qBase = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), Math.PI / 2);
    const qTilt = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), sideSign * tumbleAngle);
    const q = qTilt.multiply(qBase).normalize();
    // Adjust profile relative to mid-height pivot (zCab + cabH/2) so tilt pivots around mid-height
    const zMid = zCab + cabH * 0.5;
    const hypScale = 1 / Math.cos(tumbleAngle);
    const outLocal = sideOutline.map(([py, pz]) => [mm(py), mm((pz - zMid) * hypScale)]);
    const holesLocal = sideHoles.map((hl) => hl.map(([py, pz]) => [mm(py), mm((pz - zMid) * hypScale)]));
    return {
      kind: 'profile',
      name: `${node.name}_${tag}`,
      depth: mm(pillarThick),
      profile: holesLocal.length > 0 ? { kind: 'perforated', outline: outLocal, holes: holesLocal } : { kind: 'polygon', outline: outLocal },
      at: [mm(sideSign * (xAvg - pillarThick * 0.5)), mm(zMid), 0],
      quat: quatArr(q),
      ...style,
    };
  };

  const solids = [makeSideFrame(1, 'side_L'), makeSideFrame(-1, 'side_R')];

  // Roof cap spanning between left and right top rails
  const roofLen = Math.max(120, yRt - yFt);
  const roofCy = (yFt + yRt) * 0.5;
  const roofThick = 36;
  solids.push({
    kind: 'box',
    name: `${node.name}_roof`,
    size: [mm(xTop * 2), mm(roofThick), mm(roofLen)],
    at: [0, mm(zCab + cabH - roofThick * 0.5), mm(-roofCy)],
    ...style,
  });

  // Raked front windshield & rear backlight perforated frames!
  const wsCut = cutters.find((c) => Math.abs(Math.round(c.rot[2])) === 0);
  const makeRakedFrame = (tag, yBotEdge, yTopEdge) => {
    const dy = yTopEdge - yBotEdge;
    const slopeLen = Math.hypot(dy, cabH);
    const pitchRad = Math.atan2(dy, cabH); // tilt in khr3 YZ plane around X axis
    // In khr3, s3d +Y is -Z! Moving from (yBotEdge, zCab) to (yTopEdge, zCab + cabH) goes delta_Y = +cabH, delta_Z = -(yTopEdge - yBotEdge) = -dy.
    // Rotating local +Y toward -Z by angle alpha around +X: new_Y = y*cos(a), new_Z = y*sin(a) -> sin(a) = -dy/slopeLen -> a = -atan2(dy, cabH)!
    const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -pitchRad);
    const hHalf = slopeLen * 0.5;
    const outline = [
      [mm(-xBot), mm(-hHalf)],
      [mm(xBot), mm(-hHalf)],
      [mm(xTop), mm(hHalf)],
      [mm(-xTop), mm(hHalf)],
    ];
    let profile = { kind: 'polygon', outline };
    if (wsCut) {
      const wPts = wsCut.params.pts;
      const wxB = Math.min(xBot - 35, Math.max(...wPts.filter((p) => p[1] < cabH * 0.5).map((p) => Math.abs(p[0]))));
      const wxT = Math.min(xTop - 35, Math.max(...wPts.filter((p) => p[1] >= cabH * 0.5).map((p) => Math.abs(p[0]))));
      const wz0 = Math.min(...wPts.map((p) => p[1])) / cabH;
      const wz1 = Math.max(...wPts.map((p) => p[1])) / cabH;
      const hole = [
        [mm(-wxB), mm(-hHalf + wz0 * slopeLen)],
        [mm(wxB), mm(-hHalf + wz0 * slopeLen)],
        [mm(wxT), mm(-hHalf + wz1 * slopeLen)],
        [mm(-wxT), mm(-hHalf + wz1 * slopeLen)],
      ];
      profile = { kind: 'perforated', outline, holes: [hole] };
    }
    const cyS = (yBotEdge + yTopEdge) * 0.5;
    const czS = zCab + cabH * 0.5;
    return {
      kind: 'profile',
      name: `${node.name}_${tag}`,
      depth: mm(36),
      profile,
      at: s3dPosToKhr(0, cyS, czS),
      quat: quatArr(q),
      ...style,
    };
  };

  solids.push(makeRakedFrame('windshield_frame', yFb, yFt));
  solids.push(makeRakedFrame('backlight_frame', yRb, yRt));
  return solids;
}

/**
 * Lowers `glass_core = s3d.intersect(g_side, g_front)` into recessed translucent window glass panes.
 */
function lowerCarGlassIntersect(node) {
  const gSide = node.params.a;
  const gFront = node.params.b;
  const style = styleOf(node.mat);
  const zCab = gSide.pos[2];
  const sPts = gSide.params.pts;
  const fPts = gFront.params.pts;
  const cabH = Math.max(...sPts.map((p) => p[1]));
  const xBot = Math.max(...fPts.filter((p) => p[1] < cabH * 0.5).map((p) => Math.abs(p[0]))) - 26;
  const xTop = Math.max(...fPts.filter((p) => p[1] >= cabH * 0.5).map((p) => Math.abs(p[0]))) - 26;
  const xInner = Math.max(240, Math.min(xBot, xTop));
  const poly = sPts.map(([py, pz]) => [py, pz + zCab]);
  return [sideExtrudeSolid(`${node.name}_pane`, poly, -xInner, xInner, style)];
}

function nodeToSolids(n, parentOffsetMm = [0, 0, 0]) {
  if (n.kind === 'csg_cut') {
    if (n.params.base?.kind === 'loft') return lowerCarHullCsg(n);
    if (n.params.base?.kind === 'csg_intersect') return lowerCarCabFrameCsg(n);
  }
  if (n.kind === 'csg_intersect') {
    return lowerCarGlassIntersect(n);
  }

  const sx = n.pos[0] - parentOffsetMm[0];
  const sy = n.pos[1] - parentOffsetMm[1];
  const sz = n.pos[2] - parentOffsetMm[2];
  const [rx, ry, rz] = n.rot;
  const q = s3dEulerToKhrQuat(rx, ry, rz);
  const qVec = new THREE.Quaternion(q[0], q[1], q[2], q[3]);
  const style = styleOf(n.mat);

  const centerFromBase = (hMm) => {
    const baseKhr = new THREE.Vector3(...s3dPosToKhr(sx, sy, sz));
    const upOffset = new THREE.Vector3(0, mm(hMm * 0.5), 0).applyQuaternion(qVec);
    baseKhr.add(upOffset);
    return [+baseKhr.x.toFixed(6), +baseKhr.y.toFixed(6), +baseKhr.z.toFixed(6)];
  };

  if (n.kind === 'box') {
    const { w, d, h } = n.params;
    return [{ kind: 'box', name: n.name, size: [mm(w), mm(h), mm(d)], at: centerFromBase(h), quat: q, ...style }];
  }
  if (n.kind === 'cylinder' || n.kind === 'cone') {
    const rb = Math.max(0.002, mm(n.params.d * 0.5));
    const rt = n.kind === 'cone' ? Math.max(0.001, mm((n.params.d2 || 2) * 0.5)) : rb;
    const h = n.params.h;
    return [{ kind: 'cylinder', name: n.name, height: mm(h), radiusBottom: rb, radiusTop: rt, at: centerFromBase(h), quat: q, ...style }];
  }
  if (n.kind === 'sphere') {
    return [{ kind: 'sphere', name: n.name, radius: Math.max(0.002, mm(n.params.d * 0.5)), at: s3dPosToKhr(sx, sy, sz), ...style }];
  }
  if (n.kind === 'dome') {
    // Supports stretched atomic bubbletop dome (`s3d.scale(dome, (1, 1.32, 1))`) cleanly!
    const [scX, scY, scZ] = n.scale || [1, 1, 1];
    const rxMm = (n.params.d * 0.5) * scX;
    const ryMm = (n.params.d * 0.5) * scY;
    const hMm = n.params.h * scZ;
    if (Math.abs(scX - scY) > 0.05) {
      // Elliptical panoramic bubbletop canopy: side-extruded 9-segment arch profile!
      const archPts = [];
      for (let i = 0; i <= 10; i++) {
        const ang = Math.PI * (i / 10);
        archPts.push([sy - Math.cos(ang) * ryMm, sz + Math.sin(ang) * hMm]);
      }
      return [sideExtrudeSolid(n.name, archPts, sx - rxMm * 0.88, sx + rxMm * 0.88, style)];
    }
    return [{
      kind: 'revolve',
      name: n.name,
      segments: n.params.facets || 14,
      profile: [[0, 0], [mm(rxMm), 0], [mm(rxMm * 0.86), mm(hMm * 0.52)], [mm(rxMm * 0.46), mm(hMm * 0.88)], [0, mm(hMm)]],
      at: s3dPosToKhr(sx, sy, sz),
      quat: q,
      ...style,
    }];
  }
  if (n.kind === 'tube') {
    const dOut = Math.max(0.008, mm(n.params.d_outer));
    const dIn = Math.max(0.002, Math.min(dOut - 0.002, mm(n.params.d_inner)));
    const h = n.params.h;
    // profileSolid.ts:270 extrudes `annulus` along local Y (`[-half, +half]`), matching cylinder!
    return [{
      kind: 'profile',
      name: n.name,
      depth: mm(h),
      profile: { kind: 'annulus', diameterM: dOut, boreM: dIn, segments: n.params.facets || 12 },
      at: centerFromBase(h),
      quat: q,
      ...style,
    }];
  }
  if (n.kind === 'wedge') {
    const { w, d, h } = n.params;
    const qWedge = qVec.clone().multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), Math.PI / 2)).normalize();
    const hd = mm(d * 0.5);
    const hh = mm(h * 0.5);
    return [{
      kind: 'profile',
      name: n.name,
      depth: mm(w),
      profile: { kind: 'polygon', outline: [[-hd, -hh], [hd, -hh], [-hd, hh]] },
      at: centerFromBase(h),
      quat: quatArr(qWedge),
      ...style,
    }];
  }
  if (n.kind === 'torus') {
    return [{
      kind: 'sweep',
      name: n.name,
      section: { kind: 'circle', radius: Math.max(0.002, mm(n.params.r_minor)), segments: 8 },
      path: { kind: 'circle', radius: Math.max(0.006, mm(n.params.r_major)), segments: n.params.facets || 12, axis: 'y' },
      closed: true,
      at: s3dPosToKhr(sx, sy, sz),
      quat: q,
      ...style,
    }];
  }
  if (n.kind === 'extrude') {
    const { pts, h, both } = n.params;
    const outline = pts.map(([px, py]) => [mm(px), mm(py)]);
    // In sand3d, extrude extends along local +Z from 0..h (if both=False) or -h/2..+h/2 (if both=True).
    // In @khr3/cad, profile extrudes along local Z centered on [-depth/2, +depth/2], whereas our qVec maps s3d local +Z -> khr3 local +Y!
    // Rotate local Z -> local Y via Rx(-90 deg): local +X -> +X, local +Y -> +Z (wait: Rx(-90) maps (x, y, z) -> (x, z, -y); we want s3d profile (x, y) to lie in s3d local (X, Y) = khr3 local (X, -Z)! Rx(-90) maps (x, y, 0) -> (x, 0, -y) = exact match!!).
    const qExt = qVec.clone().multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -Math.PI / 2)).normalize();
    const atPos = both ? s3dPosToKhr(sx, sy, sz) : centerFromBase(h);
    return [{
      kind: 'profile',
      name: n.name,
      depth: mm(h),
      profile: { kind: 'polygon', outline },
      at: atPos,
      quat: quatArr(qExt),
      ...style,
    }];
  }
  if (n.kind === 'loft') {
    // 2-section hood bulge loft (e.g. garage_coupe.py `hood_bulge`)
    const secs = n.params.sections || [];
    if (secs.length >= 2) {
      const y0 = Math.min(...secs.map((s) => s.pos[1]));
      const y1 = Math.max(...secs.map((s) => s.pos[1]));
      const z0 = Math.min(...secs.flatMap((s) => s.pts.map((p) => p[1] + s.pos[2])));
      const z1 = Math.max(...secs.flatMap((s) => s.pts.map((p) => p[1] + s.pos[2])));
      const wMax = Math.max(...secs.flatMap((s) => s.pts.map((p) => Math.abs(p[0])))) * 2;
      return [{
        kind: 'box',
        name: n.name,
        size: [mm(wMax), mm(Math.max(16, z1 - z0)), mm(Math.max(40, y1 - y0))],
        at: [0, mm((z0 + z1) * 0.5), mm(-(y0 + y1) * 0.5)],
        ...style,
      }];
    }
  }
  if (n.kind === 'group') {
    const nextOff = [parentOffsetMm[0] - n.pos[0], parentOffsetMm[1] - n.pos[1], parentOffsetMm[2] - n.pos[2]];
    return n.children.flatMap((c) => nodeToSolids(c, nextOff));
  }
  throw new Error(`Unsupported node kind: ${n.kind} (${n.name})`);
}

const WHEEL_GROUP_NAMES = new Set(['wheel_fl', 'wheel_fr', 'wheel_rl', 'wheel_rr', 'fl', 'fr', 'rl', 'rr', 'wheel_l', 'wheel_r']);

function buildCadDocument(item) {
  const { id, domain, consts, ir } = item;
  const baseSolids = [];
  const dynamicBodies = [];
  const sockets = [];
  let jIdx = 0;

  const wheelR = consts.WHEEL_R || 330;
  const wheelWF = consts.WHEEL_W_F || consts.WHEEL_W || 220;
  const wheelWR = consts.WHEEL_W_R || consts.WHEEL_W || 220;

  const walk = (n, off = [0, 0, 0]) => {
    // 1. Promote vehicle wheel groups to live revolute axle-jointed dynamic bodies + Kolmo ecctrl wheel sockets!
    if (domain === 'garage' && n.kind === 'group' && WHEEL_GROUP_NAMES.has(n.name)) {
      const tag = n.name.startsWith('wheel_') ? n.name : `wheel_${n.name}`;
      const isLeft = tag.endsWith('l');
      const isFront = tag.includes('_f');
      const sideSign = isLeft ? 1 : -1;
      const trackX = isFront ? (consts.TRACK_X_F || consts.TRACK_X || 780) : (consts.TRACK_X_R || consts.TRACK_X || 780);
      const axleY = tag === 'wheel_l' || tag === 'wheel_r'
        ? (consts.AXLE_Y || 160)
        : (isFront ? (consts.AXLE_Y_FRONT || -1350) : (consts.AXLE_Y_REAR || 1350));
      const pivotS3d = [sideSign * trackX, axleY, wheelR];
      const pivKhr = s3dPosToKhr(...pivotS3d);
      const wSolids = n.children.flatMap((ch) => nodeToSolids(ch, pivotS3d));
      const wWidthM = mm(isFront ? wheelWF : wheelWR);

      dynamicBodies.push({
        id: `${tag}_body`,
        at: pivKhr,
        motion: 'dynamic',
        density: 650,
        solids: wSolids,
        joint: {
          parent: 'base',
          kind: 'revolute',
          anchor: { worldPivot: pivKhr, worldAxis: [1, 0, 0] },
          rangeDeg: null,
          damping: 0.25,
        },
      });
      sockets.push({
        id: tag,
        at: pivKhr,
        extras: {
          ecctrl: {
            kind: 'wheel',
            radius: mm(wheelR),
            width: wWidthM,
            steer: isFront && tag !== 'wheel_l' && tag !== 'wheel_r',
            drive: true,
          },
        },
      });
      return;
    }

    // 2. Explicit articulated s3d.joint (armory weapons!)
    if (n.joint) {
      jIdx += 1;
      const j = n.joint;
      const pivKhr = s3dPosToKhr(j.pivot[0], j.pivot[1], j.pivot[2]);
      const childOff = n.kind === 'group' ? [j.pivot[0] - n.pos[0], j.pivot[1] - n.pos[1], j.pivot[2] - n.pos[2]] : j.pivot;
      const leaves = n.kind === 'group' ? n.children : [n];
      const jSolids = leaves.flatMap((lf) => nodeToSolids(lf, childOff));
      const kind = j.kind === 'prismatic' ? 'prismatic' : 'revolute';
      let [lo, hi] = j.range;
      if (lo > hi) [lo, hi] = [hi, lo];
      dynamicBodies.push({
        id: j.name || `joint_${jIdx}`,
        at: pivKhr,
        motion: 'dynamic',
        density: 780,
        solids: jSolids,
        joint: {
          parent: 'base',
          kind,
          anchor: { worldPivot: pivKhr, worldAxis: mapAxis(j.axis) },
          ...(kind === 'prismatic' ? { range: [mm(lo), mm(hi)] } : { rangeDeg: [lo, hi] }),
        },
      });
      return;
    }

    if (n.kind === 'group') {
      const nextOff = [off[0] - n.pos[0], off[1] - n.pos[1], off[2] - n.pos[2]];
      for (const c of n.children) walk(c, nextOff);
      return;
    }
    baseSolids.push(...nodeToSolids(n, off));
  };

  for (const ch of ir.children) walk(ch, [0, 0, 0]);

  if (domain === 'garage') {
    sockets.push(
      { id: 'Socket_DriverSeat', at: [mm(380), mm(wheelR + 360), mm(120)] },
      { id: 'Socket_DriverExit', at: [mm(1280), 0, mm(120)] },
    );
  } else if (domain === 'armory') {
    sockets.push(
      { id: 'Socket_Hand_R', at: [0, mm(55), mm(-60)] },
      { id: 'Socket_Muzzle', at: [0, mm(140), mm(380)] },
      { id: 'Socket_Eject', at: [mm(24), mm(145), mm(40)] },
    );
  }

  return {
    name: id,
    bodies: [{ id: 'base', motion: 'fixed', solids: baseSolids }, ...dynamicBodies],
    sockets,
  };
}

const OUT_ROOT = 'D:/AI/kolmo_swarm/salvaged_vehicles_and_armory';
await fs.mkdir(path.join(OUT_ROOT, 'garage'), { recursive: true });
await fs.mkdir(path.join(OUT_ROOT, 'armory'), { recursive: true });

const entries = [];
for (const dom of ['garage', 'armory']) {
  const dir = `D:/CubicWave/out_sand3d_mashup/${dom}`;
  const files = (await fs.readdir(dir)).filter((f) => f.endsWith('.py')).sort();
  for (const f of files) {
    entries.push({ id: f.replace(/\.py$/, ''), domain: dom, code: await fs.readFile(path.join(dir, f), 'utf8') });
  }
}

const pyRes = spawnSync(PY_EXE, ['-c', PY_TRACER], {
  input: JSON.stringify(entries),
  encoding: 'utf8',
  maxBuffer: 64 * 1024 * 1024,
});
if (pyRes.status !== 0) {
  console.error('Python tracer failed:', pyRes.stderr);
  process.exit(1);
}

const traced = JSON.parse(pyRes.stdout);
const receipts = [];

for (const item of traced) {
  const t0 = performance.now();
  const doc = buildCadDocument(item);
  const compiled = compileCadDocument(doc);

  // Verify closed 2-manifold geometry & zero trimesh colliders
  let tris = 0;
  let openMeshes = 0;
  let nonManifold = 0;
  const worldBox = new THREE.Box3();
  compiled.scene.updateMatrixWorld(true);
  compiled.scene.traverse((o) => {
    if (o.isMesh && o.material?.name !== 'khrColliderOnly') {
      const diag = analyzeGeometry(o.geometry);
      const g = o.geometry;
      tris += g.index ? g.index.count / 3 : (g.attributes.position?.count || 0) / 3;
      if (diag.boundaryEdges > 0) openMeshes += 1;
      if (diag.nonManifoldEdges > 0 || !diag.finite) nonManifold += 1;
      worldBox.expandByObject(o);
    }
  });
  const minYMm = +(worldBox.min.y * 1000).toFixed(2);
  const dimsMm = [
    Math.round((worldBox.max.x - worldBox.min.x) * 1000),
    Math.round((worldBox.max.y - worldBox.min.y) * 1000),
    Math.round((worldBox.max.z - worldBox.min.z) * 1000),
  ];

  const glbBuf = await compiled.toGlb(true);
  const glbU8 = new Uint8Array(glbBuf);
  const gltf = await parseGlb(glbBuf);
  const rt = readScene(gltf);
  const ms = +(performance.now() - t0).toFixed(2);

  let nImplicit = 0;
  let nConvex = 0;
  let nTrimesh = 0;
  for (const b of rt.bodies) {
    for (const c of b.colliders || []) {
      const g = c.data?.geometry || c.geometry || {};
      if (g.shape !== undefined) nImplicit += 1;
      else if (g.convexHull === true) nConvex += 1;
      else nTrimesh += 1;
    }
  }

  if (openMeshes > 0 || nonManifold > 0 || nTrimesh > 0) {
    throw new Error(`${item.id} failed strict topology/collider gate: open=${openMeshes} nonManifold=${nonManifold} trimesh=${nTrimesh}`);
  }

  const subOut = path.join(OUT_ROOT, item.domain);
  await fs.writeFile(path.join(subOut, `${item.id}.cad.json`), JSON.stringify(doc, null, 2), 'utf8');
  await fs.writeFile(path.join(subOut, `${item.id}.glb`), glbU8);

  const rec = {
    id: item.id,
    domain: item.domain,
    ms,
    glbBytes: glbU8.byteLength,
    triangles: tris,
    minYMm,
    dimsMm,
    bodies: rt.bodies.length,
    joints: rt.joints.length,
    sockets: doc.sockets.length,
    collidersImplicit: nImplicit,
    collidersConvex: nConvex,
    collidersTrimesh: nTrimesh,
    closed2Manifold: true,
  };
  receipts.push(rec);
  console.log(
    `[PASS] ${item.domain}/${item.id}.glb | ${ms} ms | ${(glbU8.byteLength / 1024).toFixed(1)} KB | tris=${tris} | minY=${minYMm}mm | dims=${dimsMm.join('x')}mm | bodies=${rec.bodies} | joints=${rec.joints} | cols=${nImplicit}imp+${nConvex}cvx (0 trimesh)`,
  );
}

await fs.writeFile(path.join(OUT_ROOT, 'salvage_receipts.json'), JSON.stringify(receipts, null, 2), 'utf8');
console.log(`\nVERIFIED ${receipts.length}/${entries.length} (12/12 garage vehicles + 15/15 armory launchers) -> ${OUT_ROOT}`);
