/**
 * @fileoverview Kolmogorov Polyglot Recipe Layer (`kolmo/v1`) & 6-Domain Headless `@khr3/cad@0.30.0` Prototype.
 *
 * Supports three 1:1 equivalent authoring surfaces — YAML shorthand, JSON shorthand (ready for
 * `llama.cpp` + `llguidance` JSON-Schema constrained decoding), and a ~20-line Python/JS fluent builder
 * (`K3`) — lowering deterministically into `@khr3/cad@0.30.0` `KhrCadDocument` (`mm` integer authoring ->
 * SI `m` at the glTF boundary, `KHR_implicit_shapes` including `TaperedCylinder` & `TaperedCapsule`,
 * and `KHR_physics_rigid_bodies` joints, drives, 2-stage latches, and breakaways).
 *
 * Run standalone:
 *   node D:\AI\kolmo_swarm\polyglot_khr3_proto.mjs
 */
import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

import * as THREE from "file:///D:/khr3/node_modules/three/build/three.module.js";
import { GLTFLoader } from "file:///D:/khr3/node_modules/three/examples/jsm/loaders/GLTFLoader.js";
import {
  analyzeGeometry,
  compileCadDocument,
} from "file:///D:/khr3/packages/cad/dist/index.js";
import {
  createKhrLoaderPlugin,
  exportKhrGlb,
  extractColliderBuffers,
} from "file:///D:/khr3/packages/core/dist/index.js";

// Headless Node FileReader shim required by Three.js GLTFExporter binary mode
globalThis.FileReader ??= class HeadlessFileReader extends EventTarget {
  result = null;
  onloadend = null;
  readAsArrayBuffer(blob) {
    blob.arrayBuffer().then((buf) => {
      this.result = buf;
      this.onloadend?.({ target: this });
      this.dispatchEvent(new Event("loadend"));
    });
  }
};

const __dirname = path.dirname(fileURLToPath(import.meta.url));
export const PROTO_GLB_DIR = path.join(__dirname, "proto_glbs");

// ============================================================================
// 1. Headless `@khr3/core@0.30.0` `loadKhrGlb` Round-Trip Loader
// ============================================================================

const SHARED_KHR_LOADER = new GLTFLoader();
SHARED_KHR_LOADER.register(createKhrLoaderPlugin({ headlessTextures: true }));

/**
 * Loads a binary `.glb` buffer in pure headless Node using `@khr3/core@0.30.0`
 * `createKhrLoaderPlugin({ headlessTextures: true })` and returns `gltf.userData.khr`.
 */
export async function loadKhrGlb(bytes) {
  const ab =
    bytes instanceof ArrayBuffer
      ? bytes
      : bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength);
  const gltf = await SHARED_KHR_LOADER.parseAsync(ab, "");
  return gltf.userData.khr;
}

// ============================================================================
// 2. Zero-Dependency Kolmogorov YAML Subset Parser (`parseKolmoYaml`)
// ============================================================================

function stripYamlComment(line) {
  let inSingle = false;
  let inDouble = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (ch === "'" && !inDouble) inSingle = !inSingle;
    else if (ch === '"' && !inSingle && line[i - 1] !== "\\") inDouble = !inDouble;
    else if (ch === "#" && !inSingle && !inDouble && (i === 0 || /\s/.test(line[i - 1]))) {
      return line.slice(0, i);
    }
  }
  return line;
}

function splitTopLevel(src, sep = ",") {
  const parts = [];
  let depth = 0;
  let inSingle = false;
  let inDouble = false;
  let start = 0;
  for (let i = 0; i < src.length; i++) {
    const ch = src[i];
    if (ch === "'" && !inDouble) inSingle = !inSingle;
    else if (ch === '"' && !inSingle && src[i - 1] !== "\\") inDouble = !inDouble;
    else if (!inSingle && !inDouble) {
      if (ch === "[" || ch === "{" || ch === "(") depth++;
      else if (ch === "]" || ch === "}" || ch === ")") depth--;
      else if (ch === sep && depth === 0) {
        parts.push(src.slice(start, i));
        start = i + 1;
      }
    }
  }
  parts.push(src.slice(start));
  return parts;
}

function findTopLevelColon(src) {
  let depth = 0;
  let inSingle = false;
  let inDouble = false;
  for (let i = 0; i < src.length; i++) {
    const ch = src[i];
    if (ch === "'" && !inDouble) inSingle = !inSingle;
    else if (ch === '"' && !inSingle && src[i - 1] !== "\\") inDouble = !inDouble;
    else if (!inSingle && !inDouble) {
      if (ch === "[" || ch === "{" || ch === "(") depth++;
      else if (ch === "]" || ch === "}" || ch === ")") depth--;
      else if (ch === ":" && depth === 0 && (i + 1 === src.length || /\s/.test(src[i + 1]))) {
        return i;
      }
    }
  }
  return -1;
}

function parseYamlInline(raw) {
  const s = raw.trim();
  if (!s || s === "~" || s === "null") return null;
  if (s === "true") return true;
  if (s === "false") return false;
  if ((s.startsWith('"') && s.endsWith('"')) || (s.startsWith("'") && s.endsWith("'"))) {
    return s.slice(1, -1);
  }
  if (s.startsWith("[") && s.endsWith("]")) {
    const inner = s.slice(1, -1).trim();
    if (!inner) return [];
    return splitTopLevel(inner, ",").filter((p) => p.trim() !== "").map(parseYamlInline);
  }
  if (s.startsWith("{") && s.endsWith("}")) {
    const inner = s.slice(1, -1).trim();
    const obj = {};
    if (!inner) return obj;
    for (const entry of splitTopLevel(inner, ",")) {
      if (!entry.trim()) continue;
      const idx = findTopLevelColon(entry);
      if (idx < 0) throw new SyntaxError(`Invalid flow map entry "${entry}"`);
      const k = String(parseYamlInline(entry.slice(0, idx)));
      obj[k] = parseYamlInline(entry.slice(idx + 1));
    }
    return obj;
  }
  if (/^-?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?$/.test(s)) {
    return Number(s);
  }
  return s;
}

/**
 * Parses clean indentation-structured Kolmogorov YAML recipes (supporting block maps,
 * `- ` sequences, flow `[...]` arrays, flow `{...}` maps, scalars, and `#` comments).
 */
export function parseKolmoYaml(yamlText) {
  const lines = [];
  for (const rawLine of yamlText.split(/\r?\n/)) {
    const cleaned = stripYamlComment(rawLine).replace(/\s+$/, "");
    if (!cleaned.trim()) continue;
    const indent = cleaned.match(/^ */)[0].length;
    lines.push({ indent, text: cleaned.slice(indent) });
  }
  let pos = 0;

  function parseBlock(minIndent) {
    if (pos >= lines.length || lines[pos].indent < minIndent) return null;
    const baseIndent = lines[pos].indent;
    const isSeq = lines[pos].text === "-" || lines[pos].text.startsWith("- ");
    if (isSeq) {
      const arr = [];
      while (pos < lines.length && lines[pos].indent === baseIndent) {
        const t = lines[pos].text;
        if (!(t === "-" || t.startsWith("- "))) break;
        const rest = t.slice(1).trim();
        pos++;
        if (!rest) {
          arr.push(parseBlock(baseIndent + 1));
        } else {
          const colonIdx = findTopLevelColon(rest);
          if (colonIdx >= 0 && !(rest.startsWith("{") || rest.startsWith("["))) {
            const itemObj = {};
            const k = String(parseYamlInline(rest.slice(0, colonIdx)));
            const vStr = rest.slice(colonIdx + 1).trim();
            if (vStr) {
              itemObj[k] = parseYamlInline(vStr);
            } else {
              itemObj[k] = parseBlock(baseIndent + 1);
            }
            while (pos < lines.length && lines[pos].indent > baseIndent) {
              const subIndent = lines[pos].indent;
              const subText = lines[pos].text;
              const sc = findTopLevelColon(subText);
              if (sc < 0) throw new SyntaxError(`Expected key: value at "${subText}"`);
              const sk = String(parseYamlInline(subText.slice(0, sc)));
              const sv = subText.slice(sc + 1).trim();
              pos++;
              itemObj[sk] = sv ? parseYamlInline(sv) : parseBlock(subIndent + 1);
            }
            arr.push(itemObj);
          } else {
            arr.push(parseYamlInline(rest));
          }
        }
      }
      return arr;
    }

    const obj = {};
    while (pos < lines.length && lines[pos].indent === baseIndent) {
      const t = lines[pos].text;
      if (t === "-" || t.startsWith("- ")) break;
      const colonIdx = findTopLevelColon(t);
      if (colonIdx < 0) throw new SyntaxError(`Expected key: value in YAML line "${t}"`);
      const k = String(parseYamlInline(t.slice(0, colonIdx)));
      const vStr = t.slice(colonIdx + 1).trim();
      pos++;
      if (vStr) {
        obj[k] = parseYamlInline(vStr);
      } else {
        obj[k] = parseBlock(baseIndent + 1);
      }
    }
    return obj;
  }

  return parseBlock(0) ?? {};
}

// ============================================================================
// 3. Tiny 20-Line Fluent Builder DSL (`K3`) — Identical to Python `k3.py`
// ============================================================================

export const K3 = {
  asset: (name, opts = {}) => ({ kolmo: 1, name, mats: {}, bodies: [], ...opts }),
  mat: (doc, id, color, roughness = 0.55, metalness = 0.1, opacity = 1) => (
    (doc.mats[id] = [color, roughness, metalness, opacity]), doc
  ),
  body: (doc, id, opts = {}, solids = []) => (
    doc.bodies.push({ id, ...opts, solids }), doc
  ),
  box: (name, size, opts = {}) => ({ name, box: size, ...opts }),
  sphere: (name, radius, opts = {}) => ({ name, sphere: radius, ...opts }),
  cyl: (name, rOrTuple, opts = {}) => ({ name, cyl: rOrTuple, ...opts }),
  cap: (name, rOrTuple, opts = {}) => ({ name, cap: rOrTuple, ...opts }),
  tub: (name, sizeWall, open = "+y", opts = {}) => ({ name, tub: sizeWall, open, ...opts }),
  annulus: (name, diamBoreDepth, opts = {}) => ({ name, annulus: diamBoreDepth, ...opts }),
  poly: (name, outline, depth, opts = {}) => ({ name, poly: outline, depth, ...opts }),
  sidePoly: (name, pts, width, opts = {}) => ({ name, sidePoly: pts, width, ...opts }),
  revolve: (name, profile, segs = 12, opts = {}) => ({ name, revolve: profile, segs, ...opts }),
  sweep: (name, sec, path, opts = {}) => ({ name, sweep: { sec, path }, ...opts }),
  repeat: (mode, count, solid, opts = {}) => ({ repeat: { mode, count, ...opts }, solid }),
};

// ============================================================================
// 4. Kolmogorov Shorthand -> `@khr3/cad@0.30.0` `KhrCadDocument` Lowering
// ============================================================================

const BUILTIN_MATS = {
  steel: ["#434b56", 0.42, 0.82],
  chrome: ["#dce3ec", 0.18, 0.94],
  brass: ["#d8a93e", 0.28, 0.88],
  rubber: ["#1b1e23", 0.88, 0.04],
  glass: ["#24384d", 0.14, 0.1, 0.78],
  bark: ["#6b4226", 0.88, 0.02],
  pine: ["#2d6e3e", 0.8, 0.02],
  pineBright: ["#3d884f", 0.78, 0.02],
  rust: ["#7d4329", 0.84, 0.35],
  dark: ["#20252c", 0.76, 0.12],
};

const DEG2RAD = Math.PI / 180;

/** Converts integer `mm` literal or `mm`-space expression into SI `m` `KhrCadExpr`. */
function mmExpr(val, scale = 0.001) {
  if (val === undefined || val === null) return undefined;
  if (scale === 1) return val;
  if (typeof val === "number") return Number((val * scale).toFixed(7));
  if (typeof val === "string") {
    const t = val.trim();
    if (/^\$[A-Za-z_][A-Za-z0-9_]*$/.test(t)) {
      return { param: t.slice(1), scale };
    }
    return { expr: `(${t}) * ${scale}` };
  }
  if (typeof val === "object") {
    if ("expr" in val) return { expr: `(${val.expr}) * ${scale}` };
    if ("param" in val) {
      return {
        ...val,
        scale: (val.scale ?? 1) * scale,
        ...(val.offset !== undefined ? { offset: val.offset * scale } : {}),
      };
    }
  }
  return val;
}

function addHalfExpr(y0, h, extra = 0) {
  if (typeof y0 === "number" && typeof h === "number" && typeof extra === "number") {
    return y0 + h * 0.5 + extra;
  }
  const eStr = extra ? ` + (${String(extra).replace(/^\$/, "")})` : "";
  return `(${String(y0).replace(/^\$/, "")}) + (${String(h).replace(/^\$/, "")}) * 0.5${eStr}`;
}

function vec2Mm(v, scale) {
  return [mmExpr(v[0], scale), mmExpr(v[1], scale)];
}

function vec3Mm(v, scale) {
  if (!v) return undefined;
  return [mmExpr(v[0], scale), mmExpr(v[1], scale), mmExpr(v[2], scale)];
}

function eulerDegToQuat(rx = 0, ry = 0, rz = 0) {
  if (!rx && !ry && !rz) return undefined;
  const e = new THREE.Euler(rx * DEG2RAD, ry * DEG2RAD, rz * DEG2RAD, "XYZ");
  const q = new THREE.Quaternion().setFromEuler(e).normalize();
  return [
    Number(q.x.toFixed(7)),
    Number(q.y.toFixed(7)),
    Number(q.z.toFixed(7)),
    Number(q.w.toFixed(7)),
  ];
}

function resolveQuat(item, extraRyDeg = 0) {
  if (item.quat) return item.quat;
  const deg = item.deg ?? [item.rx ?? 0, (item.ry ?? 0) + extraRyDeg, item.rz ?? 0];
  return eulerDegToQuat(deg[0] ?? 0, deg[1] ?? 0, deg[2] ?? 0);
}

function resolveStyle(item, matsMap) {
  const out = {};
  const mKey = item.mat;
  if (typeof mKey === "string") {
    if (mKey.startsWith("#")) {
      out.color = mKey;
    } else {
      const def = matsMap[mKey] ?? BUILTIN_MATS[mKey];
      if (!def) throw new RangeError(`Unknown material "${mKey}"`);
      if (Array.isArray(def)) {
        out.color = def[0];
        if (def[1] !== undefined) out.roughness = def[1];
        if (def[2] !== undefined) out.metalness = def[2];
        if (def[3] !== undefined && def[3] < 1) out.opacity = def[3];
      } else {
        Object.assign(out, def);
      }
    }
  }
  if (item.color !== undefined) out.color = item.color;
  if (item.roughness !== undefined) out.roughness = item.roughness;
  if (item.metalness !== undefined) out.metalness = item.metalness;
  if (item.opacity !== undefined) out.opacity = item.opacity;
  return out;
}

function resolveColliderMaterial(item) {
  if (item.colliderMaterial) return item.colliderMaterial;
  if (item.friction !== undefined || item.restitution !== undefined) {
    return {
      ...(item.friction !== undefined ? { friction: item.friction } : {}),
      ...(item.restitution !== undefined ? { restitution: item.restitution } : {}),
    };
  }
  return undefined;
}

function resolveAtWithY0(item, heightExpr, scale, extraRadiusExpr = 0) {
  const rawAt = item.at ? [...item.at] : [0, 0, 0];
  if (item.y0 !== undefined) {
    rawAt[1] = addHalfExpr(item.y0, heightExpr, extraRadiusExpr);
  }
  const isZero = rawAt[0] === 0 && rawAt[1] === 0 && rawAt[2] === 0 && !item.at && item.y0 === undefined;
  return isZero ? undefined : vec3Mm(rawAt, scale);
}

function lowerDeform(d, scale) {
  if (!d) return undefined;
  return {
    ...(d.twistDeg !== undefined ? { twistDeg: d.twistDeg } : {}),
    ...(d.twistAxis !== undefined ? { twistAxis: d.twistAxis } : {}),
    ...(d.displace
      ? {
          displace: {
            amount: mmExpr(d.displace.amount, scale),
            ...(d.displace.frequency !== undefined ? { frequency: d.displace.frequency } : {}),
            ...(d.displace.octaves !== undefined ? { octaves: d.displace.octaves } : {}),
            ...(d.displace.seed !== undefined ? { seed: d.displace.seed } : {}),
          },
        }
      : {}),
  };
}

function lowerSweepSection(sec, scale) {
  if (Array.isArray(sec)) {
    const [kind, a, b, c, d] = sec;
    if (kind === "circle") return { kind: "circle", radius: mmExpr(a, scale), ...(b !== undefined ? { segments: b } : {}) };
    if (kind === "rect") {
      return {
        kind: "rect",
        width: mmExpr(a, scale),
        height: mmExpr(b, scale),
        ...(c !== undefined ? { cornerRadius: mmExpr(c, scale) } : {}),
        ...(d !== undefined ? { cornerSegments: d } : {}),
      };
    }
    if (kind === "super" || kind === "superellipse") {
      return {
        kind: "superellipse",
        width: mmExpr(a, scale),
        height: mmExpr(b, scale),
        ...(c !== undefined ? { exponent: c } : {}),
        ...(d !== undefined ? { segments: d } : {}),
      };
    }
  }
  if (sec.kind === "circle") {
    return { kind: "circle", radius: mmExpr(sec.radius ?? sec.r, scale), ...(sec.segments ?? sec.segs ? { segments: sec.segments ?? sec.segs } : {}) };
  }
  if (sec.kind === "rect") {
    return {
      kind: "rect",
      width: mmExpr(sec.width ?? sec.w, scale),
      height: mmExpr(sec.height ?? sec.h, scale),
      ...(sec.cornerRadius !== undefined ? { cornerRadius: mmExpr(sec.cornerRadius, scale) } : {}),
    };
  }
  if (sec.kind === "polygon") {
    return { kind: "polygon", points: sec.points.map((pt) => vec2Mm(pt, scale)) };
  }
  return sec;
}

function lowerSweepPath(p, scale) {
  if (Array.isArray(p)) {
    return { kind: "points", points: p.map((pt) => vec3Mm(pt, scale)) };
  }
  if (p.spline) {
    return {
      kind: "spline",
      controlPoints: p.spline.map((pt) => vec3Mm(pt, scale)),
      segments: p.segs ?? p.segments ?? 16,
      ...(p.closed !== undefined ? { closed: p.closed } : {}),
    };
  }
  if (p.kind === "points") {
    return { kind: "points", points: p.points.map((pt) => vec3Mm(pt, scale)), ...(p.closed !== undefined ? { closed: p.closed } : {}) };
  }
  if (p.kind === "spline") {
    return {
      kind: "spline",
      controlPoints: p.controlPoints.map((pt) => vec3Mm(pt, scale)),
      ...(p.segments !== undefined ? { segments: p.segments } : {}),
      ...(p.closed !== undefined ? { closed: p.closed } : {}),
    };
  }
  if (p.kind === "circle") {
    return {
      kind: "circle",
      radius: mmExpr(p.radius ?? p.r, scale),
      ...(p.segments !== undefined ? { segments: p.segments } : {}),
      ...(p.axis !== undefined ? { axis: p.axis } : {}),
    };
  }
  return p;
}

function lowerSolid(s, scale, matsMap) {
  let out;
  const style = resolveStyle(s, matsMap);
  const colMat = resolveColliderMaterial(s);
  const common = {
    ...(s.name ? { name: s.name } : {}),
    ...style,
    ...(colMat ? { colliderMaterial: colMat } : {}),
  };

  if (s.repeat || s.kind === "repeat") {
    const r = s.repeat ?? s;
    out = {
      kind: "repeat",
      ...(s.name ? { name: s.name } : {}),
      mode: r.mode,
      count: r.count,
      ...(r.step ? { step: vec3Mm(r.step, scale) } : {}),
      ...(r.start ? { start: vec3Mm(r.start, scale) } : {}),
      ...(r.rotateStepDeg ? { rotateStepDeg: r.rotateStepDeg } : {}),
      ...(r.radius !== undefined || r.r !== undefined ? { radius: mmExpr(r.radius ?? r.r, scale) } : {}),
      ...(r.axis ? { axis: r.axis } : {}),
      ...(r.at ? { at: vec3Mm(r.at, scale) } : s.at ? { at: vec3Mm(s.at, scale) } : {}),
      ...(r.startAngleDeg !== undefined ? { startAngleDeg: r.startAngleDeg } : {}),
      ...(r.sweepAngleDeg !== undefined ? { sweepAngleDeg: r.sweepAngleDeg } : {}),
      ...(r.alignToAngle !== undefined ? { alignToAngle: r.alignToAngle } : {}),
      ...(r.angleDeg !== undefined ? { angleDeg: r.angleDeg } : {}),
      solid: lowerSolid(s.solid ?? r.solid, scale, matsMap),
    };
  } else if (s.kind === "mirror") {
    return {
      kind: "mirror",
      ...(s.name ? { name: s.name } : {}),
      axis: s.axis,
      ...(s.keepOriginal !== undefined ? { keepOriginal: s.keepOriginal } : {}),
      solid: lowerSolid(s.solid, scale, matsMap),
    };
  } else if (s.box || s.kind === "box") {
    const sz = s.box ?? s.size;
    const at = resolveAtWithY0(s, sz[1], scale);
    const quat = resolveQuat(s);
    out = {
      kind: "box",
      ...common,
      size: vec3Mm(sz, scale),
      ...(at ? { at } : {}),
      ...(quat ? { quat } : {}),
      ...(s.collider !== undefined ? { collider: s.collider } : {}),
    };
  } else if (s.sphere !== undefined || s.kind === "sphere") {
    const r = s.sphere ?? s.radius;
    const at = resolveAtWithY0(s, typeof r === "number" ? r * 2 : `(${r}) * 2`, scale);
    const quat = resolveQuat(s);
    out = {
      kind: "sphere",
      ...common,
      radius: mmExpr(r, scale),
      ...(at ? { at } : {}),
      ...(quat ? { quat } : {}),
      ...(s.collider !== undefined ? { collider: s.collider } : {}),
    };
  } else if (s.cyl || s.kind === "cylinder") {
    // cyl: [r, h] OR [rb, rt, h] (native KHR_implicit_shapes TaperedCylinder!)
    const tup = s.cyl;
    const rb = tup ? tup[0] : s.radiusBottom ?? s.r;
    const rt = tup ? (tup.length === 3 ? tup[1] : tup[0]) : (s.radiusTop ?? rb);
    const h = tup ? (tup.length === 3 ? tup[2] : tup[1]) : s.height;
    const at = resolveAtWithY0(s, h, scale);
    const quat = resolveQuat(s);
    out = {
      kind: "cylinder",
      ...common,
      radiusBottom: mmExpr(rb, scale),
      radiusTop: mmExpr(rt, scale),
      height: mmExpr(h, scale),
      ...(at ? { at } : {}),
      ...(quat ? { quat } : {}),
      ...(s.collider !== undefined ? { collider: s.collider } : {}),
    };
  } else if (s.cap || s.kind === "capsule") {
    // cap: [r, h] OR [rb, rt, h] (native KHR_implicit_shapes TaperedCapsule!)
    const tup = s.cap;
    const rb = tup ? tup[0] : s.radiusBottom ?? s.r;
    const rt = tup ? (tup.length === 3 ? tup[1] : tup[0]) : (s.radiusTop ?? rb);
    const h = tup ? (tup.length === 3 ? tup[2] : tup[1]) : s.height;
    const at = resolveAtWithY0(s, h, scale, rb);
    const quat = resolveQuat(s);
    out = {
      kind: "capsule",
      ...common,
      radiusBottom: mmExpr(rb, scale),
      radiusTop: mmExpr(rt, scale),
      height: mmExpr(h, scale),
      ...(at ? { at } : {}),
      ...(quat ? { quat } : {}),
      ...(s.collider !== undefined ? { collider: s.collider } : {}),
    };
  } else if (s.tub || s.kind === "hollowBox") {
    // tub: [w, h, d, wall]
    const tup = s.tub;
    const sz = tup ? [tup[0], tup[1], tup[2]] : s.size;
    const wall = tup ? tup[3] : s.thickness;
    const at = resolveAtWithY0(s, sz[1], scale);
    const quat = resolveQuat(s);
    out = {
      kind: "hollowBox",
      ...common,
      size: vec3Mm(sz, scale),
      thickness: mmExpr(wall, scale),
      open: s.open ?? "+y",
      ...(at ? { at } : {}),
      ...(quat ? { quat } : {}),
      ...(s.density !== undefined ? { density: s.density } : {}),
    };
  } else if (s.annulus || s.arch || s.gear || s.poly || s.sidePoly || s.kind === "profile") {
    const deform = lowerDeform(s.deform, scale);
    if (s.annulus) {
      const [diam, bore, depth, segs = 12] = s.annulus;
      const at = resolveAtWithY0(s, depth, scale);
      const quat = resolveQuat(s);
      out = {
        kind: "profile",
        ...common,
        depth: mmExpr(depth, scale),
        profile: { kind: "annulus", diameterM: mmExpr(diam, scale), boreM: mmExpr(bore, scale), segments: segs },
        ...(at ? { at } : {}),
        ...(quat ? { quat } : {}),
        ...(deform ? { deform } : {}),
      };
    } else if (s.arch) {
      const [diam, bore, depth, segs = 12] = s.arch;
      const quat = resolveQuat(s);
      out = {
        kind: "profile",
        ...common,
        depth: mmExpr(depth, scale),
        profile: { kind: "arch", diameterM: mmExpr(diam, scale), boreM: mmExpr(bore, scale), segments: segs },
        ...(s.at ? { at: vec3Mm(s.at, scale) } : {}),
        ...(quat ? { quat } : {}),
        ...(deform ? { deform } : {}),
      };
    } else if (s.gear) {
      const [teeth, modMm, depth, boreMm = 0] = s.gear;
      const quat = resolveQuat(s);
      out = {
        kind: "profile",
        ...common,
        depth: mmExpr(depth, scale),
        profile: { kind: "gear", teeth, moduleM: mmExpr(modMm, scale), boreM: mmExpr(boreMm, scale) },
        ...(s.at ? { at: vec3Mm(s.at, scale) } : {}),
        ...(quat ? { quat } : {}),
        ...(deform ? { deform } : {}),
      };
    } else if (s.sidePoly) {
      // 2D [z, y] silhouette extruded symmetrically across X width (`ry = -90°` maps +x_prof -> +Z, +y_prof -> +Y)
      const quat = resolveQuat(s, -90);
      out = {
        kind: "profile",
        ...common,
        depth: mmExpr(s.width, scale),
        profile: { kind: "polygon", outline: s.sidePoly.map((pt) => vec2Mm(pt, scale)) },
        ...(s.at ? { at: vec3Mm(s.at, scale) } : {}),
        ...(quat ? { quat } : {}),
        ...(deform ? { deform } : {}),
      };
    } else if (s.poly) {
      const quat = resolveQuat(s);
      out = {
        kind: "profile",
        ...common,
        depth: mmExpr(s.depth, scale),
        profile: { kind: "polygon", outline: s.poly.map((pt) => vec2Mm(pt, scale)) },
        ...(s.at ? { at: vec3Mm(s.at, scale) } : {}),
        ...(quat ? { quat } : {}),
        ...(deform ? { deform } : {}),
      };
    } else {
      const quat = resolveQuat(s);
      out = {
        kind: "profile",
        ...common,
        depth: mmExpr(s.depth, scale),
        profile: s.profile,
        ...(s.at ? { at: vec3Mm(s.at, scale) } : {}),
        ...(quat ? { quat } : {}),
        ...(deform ? { deform } : {}),
      };
    }
  } else if (s.revolve || s.kind === "revolve") {
    const pts = s.revolve ?? s.profile;
    const quat = resolveQuat(s);
    const deform = lowerDeform(s.deform, scale);
    out = {
      kind: "revolve",
      ...common,
      profile: pts.map((pt) => vec2Mm(pt, scale)),
      segments: s.segs ?? s.segments ?? 12,
      ...(s.angleDeg !== undefined ? { angleDeg: s.angleDeg } : {}),
      ...(s.at ? { at: vec3Mm(s.at, scale) } : {}),
      ...(quat ? { quat } : {}),
      ...(deform ? { deform } : {}),
      ...(s.colliderMode ? { colliderMode: s.colliderMode } : {}),
    };
  } else if (s.sweep || s.kind === "sweep") {
    const sw = s.sweep ?? s;
    const quat = resolveQuat(s);
    const deform = lowerDeform(s.deform, scale);
    out = {
      kind: "sweep",
      ...common,
      section: lowerSweepSection(sw.sec ?? sw.section, scale),
      path: lowerSweepPath(sw.path, scale),
      ...(sw.frame ?? s.frame ? { frame: sw.frame ?? s.frame } : {}),
      ...(sw.twistDeg ?? s.twistDeg ? { twistDeg: sw.twistDeg ?? s.twistDeg } : {}),
      ...(sw.closed !== undefined ? { closed: sw.closed } : {}),
      ...(s.at ? { at: vec3Mm(s.at, scale) } : {}),
      ...(quat ? { quat } : {}),
      ...(deform ? { deform } : {}),
      ...(s.colliderMode ? { colliderMode: s.colliderMode } : {}),
    };
  } else {
    throw new RangeError(`Unsupported Kolmogorov solid shorthand: ${JSON.stringify(s)}`);
  }

  // Inline symmetry modifier (`mirror: "x"` or `mirror: ["x", "z"]`)
  if (s.mirror) {
    const axes = Array.isArray(s.mirror) ? s.mirror : [s.mirror];
    for (const ax of axes) {
      out = { kind: "mirror", axis: ax, keepOriginal: true, solid: out };
    }
  }
  return out;
}

function lowerJoint(j, scale) {
  if (!j) return undefined;
  let anchor;
  if (j.seam) {
    const [body, part, edge, towards] = j.seam;
    anchor = {
      on: { body, ...(part ? { part } : {}), edge },
      ...(towards ? { towards } : {}),
    };
  } else if (j.pivot) {
    anchor = {
      worldPivot: vec3Mm(j.pivot, scale),
      worldAxis: j.axis ?? [1, 0, 0],
    };
  } else if (j.anchor) {
    anchor = j.anchor;
  }

  let drive;
  if (j.drive) {
    const d = j.drive;
    drive = {
      mode: d.mode ?? "acceleration",
      ...(d.posDeg !== undefined ? { positionTargetDeg: d.posDeg } : {}),
      ...(d.posMm !== undefined ? { positionTarget: mmExpr(d.posMm, scale) } : {}),
      ...(d.positionTarget !== undefined ? { positionTarget: d.positionTarget } : {}),
      ...(d.vel !== undefined
        ? { velocityTarget: j.kind === "prismatic" ? mmExpr(d.vel, scale) : d.vel }
        : {}),
      ...(d.velocityTarget !== undefined ? { velocityTarget: d.velocityTarget } : {}),
      ...(d.k !== undefined ? { stiffness: d.k } : d.stiffness !== undefined ? { stiffness: d.stiffness } : {}),
      ...(d.c !== undefined ? { damping: d.c } : d.damping !== undefined ? { damping: d.damping } : {}),
      ...(d.maxF !== undefined ? { maxForce: d.maxF } : d.maxForce !== undefined ? { maxForce: d.maxForce } : {}),
    };
  }

  const breakaway = j.breakaway
    ? {
        ...(j.breakaway.forceN !== undefined || j.breakaway.maxForceN !== undefined
          ? { maxForceN: j.breakaway.forceN ?? j.breakaway.maxForceN }
          : {}),
        ...(j.breakaway.torqueNm !== undefined || j.breakaway.maxTorqueNm !== undefined
          ? { maxTorqueNm: j.breakaway.torqueNm ?? j.breakaway.maxTorqueNm }
          : {}),
      }
    : undefined;

  return {
    parent: j.parent,
    kind: j.kind ?? "revolute",
    ...(anchor ? { anchor } : {}),
    ...(j.rangeDeg !== undefined ? { rangeDeg: j.rangeDeg } : {}),
    ...(j.rangeMm !== undefined
      ? { range: j.rangeMm === null ? null : [mmExpr(j.rangeMm[0], scale), mmExpr(j.rangeMm[1], scale)] }
      : j.range !== undefined
        ? { range: j.range }
        : {}),
    ...(j.collide !== undefined ? { enableCollision: j.collide } : j.enableCollision !== undefined ? { enableCollision: j.enableCollision } : {}),
    ...(j.latchNm !== undefined ? { latchTorqueNm: j.latchNm } : j.latchTorqueNm !== undefined ? { latchTorqueNm: j.latchTorqueNm } : {}),
    ...(j.latchN !== undefined ? { latchForceN: j.latchN } : j.latchForceN !== undefined ? { latchForceN: j.latchForceN } : {}),
    ...(j.damping !== undefined ? { damping: j.damping } : {}),
    ...(drive ? { drive } : {}),
    ...(breakaway ? { breakaway } : {}),
  };
}

function lowerSockets(sockets, scale) {
  if (!sockets) return undefined;
  if (Array.isArray(sockets)) {
    return sockets.map((sk) => ({
      id: sk.id,
      ...(sk.at ? { at: vec3Mm(sk.at, scale) } : {}),
      ...(resolveQuat(sk) ? { quat: resolveQuat(sk) } : {}),
      ...(sk.extras ? { extras: sk.extras } : {}),
    }));
  }
  return Object.entries(sockets).map(([id, val]) => {
    if (Array.isArray(val)) return { id, at: vec3Mm(val, scale) };
    return {
      id,
      ...(val.at ? { at: vec3Mm(val.at, scale) } : {}),
      ...(resolveQuat(val) ? { quat: resolveQuat(val) } : {}),
      ...(val.extras ? { extras: val.extras } : {}),
    };
  });
}

/**
 * Lowers a Kolmogorov Polyglot Recipe (parsed from YAML, JSON, or Python/JS `K3` builder)
 * 1:1 into a pure JSON-serializable `@khr3/cad@0.30.0` `KhrCadDocument`.
 */
export function lowerKolmoRecipe(recipe) {
  // Pass-through if already a canonical SI-meter KhrCadDocument without `kolmo` / `mats` / `units: "mm"`
  if (!recipe.kolmo && !recipe.mats && recipe.units === "m") {
    return recipe;
  }
  const units = recipe.units ?? "mm";
  const scale = units === "mm" ? 0.001 : 1;
  const matsMap = recipe.mats ?? {};

  let params;
  if (recipe.params) {
    if (Array.isArray(recipe.params)) {
      params = recipe.params;
    } else {
      params = Object.entries(recipe.params).map(([id, spec]) => {
        if (Array.isArray(spec)) {
          const [def, min, max, step = 10, unit = units] = spec;
          return { id, label: id, unit, default: def, min, max, step };
        }
        return {
          id,
          label: spec.label ?? id,
          unit: spec.unit ?? units,
          default: spec.default,
          min: spec.min,
          max: spec.max,
          ...(spec.step !== undefined ? { step: spec.step } : {}),
        };
      });
    }
  }

  const rawBodies = Array.isArray(recipe.bodies)
    ? recipe.bodies
    : Object.entries(recipe.bodies ?? {}).map(([id, b]) => ({ id, ...b }));

  const bodies = rawBodies.map((b) => {
    const style = resolveStyle(b, matsMap);
    const colMat = resolveColliderMaterial(b);
    const quat = resolveQuat(b);
    let motion = b.motion;
    if (b.mass !== undefined) {
      motion = { ...(typeof b.motion === "object" ? b.motion : {}), mass: b.mass };
    }
    return {
      id: b.id,
      ...(b.at ? { at: vec3Mm(b.at, scale) } : {}),
      ...(quat ? { quat } : {}),
      ...(motion !== undefined ? { motion } : {}),
      ...(b.density !== undefined ? { density: b.density } : {}),
      ...style,
      ...(colMat ? { colliderMaterial: colMat } : {}),
      solids: (b.solids ?? []).map((s) => lowerSolid(s, scale, matsMap)),
      ...(b.sockets ? { sockets: lowerSockets(b.sockets, scale) } : {}),
      ...(b.joint ? { joint: lowerJoint(b.joint, scale) } : {}),
      ...(b.extras ? { extras: b.extras } : {}),
    };
  });

  return {
    name: recipe.name,
    ...(params && params.length > 0 ? { params } : {}),
    bodies,
    ...(recipe.sockets ? { sockets: lowerSockets(recipe.sockets, scale) } : {}),
    ...(recipe.extras ? { extras: recipe.extras } : {}),
  };
}

export function parseKolmoRecipe(input) {
  if (typeof input === "string") {
    const trimmed = input.trim();
    if (trimmed.startsWith("{")) return JSON.parse(trimmed);
    return parseKolmoYaml(trimmed);
  }
  return input;
}

export function compileKolmoRecipe(input, overrides = {}) {
  const parsed = parseKolmoRecipe(input);
  const cadDoc = lowerKolmoRecipe(parsed);
  return compileCadDocument(cadDoc, overrides);
}

// ============================================================================
// 5. Six Medium-Low-Poly Physics Prototypes Across All 6 Nat Domains
// ============================================================================

// 5.1 CAR — Authored in Kolmogorov YAML (`01_fastback_coupe_car.glb`)
export const CAR_YAML_RECIPE = `
kolmo: 1
name: FastbackSportCoupe
units: mm
params:
  wheelR: [320, 280, 380, 5]
  trackHalf: [780, 700, 880, 10]
mats:
  paint: ["#e59a18", 0.30, 0.28]
  trim: ["#1c2026", 0.80, 0.08]
  glass: ["#22364a", 0.14, 0.12]
  headlamp: ["#f2f7ff", 0.12, 0.05]
  taillamp: ["#d92020", 0.20, 0.05]
extras:
  domain: garage
  tune: { engineHp: 310, maxRpm: 7200, drivetrain: RWD }
bodies:
  - id: Chassis
    motion: fixed
    friction: 0.72
    sockets:
      Socket_DriverSeat: [360, 480, -80]
      Socket_DriverExit: [1120, 320, -80]
      wheel_fl: { at: ["$trackHalf", "$wheelR", 1320], extras: { ecctrl: { steer: true, drive: false, radius: 0.32, travel: 0.18, springK: 26000, dampingC: 3200 } } }
      wheel_fr: { at: ["-$trackHalf", "$wheelR", 1320], extras: { ecctrl: { steer: true, drive: false, radius: 0.32, travel: 0.18, springK: 26000, dampingC: 3200 } } }
      wheel_rl: { at: ["$trackHalf", "$wheelR", -1320], extras: { ecctrl: { steer: false, drive: true, radius: 0.32, travel: 0.18, springK: 28000, dampingC: 3400 } } }
      wheel_rr: { at: ["-$trackHalf", "$wheelR", -1320], extras: { ecctrl: { steer: false, drive: true, radius: 0.32, travel: 0.18, springK: 28000, dampingC: 3400 } } }
    solids:
      - { name: FloorPan, box: [1460, 130, 3960], y0: 230, mat: trim }
      - { name: FrontClip, box: [1720, 390, 1280], at: [0, 555, 1340], mat: paint }
      - { name: RearClip, box: [1740, 420, 1320], at: [0, 570, -1340], mat: paint }
      - { name: CenterTub, box: [1380, 390, 1320], at: [0, 555, 0], mat: trim }
      - name: FastbackCabin
        width: 1420
        mat: paint
        sidePoly: [[-1360, 780], [660, 780], [220, 1290], [-680, 1290]]
      - name: CabinGlass
        width: 1436
        mat: glass
        sidePoly: [[-1220, 810], [580, 810], [190, 1255], [-640, 1255]]
      - { name: FrontBumper, box: [1680, 150, 140], at: [0, 390, 2036], mat: trim }
      - { name: RearBumper, box: [1700, 160, 140], at: [0, 400, -2056], mat: trim }
      - { name: DucktailSpoiler, box: [1520, 64, 150], at: [0, 796, -1930], rx: -18, mat: paint }
      - { name: GrilleBar, box: [780, 90, 32], at: [0, 490, 1986], mat: chrome }
      - { name: Headlamp, box: [260, 88, 36], at: [560, 540, 1986], mat: headlamp, mirror: x }
      - { name: Taillamp, box: [340, 96, 36], at: [560, 620, -2006], mat: taillamp, mirror: x }
      - { name: AeroMirror, box: [190, 68, 86], at: [795, 825, 480], mat: paint, mirror: x }
      - { name: ExhaustTip, cyl: [38, 160], at: [480, 355, -2030], rx: 90, mat: chrome, mirror: x }
      - { name: AxleFront, cyl: [44, 1560], at: [0, "$wheelR", 1320], rz: 90, mat: steel }
      - { name: AxleRear, cyl: [44, 1560], at: [0, "$wheelR", -1320], rz: 90, mat: steel }
      - { name: TireF, cyl: ["$wheelR", 230], at: ["$trackHalf", "$wheelR", 1320], rz: 90, mat: rubber, mirror: x }
      - { name: TireR, cyl: ["$wheelR", 240], at: ["$trackHalf", "$wheelR", -1320], rz: 90, mat: rubber, mirror: x }
      - { name: RimF, annulus: [430, 150, 242, 12], at: ["$trackHalf", "$wheelR", 1320], rz: 90, mat: chrome, mirror: x }
      - { name: RimR, annulus: [430, 150, 252, 12], at: ["$trackHalf", "$wheelR", -1320], rz: 90, mat: chrome, mirror: x }
  - id: Hood
    mass: 18
    solids:
      - { name: HoodPanel, box: [1480, 36, 1180], at: [0, 770, 1300], mat: paint }
    joint:
      parent: Chassis
      kind: revolute
      seam: [Hood, HoodPanel, ["-z", "-y"], "+y"]
      rangeDeg: [0, 65]
      latchNm: 18
      damping: 2.5
      breakaway: { forceN: 3800, torqueNm: 850 }
  - id: DoorL
    mass: 24
    solids:
      - { name: DoorSlabL, box: [130, 380, 1240], at: [754, 560, -10], mat: paint }
    joint:
      parent: Chassis
      kind: revolute
      seam: [DoorL, DoorSlabL, ["+z", "-x"], "+x"]
      rangeDeg: [0, 68]
      latchNm: 14
      damping: 2.0
      breakaway: { forceN: 3400, torqueNm: 760 }
  - id: DoorR
    mass: 24
    solids:
      - { name: DoorSlabR, box: [130, 380, 1240], at: [-754, 560, -10], mat: paint }
    joint:
      parent: Chassis
      kind: revolute
      seam: [DoorR, DoorSlabR, ["+z", "+x"], "-x"]
      rangeDeg: [0, 68]
      latchNm: 14
      damping: 2.0
      breakaway: { forceN: 3400, torqueNm: 760 }
`;

// 5.2 PEW-PEW LAUNCHER — Authored in Kolmogorov JSON (`02_pewpew_recoil_launcher.glb`)
export const LAUNCHER_JSON_RECIPE = JSON.stringify({
  kolmo: 1,
  name: "PewPewPlasmaLauncher",
  units: "mm",
  mats: {
    hazard: ["#f26419", 0.36, 0.18],
    gunmetal: ["#2b313a", 0.44, 0.82],
    plasma: ["#38d6ff", 0.16, 0.15],
  },
  extras: {
    domain: "equipment",
    weaponProfile: { archetype: "launcher", projectile: "plasma_grenade", kickImpulseNs: 28 },
  },
  bodies: [
    {
      id: "Receiver",
      motion: "fixed",
      sockets: {
        Socket_Muzzle: [0, 225, 430],
        Socket_Hand_R: [0, 95, -90],
        Socket_Eject: [52, 225, 30],
      },
      solids: [
        { name: "GripBasePad", box: [56, 18, 86], y0: 0, at: [0, 0, -110], mat: "dark" },
        { name: "PistolGrip", box: [44, 136, 62], at: [0, 84, -98], rx: 16, mat: "hazard" },
        { name: "TriggerGuard", annulus: [64, 38, 18, 8], at: [0, 122, -32], rz: 90, mat: "gunmetal" },
        { name: "LowerFrame", box: [84, 88, 360], at: [0, 174, 40], mat: "gunmetal" },
        { name: "ForendBipodLeg", cyl: [16, 11, 152], at: [62, 86, 175], rz: 20, mat: "steel", mirror: "x" },
        { name: "TaperedShroud", cyl: [56, 42, 260], at: [0, 225, 255], rx: 90, mat: "hazard" },
        { name: "MuzzleBrakeBore", annulus: [92, 52, 52, 12], at: [0, 225, 408], rx: 90, mat: "brass" },
        { name: "PlasmaCellCanister", cap: [30, 22, 116], at: [0, 136, 135], rx: 90, mat: "plasma" },
      ],
    },
    {
      id: "RecoilSlide",
      mass: 1.6,
      solids: [
        { name: "BoltCarrier", box: [72, 52, 220], at: [0, 244, 15], mat: "steel" },
        { name: "PicatinnyRail", box: [32, 16, 200], at: [0, 278, 20], mat: "gunmetal" },
        { name: "ChargingFin", box: [114, 18, 28], at: [0, 246, -82], mat: "brass" },
      ],
      joint: {
        parent: "Receiver",
        kind: "prismatic",
        pivot: [0, 244, 15],
        axis: [0, 0, -1],
        rangeMm: [0, 68],
        drive: { mode: "force", posMm: 0, k: 460, c: 22, maxF: 180 },
      },
    },
    {
      id: "BlastShield",
      mass: 0.85,
      solids: [
        { name: "ShieldWing", box: [84, 130, 14], at: [84, 235, 190], ry: -14, mat: "hazard", mirror: "x" },
        { name: "ShieldBridge", box: [176, 32, 28], at: [0, 282, 186], mat: "gunmetal" },
      ],
      joint: {
        parent: "Receiver",
        kind: "revolute",
        seam: ["BlastShield", "ShieldBridge", ["-z", "-y"], "+y"],
        rangeDeg: [0, 75],
        latchNm: 4.5,
        damping: 0.6,
        breakaway: { forceN: 680, torqueNm: 95 },
      },
    },
  ],
}, null, 2);

// 5.3 MARINA BOAT — Authored in Kolmogorov YAML (`03_marina_cabin_cruiser_boat.glb`)
export const BOAT_YAML_RECIPE = `
kolmo: 1
name: MarinaCabinCruiser
units: mm
mats:
  gelcoat: ["#f4f6f9", 0.24, 0.08]
  navy: ["#1c3d6e", 0.34, 0.16]
  teak: ["#9b6437", 0.68, 0.04]
  fender: ["#e85d22", 0.50, 0.06]
extras:
  domain: marine
  buoyancy: { displaceM3: 4.8, draftM: 0.42 }
bodies:
  - id: Hull
    motion: fixed
    friction: 0.55
    sockets:
      Socket_Helm: [320, 1180, 420]
      Socket_Board: [860, 880, -450]
      thruster_main: { at: [0, 220, -2520], extras: { ecctrl: { maxThrustN: 9200 } } }
    solids:
      - { name: KeelSkeg, box: [220, 140, 3600], y0: 0, at: [0, 0, -100], mat: navy }
      - name: LowerChineHull
        width: 1860
        mat: navy
        sidePoly: [[-2250, 140], [1550, 140], [2380, 860], [-2250, 860]]
      - { name: AftCockpitTub, tub: [1760, 520, 1880, 90], y0: 720, at: [0, 0, -1240], open: "+y", mat: teak }
      - { name: Foredeck, box: [1820, 160, 1980], y0: 860, at: [0, 0, 740], mat: gelcoat }
      - name: BowPeak
        width: 1320
        mat: gelcoat
        sidePoly: [[1725, 860], [2440, 860], [1725, 1060]]
      - { name: CabinHouse, box: [1420, 680, 1240], y0: 1020, at: [0, 0, 260], mat: gelcoat }
      - name: CabinWindshield
        width: 1360
        mat: glass
        sidePoly: [[876, 1040], [1260, 1040], [876, 1640]]
      - { name: CabinRoofVisor, box: [1500, 56, 1420], y0: 1700, at: [0, 0, 220], mat: navy }
      - name: BowRail
        mat: chrome
        mirror: x
        sweep:
          sec: [circle, 18, 8]
          path: [[760, 1010, 420], [760, 1240, 480], [680, 1260, 1520], [180, 1260, 2280]]
      - { name: BowPulpitFender, cap: [85, 58, 260], at: [0, 960, 2410], mat: fender }
      - { name: SideMarinaFender, cyl: [96, 78, 380], at: [965, 680, -520], mat: fender, mirror: x }
      - { name: MooringCleat, box: [56, 48, 180], y0: 1020, at: [740, 0, 1520], mat: chrome, mirror: x }
      - { name: TransomBracket, box: [420, 280, 160], at: [0, 660, -2250], mat: steel }
  - id: OutboardMotor
    mass: 38
    solids:
      - { name: CowlingHead, box: [320, 340, 420], at: [0, 820, -2480], mat: navy }
      - { name: DriveLeg, cyl: [76, 52, 540], at: [0, 400, -2460], mat: dark }
    joint:
      parent: Hull
      kind: revolute
      pivot: [0, 660, -2310]
      axis: [0, 1, 0]
      rangeDeg: [-35, 35]
      drive: { mode: "force", posDeg: 0, k: 180, c: 18, maxF: 140 }
  - id: OutboardPropeller
    mass: 2.4
    solids:
      - { name: PropHub, cyl: [56, 38, 130], at: [0, 210, -2520], rx: 90, mat: brass }
      - repeat: { mode: radial, count: 3, axis: z, r: 72, at: [0, 210, -2545] }
        solid: { name: PropBlade, box: [36, 120, 12], ry: 24, mat: brass }
    joint:
      parent: OutboardMotor
      kind: revolute
      pivot: [0, 210, -2520]
      axis: [0, 0, 1]
      rangeDeg: null
      drive: { mode: "acceleration", vel: 42.0, c: 2.5 }
`;

// 5.4 PLANE / HELICOPTER — Authored in 20-Line `K3` Builder DSL (`04_scout_heli_rotorcraft.glb`)
export function buildScoutHeliWithK3() {
  const doc = K3.asset("ScoutHeliRotorcraft", {
    extras: { domain: "aviation", flightTune: { maxLiftN: 18500, cyclicGain: 2.4 } },
  });
  K3.mat(doc, "airframe", "#2f5d8c", 0.34, 0.28);
  K3.mat(doc, "hiViz", "#f5a623", 0.36, 0.16);

  K3.body(doc, "Airframe", {
    motion: "fixed",
    sockets: { Socket_PilotSeat: [240, 740, 360], rotor_mast: [0, 1980, 0] },
  }, [
    // Grounded tabular skids at minY === 0 mm (`radius = 40 mm`, spine at `y = 40 mm`)
    K3.sweep("LandingSkid", ["circle", 40, 10], [
      [560, 40, -960], [560, 40, 980], [560, 210, 1280],
    ], { mat: "steel", mirror: "x" }),
    K3.cyl("SkidStrutF", [30, 28, 540], { at: [420, 250, 560], rz: 34, mat: "steel", mirror: "x" }),
    K3.cyl("SkidStrutR", [30, 28, 540], { at: [420, 250, -560], rz: 34, mat: "steel", mirror: "x" }),
    K3.box("BellyKeel", [880, 180, 1940], { y0: 410, at: [0, 0, 80], mat: "dark" }),
    K3.sidePoly("FuselageCabin", [
      [-920, 590], [1160, 590], [1480, 920], [820, 1560], [-740, 1560],
    ], 1120, { mat: "airframe" }),
    K3.sidePoly("CanopyGlazing", [
      [420, 840], [1340, 880], [780, 1490], [420, 1490],
    ], 1136, { mat: "glass" }),
    K3.box("EngineCowling", [760, 320, 1140], { y0: 1560, at: [0, 0, -80], mat: "hiViz" }),
    K3.cyl("RotorMastCollar", [96, 74, 214], { y0: 1880, at: [0, 0, 0], mat: "steel" }),
    // Native KHR_implicit_shapes TaperedCylinder tailboom!
    K3.cyl("TailBoom", [210, 95, 2520], { at: [0, 1260, -2020], rx: -90, mat: "airframe" }),
    K3.sidePoly("VerticalFin", [
      [-3420, 1180], [-3060, 1180], [-3340, 1880], [-3560, 1840],
    ], 68, { mat: "hiViz" }),
    K3.box("HorizontalStab", [920, 36, 240], { at: [0, 1270, -2960], mat: "hiViz" }),
  ]);

  // Continuous motor-driven MainRotor (`revolute` around +Y at 28 rad/s)
  K3.body(doc, "MainRotor", {
    mass: 16,
    joint: {
      parent: "Airframe",
      kind: "revolute",
      pivot: [0, 2130, 0],
      axis: [0, 1, 0],
      rangeDeg: null,
      drive: { mode: "acceleration", vel: 28.0, c: 4.0 },
    },
  }, [
    K3.cyl("MainRotorHub", [115, 90, 120], { y0: 2096, mat: "steel" }),
    K3.repeat("radial", 4,
      K3.box("MainBlade", [2180, 22, 165], { at: [1150, 0, 0], rx: 7, mat: "dark" }),
      { axis: "y", r: 0, at: [0, 2155, 0] },
    ),
  ]);

  // Continuous motor-driven TailRotor (`revolute` around +X at 56 rad/s)
  K3.body(doc, "TailRotor", {
    mass: 2.2,
    joint: {
      parent: "Airframe",
      kind: "revolute",
      pivot: [76, 1620, -3380],
      axis: [1, 0, 0],
      rangeDeg: null,
      drive: { mode: "acceleration", vel: 56.0, c: 2.0 },
    },
  }, [
    K3.cyl("TailRotorHub", [46, 96], { at: [78, 1620, -3380], rz: 90, mat: "steel" }),
    K3.box("TailBlade", [16, 680, 88], { at: [112, 1620, -3380], rx: 12, mat: "hiViz" }),
  ]);

  return doc;
}

// 5.5 ROADSIDE JUNK PROP — Authored in Kolmogorov JSON (`05_roadside_junk_dumpster_prop.glb`)
export const JUNK_JSON_RECIPE = JSON.stringify({
  kolmo: 1,
  name: "RoadsideSalvageDumpster",
  units: "mm",
  mats: {
    binGreen: ["#2b533c", 0.78, 0.28],
    lidPlastic: ["#1e2228", 0.84, 0.06],
    scrap: ["#8c5535", 0.82, 0.42],
  },
  extras: {
    domain: "props",
    breakableJunk: { enabled: true, breakSpeed: 5.5, burstSpeed: 3.4 },
  },
  bodies: [
    {
      id: "DumpsterBin",
      motion: "fixed",
      friction: 0.8,
      solids: [
        { name: "SkidRunner", box: [120, 80, 1140], y0: 0, at: [640, 0, 0], mat: "rust", mirror: "x" },
        { name: "SteelTub", tub: [1580, 980, 1120, 55], y0: 80, open: "+y", mat: "binGreen" },
        {
          name: "SideRibs",
          repeat: { mode: "linear", count: 3, start: [0, 0, -340], step: [0, 0, 340] },
          solid: { name: "WallRib", box: [1636, 720, 44], y0: 200, mat: "binGreen" },
        },
        { name: "ForkPocket", tub: [130, 130, 920, 18], y0: 440, at: [850, 0, 0], open: "+z", mat: "rust", mirror: "x" },
        { name: "HingeBarRear", box: [1520, 56, 64], y0: 1010, at: [0, 0, -592], mat: "steel" },
        {
          name: "ScrapMound",
          revolve: [[0, 0], [440, 0], [410, 240], [210, 420], [0, 470]],
          segs: 9,
          at: [-220, 140, 60],
          mat: "scrap",
          deform: { displace: { amount: 42, frequency: 3.8, octaves: 2, seed: 17 } },
        },
        { name: "CrushedOilDrum", cyl: [195, 165, 560], at: [340, 415, -80], rz: 14, rx: -8, mat: "rust" },
      ],
    },
    {
      id: "DumpsterLid",
      mass: 14,
      solids: [
        { name: "RibbedFlipLid", box: [1540, 44, 1160], y0: 1066, at: [0, 0, -16], mat: "lidPlastic" },
        {
          name: "LidRidges",
          repeat: { mode: "linear", count: 4, start: [-540, 0, 0], step: [360, 0, 0] },
          solid: { name: "LidRidge", box: [56, 24, 1080], y0: 1110, at: [0, 0, -16], mat: "lidPlastic" },
        },
      ],
      joint: {
        parent: "DumpsterBin",
        kind: "revolute",
        seam: ["DumpsterLid", "RibbedFlipLid", ["-z", "-y"], "+y"],
        rangeDeg: [0, 118],
        latchNm: 8.5,
        damping: 1.4,
        breakaway: { forceN: 950, torqueNm: 190 },
      },
    },
  ],
}, null, 2);

// 5.6 FOLIAGE TREE — Authored in Kolmogorov YAML (`06_phyllotaxis_tapered_pine_tree.glb`)
export const FOLIAGE_YAML_RECIPE = `
kolmo: 1
name: PhyllotaxisTaperedPineTree
units: mm
params:
  treeH: [3400, 2200, 5200, 100]
  crownR: [1050, 700, 1600, 50]
extras:
  domain: foliage
  windSway: { stiffness: 0.65, phaseSeed: 137 }
bodies:
  - id: PineTree
    motion: fixed
    friction: 0.85
    solids:
      # Grounded revolve root flare at minY === 0 mm
      - name: RootButtress
        mat: bark
        segs: 10
        revolve: [[0, 0], [340, 0], [215, 280], [185, 480], [0, 480]]
      # Native KHR_implicit_shapes TaperedCapsule main trunk + TaperedCylinder upper spire
      - { name: TaperedTrunk, cap: [175, 95, 1650], y0: 240, mat: bark }
      - { name: UpperTrunk, cyl: [95, 42, 1080], y0: 2020, mat: bark }
      # Two TaperedCylinder structural boughs
      - { name: BoughL, cyl: [68, 34, 720], at: [-240, 1480, 60], rz: 52, mat: bark }
      - { name: BoughR, cyl: [68, 34, 720], at: [240, 1620, -60], rz: -52, mat: bark }
      # Lower golden-angle (137.508 deg) phyllotaxis foliage whorl
      - repeat: { mode: phyllotaxis, count: 10, r: 620, angleDeg: 137.508, at: [0, 1280, 0] }
        solid:
          name: LowerWhorlTuft
          mat: pine
          segs: 7
          revolve: [[0, 0], [360, 40], [280, 260], [120, 480], [0, 580]]
      # Mid golden-angle phyllotaxis foliage whorl
      - repeat: { mode: phyllotaxis, count: 8, r: 440, angleDeg: 137.508, at: [0, 1920, 0] }
        solid:
          name: MidWhorlTuft
          mat: pineBright
          segs: 7
          revolve: [[0, 0], [310, 35], [230, 240], [95, 450], [0, 540]]
      # Upper crown spire + phyllotaxis whorl
      - repeat: { mode: phyllotaxis, count: 5, r: 240, angleDeg: 137.508, at: [0, 2520, 0] }
        solid:
          name: UpperWhorlTuft
          mat: pine
          segs: 7
          revolve: [[0, 0], [230, 30], [160, 220], [60, 420], [0, 500]]
      - name: LeaderSpire
        mat: pineBright
        segs: 8
        at: [0, 2860, 0]
        revolve: [[0, 0], [240, 30], [140, 280], [0, 620]]
`;

export const PROTOTYPE_RECIPES = [
  { slug: "01_fastback_coupe_car", domain: "car", format: "YAML", source: CAR_YAML_RECIPE },
  { slug: "02_pewpew_recoil_launcher", domain: "launcher", format: "JSON", source: LAUNCHER_JSON_RECIPE },
  { slug: "03_marina_cabin_cruiser_boat", domain: "boat", format: "YAML", source: BOAT_YAML_RECIPE },
  { slug: "04_scout_heli_rotorcraft", domain: "heli", format: "K3-DSL", source: buildScoutHeliWithK3 },
  { slug: "05_roadside_junk_dumpster_prop", domain: "junk", format: "JSON", source: JUNK_JSON_RECIPE },
  { slug: "06_phyllotaxis_tapered_pine_tree", domain: "foliage", format: "YAML", source: FOLIAGE_YAML_RECIPE },
];

// ============================================================================
// 6. Full Topological, Physics & `loadKhrGlb` Verifier
// ============================================================================

function computeConnectedIslands(boxes, names, tolM = 0.004) {
  const n = boxes.length;
  if (n <= 1) return { count: n, groups: [] };
  const parent = Array.from({ length: n }, (_, i) => i);
  const find = (x) => (parent[x] === x ? x : (parent[x] = find(parent[x])));
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      const a = boxes[i];
      const b = boxes[j];
      if (
        a.min.x <= b.max.x + tolM && a.max.x >= b.min.x - tolM &&
        a.min.y <= b.max.y + tolM && a.max.y >= b.min.y - tolM &&
        a.min.z <= b.max.z + tolM && a.max.z >= b.min.z - tolM
      ) {
        const ra = find(i);
        const rb = find(j);
        if (ra !== rb) parent[rb] = ra;
      }
    }
  }
  const byRoot = new Map();
  for (let i = 0; i < n; i++) {
    const r = find(i);
    if (!byRoot.has(r)) byRoot.set(r, []);
    byRoot.get(r).push(names[i]);
  }
  return { count: byRoot.size, groups: [...byRoot.values()] };
}

function collectAxisAlignedFaces(mesh, meshIdx, buckets) {
  const pos = mesh.geometry.getAttribute("position");
  const idx = mesh.geometry.index;
  if (!pos) return;
  const count = idx ? idx.count : pos.count;
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  const ab = new THREE.Vector3(), ac = new THREE.Vector3(), n = new THREE.Vector3();
  for (let i = 0; i + 2 < count; i += 3) {
    const ia = idx ? idx.getX(i) : i;
    const ib = idx ? idx.getX(i + 1) : i + 1;
    const ic = idx ? idx.getX(i + 2) : i + 2;
    a.fromBufferAttribute(pos, ia).applyMatrix4(mesh.matrixWorld);
    b.fromBufferAttribute(pos, ib).applyMatrix4(mesh.matrixWorld);
    c.fromBufferAttribute(pos, ic).applyMatrix4(mesh.matrixWorld);
    ab.subVectors(b, a);
    ac.subVectors(c, a);
    n.crossVectors(ab, ac);
    const len = n.length();
    if (len < 1e-9) continue;
    n.divideScalar(len);
    let axis = -1, sign = 0;
    if (Math.abs(n.x) > 0.999) { axis = 0; sign = Math.sign(n.x); }
    else if (Math.abs(n.y) > 0.999) { axis = 1; sign = Math.sign(n.y); }
    else if (Math.abs(n.z) > 0.999) { axis = 2; sign = Math.sign(n.z); }
    if (axis < 0) continue;
    const coord = axis === 0 ? a.x : axis === 1 ? a.y : a.z;
    const key = `${axis}:${sign}:${Math.round(coord * 1000)}`;
    const patch = {
      meshIdx,
      meshName: mesh.name,
      minX: Math.min(a.x, b.x, c.x), maxX: Math.max(a.x, b.x, c.x),
      minY: Math.min(a.y, b.y, c.y), maxY: Math.max(a.y, b.y, c.y),
      minZ: Math.min(a.z, b.z, c.z), maxZ: Math.max(a.z, b.z, c.z),
    };
    const list = buckets.get(key);
    if (list) list.push(patch);
    else buckets.set(key, [patch]);
  }
}

function detectCoplanarZFights(buckets) {
  const seenPairs = new Set();
  const issues = [];
  for (const [, patches] of buckets) {
    if (patches.length < 2) continue;
    for (let i = 0; i < patches.length; i++) {
      for (let j = i + 1; j < patches.length; j++) {
        const A = patches[i], B = patches[j];
        if (A.meshIdx === B.meshIdx) continue;
        const pairKey = A.meshIdx < B.meshIdx ? `${A.meshIdx}:${B.meshIdx}` : `${B.meshIdx}:${A.meshIdx}`;
        if (seenPairs.has(pairKey)) continue;
        const ox = Math.min(A.maxX, B.maxX) - Math.max(A.minX, B.minX);
        const oy = Math.min(A.maxY, B.maxY) - Math.max(A.minY, B.minY);
        const oz = Math.min(A.maxZ, B.maxZ) - Math.max(A.minZ, B.minZ);
        const spans = [ox, oy, oz].sort((x, y) => x - y);
        if (spans[0] >= -0.001 && spans[1] > 0.015 && spans[2] > 0.015) {
          seenPairs.add(pairKey);
          issues.push(`coplanar_z_fight:${A.meshName}<->${B.meshName}`);
        }
      }
    }
  }
  return issues;
}

export async function verifyCompiledPrototype(slug, compiled, glbBytes) {
  const issues = [];
  compiled.scene.updateMatrixWorld(true);

  let triangles = 0;
  let visualMeshes = 0;
  const meshBoxes = [];
  const meshNames = [];
  const zFightBuckets = new Map();
  const totalBox = new THREE.Box3();
  const seenNames = new Set();

  compiled.scene.traverse((obj) => {
    if (obj.name) {
      if (seenNames.has(obj.name)) issues.push(`duplicate_node_name:${obj.name}`);
      seenNames.add(obj.name);
    }
    if (
      Math.abs(obj.scale.x - 1) > 1e-6 ||
      Math.abs(obj.scale.y - 1) > 1e-6 ||
      Math.abs(obj.scale.z - 1) > 1e-6
    ) {
      issues.push(`non_unit_scale:${obj.name}`);
    }
    if (!obj.isMesh || !obj.geometry || obj.userData?.khrColliderOnly) return;
    const mIdx = visualMeshes++;
    const diag = analyzeGeometry(obj.geometry);
    triangles += diag.triangleCount;
    if (!diag.finite) issues.push(`non_finite:${obj.name}`);
    if (diag.signedVolume <= 1e-12) issues.push(`non_positive_volume:${obj.name}`);
    if (diag.boundaryEdgeKeys.length > 0) issues.push(`open_boundary:${obj.name}(${diag.boundaryEdgeKeys.length})`);
    if (diag.nonManifoldEdgeKeys.length > 0) issues.push(`non_manifold:${obj.name}(${diag.nonManifoldEdgeKeys.length})`);

    collectAxisAlignedFaces(obj, mIdx, zFightBuckets);

    if (!obj.geometry.boundingBox) obj.geometry.computeBoundingBox();
    const wb = obj.geometry.boundingBox.clone().applyMatrix4(obj.matrixWorld);
    meshBoxes.push(wb);
    meshNames.push(obj.name || `mesh_${visualMeshes}`);
    totalBox.union(wb);
  });

  issues.push(...detectCoplanarZFights(zFightBuckets));

  const sizeM = totalBox.getSize(new THREE.Vector3());
  const boundsMm = [
    Math.round(sizeM.x * 1000),
    Math.round(sizeM.y * 1000),
    Math.round(sizeM.z * 1000),
  ];
  const minYMm = Number((totalBox.min.y * 1000).toFixed(2));
  if (Math.abs(minYMm) > 1.5) issues.push(`grounding_error:minY=${minYMm}mm`);
  if (triangles > 12000) issues.push(`tri_budget_exceeded:${triangles}`);

  const islands = computeConnectedIslands(meshBoxes, meshNames, 0.004);
  const islandCount = islands.count;
  if (islandCount !== 1) {
    const detached = islands.groups.slice(1).map((g) => g.join("+")).join(" | ");
    issues.push(`floating_islands:${islandCount}[${detached}]`);
  }

  // Full binary GLB round-trip through `@khr3/core@0.30.0` `loadKhrGlb`
  const tLoad0 = performance.now();
  const loaded = await loadKhrGlb(new Uint8Array(glbBytes));
  const loadMs = Number((performance.now() - tLoad0).toFixed(3));

  const colliderBreakdown = {
    box: 0,
    sphere: 0,
    cylinder: 0,
    taperedCylinder: 0,
    capsule: 0,
    taperedCapsule: 0,
    convexHull: 0,
    trimesh: 0,
  };
  let totalColliders = 0;

  for (const body of loaded.bodies) {
    if (body.colliders.length === 0) {
      issues.push(`body_missing_colliders:${body.object.name}`);
    }
    for (const col of body.colliders) {
      totalColliders++;
      const geo = col.data.geometry;
      if (geo.shape !== undefined) {
        const sh = loaded.shapes?.[geo.shape];
        if (!sh) {
          issues.push(`missing_implicit_shape:${geo.shape}`);
        } else if (sh.type === "box") {
          colliderBreakdown.box++;
        } else if (sh.type === "sphere") {
          colliderBreakdown.sphere++;
        } else if (sh.type === "cylinder") {
          const rt = sh.cylinder?.radiusTop ?? 0;
          const rb = sh.cylinder?.radiusBottom ?? 0;
          if (Math.abs(rt - rb) > 1e-6) colliderBreakdown.taperedCylinder++;
          else colliderBreakdown.cylinder++;
        } else if (sh.type === "capsule") {
          const rt = sh.capsule?.radiusTop ?? 0;
          const rb = sh.capsule?.radiusBottom ?? 0;
          if (Math.abs(rt - rb) > 1e-6) colliderBreakdown.taperedCapsule++;
          else colliderBreakdown.capsule++;
        }
      } else {
        if (geo.convexHull === true) {
          colliderBreakdown.convexHull++;
        } else {
          colliderBreakdown.trimesh++;
          issues.push(`trimesh_forbidden:${col.name}`);
        }
        const extracted = extractColliderBuffers(col, loaded);
        if (typeof extracted === "string") {
          issues.push(`collider_buffer_error:${col.name}:${extracted}`);
        }
      }
    }
  }

  // Verify embedded KhrCadDocument round-tripped in scene.userData.khrCad
  if (!loaded.scene.userData?.khrCad?.document?.name) {
    issues.push("missing_embedded_khrCad_document");
  }

  return {
    ok: issues.length === 0,
    loadMs,
    triangles,
    visualMeshes,
    bodies: loaded.bodies.length,
    colliders: totalColliders,
    colliderBreakdown,
    joints: loaded.joints.length,
    breakaways: compiled.breakaways.length,
    boundsMm,
    minYMm,
    islandCount,
    extensionsUsed: loaded.parser?.json?.extensionsUsed ?? [],
    issues,
  };
}

// ============================================================================
// 7. CLI Benchmark Runner
// ============================================================================

async function runPrototypeSuite() {
  await fs.mkdir(PROTO_GLB_DIR, { recursive: true });

  // Warm V8 JIT across parser + compiler once so measured timings reflect steady-state Node
  for (const item of PROTOTYPE_RECIPES) {
    const raw = typeof item.source === "function" ? item.source() : item.source;
    compileKolmoRecipe(raw);
  }

  const receipts = [];
  console.log("=== Kolmogorov Polyglot Recipe -> @khr3/cad@0.30.0 Prototype Suite ===");

  for (const item of PROTOTYPE_RECIPES) {
    const rawInput = typeof item.source === "function" ? item.source() : item.source;
    // Measure steady-state median over 11 runs (eliminating single-run V8 GC spikes)
    const lowerSamples = [];
    const cadSamples = [];
    let cadDoc;
    let compiled;
    for (let k = 0; k < 11; k++) {
      const s0 = performance.now();
      const parsed = parseKolmoRecipe(rawInput);
      cadDoc = lowerKolmoRecipe(parsed);
      const s1 = performance.now();
      compiled = compileCadDocument(cadDoc);
      const s2 = performance.now();
      lowerSamples.push(s1 - s0);
      cadSamples.push(s2 - s1);
    }
    lowerSamples.sort((a, b) => a - b);
    cadSamples.sort((a, b) => a - b);
    const mid = Math.floor(lowerSamples.length / 2);

    const tExport0 = performance.now();
    const glbAb = await compiled.toGlb(true);
    const tExport = performance.now();

    const glbBytes = new Uint8Array(glbAb);
    const glbPath = path.join(PROTO_GLB_DIR, `${item.slug}.glb`);
    await fs.writeFile(glbPath, glbBytes);

    const check = await verifyCompiledPrototype(item.slug, compiled, glbBytes);

    const lowerMs = Number(lowerSamples[mid].toFixed(3));
    const compileCadMs = Number(cadSamples[mid].toFixed(3));
    const totalCompileMs = Number((lowerMs + compileCadMs).toFixed(3));
    const glbExportMs = Number((tExport - tExport0).toFixed(3));

    const sourceChars =
      typeof item.source === "string"
        ? item.source.trim().length
        : JSON.stringify(rawInput).length;
    const cadJsonChars = JSON.stringify(cadDoc).length;

    const receipt = {
      slug: item.slug,
      domain: item.domain,
      format: item.format,
      glbPath,
      glbBytes: glbBytes.byteLength,
      lowerMs,
      compileCadMs,
      totalCompileMs,
      glbExportMs,
      loadRoundtripMs: check.loadMs,
      triangles: check.triangles,
      visualMeshes: check.visualMeshes,
      bodies: check.bodies,
      colliders: check.colliders,
      colliderBreakdown: check.colliderBreakdown,
      joints: check.joints,
      breakaways: check.breakaways,
      boundsMm: check.boundsMm,
      minYMm: check.minYMm,
      islandCount: check.islandCount,
      extensionsUsed: check.extensionsUsed,
      sourceChars,
      cadJsonChars,
      ok: check.ok,
      issues: check.issues,
    };
    receipts.push(receipt);

    console.log(
      `[${receipt.ok ? "PASS" : "FAIL"}] ${receipt.slug}.glb (${receipt.format}) | ` +
        `compile=${receipt.totalCompileMs} ms (lower=${receipt.lowerMs} + cad=${receipt.compileCadMs}), ` +
        `export=${receipt.glbExportMs} ms, load=${receipt.loadRoundtripMs} ms | ` +
        `${(receipt.glbBytes / 1024).toFixed(1)} KB | ${receipt.triangles} tris | ` +
        `${receipt.bodies} bodies, ${receipt.colliders} cols, ${receipt.joints} joints (${receipt.breakaways} breakaway) | ` +
        `minY=${receipt.minYMm} mm, bounds=${receipt.boundsMm.join("x")} mm`,
    );
    if (!receipt.ok) {
      console.error("  ISSUES:", receipt.issues);
    }
  }

  const receiptsPath = path.join(PROTO_GLB_DIR, "benchmark_receipts.json");
  await fs.writeFile(receiptsPath, JSON.stringify(receipts, null, 2), "utf8");
  console.log(`\nWrote 6 .glb prototypes + ${receiptsPath}`);

  const failed = receipts.filter((r) => !r.ok);
  if (failed.length > 0) {
    process.exitCode = 1;
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  const args = process.argv.slice(2);
  if (args[0] === "--compile" && args[1]) {
    const srcPath = path.resolve(args[1]);
    const outPath = args[2]
      ? path.resolve(args[2])
      : path.join(PROTO_GLB_DIR, `${path.basename(srcPath, path.extname(srcPath))}.glb`);
    const text = await fs.readFile(srcPath, "utf8");
    const t0 = performance.now();
    const compiled = compileKolmoRecipe(text);
    const compileMs = Number((performance.now() - t0).toFixed(3));
    const glbAb = await compiled.toGlb(true);
    await fs.mkdir(path.dirname(outPath), { recursive: true });
    await fs.writeFile(outPath, new Uint8Array(glbAb));
    const check = await verifyCompiledPrototype(path.basename(outPath), compiled, new Uint8Array(glbAb));
    console.log(JSON.stringify({ outPath, compileMs, bytes: glbAb.byteLength, ...check }, null, 2));
    process.exitCode = check.ok ? 0 : 1;
  } else {
    await runPrototypeSuite();
  }
}
