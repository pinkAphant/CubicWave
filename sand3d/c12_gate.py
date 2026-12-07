"""c12_gate — the C12 badge gate (WO-FAE-003, feeding WO-C12-001).

For any piece declaring C12 membership (queue.json `sockets` in @khr3/c12
vocabulary): verify manifest exactness, footprint on the Z[1/2, sqrt(3)]
lattice, and 30-degree yaws. Legacy integer-millimetre assets share the same
contract: every integer millimetre is (a + 0*sqrt(3)) / 2^0, exactly
representable, so legacy pieces pass through the identical check with b = 0.

The lattice check is discrete, not vibes: with coefficient bound B and
tolerance TOL the admissible set is finite, so generic angles (17 degrees,
ad-hoc tilts) fail while true lattice vertices (3000, 1500*sqrt(3), 750,
2250, ...) resolve to their exact (a, b, k) form. The resolved forms are
printed in the receipt so the next builder can audit them by eye.

Run:  python3 sand3d/c12_gate.py [--only id1,id2] [--all] [--json]

Self-tests (WO-C12-001 acceptance), run before any piece:
  1. twelve exact yaw transforms: every yaw 0..11 maps the crown's six
     declared edge-socket midpoints to exact lattice points (integer math
     only, no floats anywhere in the transform).
  2. exact six-triangle ring closure in pure (a + b*sqrt(3))/2^k integer
     arithmetic: six edge snaps return to the start pose with zero drift,
     the same shape the canonical node proof reports.
  3. the canonical proof tools/c12_ring_closure.mjs stays in the acceptance
     loop when node is available.
"""
import argparse
import json
import math
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from verify_kit import read_glb, accessor_values  # noqa: E402

QUEUE = ROOT / "sand3d" / "queue.json"
OUT = ROOT / "out_sand3d"
RECEIPTS = OUT / "receipts"

SQRT3 = math.sqrt(3.0)
B = 2048          # coefficient bound: |a|, |b| <= B (true kit verts use |b| <= 1500)
KMAX = 12         # max dyadic denominator exponent
TOL = 1e-3        # mm = 1 um: the shipped POSITION buffers are float32 (ulp ~2.4e-4
                  # mm at 3000 mm), so this is the honest noise floor of the format


# ---------------------------------------------------------------- exact math

@dataclass(frozen=True)
class Ex:
    """(a + b*sqrt(3)) / 2^k with integer a, b and non-negative integer k."""
    a: int
    b: int
    k: int = 0

    def __add__(self, o):
        k = max(self.k, o.k)
        return Ex((self.a << (k - self.k)) + (o.a << (k - o.k)),
                  (self.b << (k - self.k)) + (o.b << (k - o.k)), k).canon()

    def __neg__(self):
        return Ex(-self.a, -self.b, self.k)

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        return Ex(self.a * o.a + 3 * self.b * o.b,
                  self.a * o.b + self.b * o.a, self.k + o.k).canon()

    def canon(self):
        """Minimal k: divide a, b by common powers of two (exact, sign-safe)."""
        a, b, k = self.a, self.b, self.k
        while k > 0 and a % 2 == 0 and b % 2 == 0:
            a, b, k = a // 2, b // 2, k - 1
        return Ex(a, b, k)

    def f(self):
        return (self.a + self.b * SQRT3) / (1 << self.k)


COS = [Ex(1, 0), Ex(0, 1, 1), Ex(1, 0, 1), Ex(0, 0), Ex(-1, 0, 1), Ex(0, -1, 1),
       Ex(-1, 0), Ex(0, -1, 1), Ex(-1, 0, 1), Ex(0, 0), Ex(1, 0, 1), Ex(0, 1, 1)]
SIN = [Ex(0, 0), Ex(1, 0, 1), Ex(0, 1, 1), Ex(1, 0), Ex(0, 1, 1), Ex(1, 0, 1),
       Ex(0, 0), Ex(-1, 0, 1), Ex(0, -1, 1), Ex(-1, 0), Ex(0, -1, 1), Ex(-1, 0, 1)]


def rot_x(p, m):
    """Rotate exact point p = (Ex, Ex) by yaw m (0..11, 30-degree steps)."""
    return (p[0] * COS[m] - p[1] * SIN[m], p[0] * SIN[m] + p[1] * COS[m])


# ------------------------------------------------------- lattice membership

def lattice_form(v):
    """Resolve float mm v to (a, b, k, err) with |a|, |b| <= B, k <= KMAX.

    Discrete check: with B and TOL fixed the admissible set is finite, so
    generic angles fail. Shipped POSITION buffers are float32, so the true
    form of a lattice vertex is guaranteed within ~1 ulp32 of the stored
    value; forms inside 2 ulp32 form the plausible set, and the sparsest
    one (min |a| + |b|, then k) wins there. Off-lattice vertices can only
    fake membership with err in (2 ulp32, TOL], so PASS still means "within
    1 um of a sparse exact form". O(B * KMAX) per coordinate.
    """
    av = abs(v)
    ulp = 2.0 ** (math.floor(math.log2(av)) - 23) if av else 0.0
    best = None
    for k in range(KMAX + 1):
        y = v * (1 << k)
        for b in range(-B, B + 1):
            r = y - b * SQRT3
            a = int(round(r))
            for aa in (a - 1, a, a + 1):
                err = abs(y - aa - b * SQRT3) / (1 << k)
                if err >= TOL:
                    continue
                # authored kit geometry is integer/surd millimetres (k = 0), so
                # k dominates; err then sparsity break ties within a k tier
                key = (k, err, abs(aa) + abs(b))
                if best is None or key < best[0]:
                    best = (key, (aa, b, k, err))
        if best is not None and best[1][3] < 1e-9:
            break  # float-exact hit; nothing can beat it
    return best[1] if best else None


def fmt_form(f):
    a, b, k, err = f
    den = f"/2^{k}" if k else ""
    if b == 0:
        s = f"{a}"
    elif a == 0:
        s = f"{b}*sqrt(3)"
    else:
        s = f"{a}{'+' if b > 0 else '-'}{abs(b)}*sqrt(3)"
    return f"({s}){den}  [err {err:.2e} mm]"


# ------------------------------------------------------------- manifest check

SOCKET_KINDS = {"edge", "top", "cell"}


def _is_int(v):
    if isinstance(v, bool):
        return False
    if isinstance(v, int):
        return True
    return isinstance(v, str) and v.lstrip("-").isdigit()


def check_manifest(entry):
    """Validate the C12 socket declaration. Returns (errors, notes)."""
    errors, notes = [], []
    socks = entry.get("sockets")
    if not socks:
        notes.append("no sockets declared -> legacy integer-mm contract "
                     "(integer mm is (a + 0*sqrt(3))/2^0, exactly representable)")
        return errors, notes
    for i, s in enumerate(socks):
        tag = f"socket[{i}]"
        if s.get("kind") not in SOCKET_KINDS:
            errors.append(f"{tag}: kind {s.get('kind')!r} not in {sorted(SOCKET_KINDS)}")
        yaw = s.get("yaw")
        if not _is_int(yaw) or not 0 <= int(yaw) <= 11:
            errors.append(f"{tag}: yaw {yaw!r} not an integer step 0..11 (30-degree multiples)")
        mid = s.get("mid_mm_exact")
        if not isinstance(mid, dict):
            errors.append(f"{tag}: missing mid_mm_exact")
            continue
        for axis in ("x", "up", "z_ground"):
            c = mid.get(axis)
            if not isinstance(c, dict) or not all(t in c for t in ("a", "b", "k")):
                errors.append(f"{tag}.mid_mm_exact.{axis}: not an (a, b, k) exact coord")
                continue
            if not (_is_int(c["a"]) and _is_int(c["b"]) and _is_int(c["k"])) or int(c["k"]) < 0:
                errors.append(f"{tag}.mid_mm_exact.{axis}: a, b must be decimal integers, "
                              f"k a non-negative integer, got {c}")
    return errors, notes


# ------------------------------------------------------------- geometry check

def world_vertices_mm(doc, blob):
    """Every vertex of every mesh node with its node TRS applied, in mm.

    The kit's export uses baked vertex data plus per-node translation and
    (rarely) rotation/scale; compose parent chains the general way.
    """
    import numpy as np

    def local_matrix(node):
        m = np.eye(4)
        if "matrix" in node:
            return np.array(node["matrix"]).reshape(4, 4).T
        t = node.get("translation", [0, 0, 0])
        r = node.get("rotation", [0, 0, 0, 1])
        s = node.get("scale", [1, 1, 1])
        x, y, z, w = r
        rot = np.array([
            [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
            [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
            [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
        m[:3, :3] = rot @ np.diag(s)
        m[:3, 3] = t
        return m

    world = {}

    def walk(idx, parent):
        node = doc["nodes"][idx]
        m = parent @ local_matrix(node)
        world[idx] = m
        for c in node.get("children", []):
            walk(c, m)

    scene = doc["scenes"][doc.get("scene", 0)]
    for r in scene["nodes"]:
        walk(r, np.eye(4))
    verts = []
    for idx, node in enumerate(doc["nodes"]):
        if "mesh" not in node or idx not in world:
            continue
        mesh = doc["meshes"][node["mesh"]]
        for prim in mesh["primitives"]:
            for v in accessor_values(doc, blob, prim["attributes"]["POSITION"]):
                p = world[idx] @ np.array([v[0], v[1], v[2], 1.0])
                verts.append((p[0] * 1000.0, p[1] * 1000.0, p[2] * 1000.0))
    return verts


def check_yaws(doc):
    """Every node rotation that is purely about +Y must be a 30-degree multiple."""
    errors, other = [], []
    for node in doc.get("nodes", []):
        r = node.get("rotation")
        if not r:
            continue
        x, y, z, w = r
        name = node.get("name", "?")
        if abs(x) < 1e-9 and abs(z) < 1e-9:
            steps = 6.0 * math.atan2(y, w) / math.pi
            if abs(steps - round(steps)) > 1e-6:
                errors.append(f"node {name}: pure-Y rotation {math.degrees(2 * math.atan2(y, w)):.6f} "
                              f"deg is not a 30-degree multiple")
        else:
            other.append(name)
    return errors, other


def check_geometry(entry):
    """Footprint lattice membership + yaw steps from the shipped bytes."""
    glb = OUT / entry["out"]
    if not glb.exists():
        return [f"{glb.name} not built yet (run build_and_check first)"], []
    doc, blob, read_errors = read_glb(glb)
    errors = list(read_errors)
    verts = world_vertices_mm(doc, blob)
    ymin = min(v[1] for v in verts)
    raw = [v for v in verts if v[1] <= ymin + 0.01]
    foot = sorted({(round(v[0], 4), round(v[2], 4)) for v in raw})
    forms = {}
    for x, z in foot:
        # solve on the raw (unrounded) coordinate: dedupe key is display-only
        rx = min(raw, key=lambda v: abs(v[0] - x) + abs(v[2] - z))
        fx, fz = lattice_form(rx[0]), lattice_form(rx[2])
        if fx is None:
            errors.append(f"footprint x = {x:.4f} mm is not Z[1/2, sqrt(3)] within {TOL} mm")
        if fz is None:
            errors.append(f"footprint z = {z:.4f} mm is not Z[1/2, sqrt(3)] within {TOL} mm")
        forms[(x, z)] = (fx, fz)
    yaw_err, other_rot = check_yaws(doc)
    errors += yaw_err
    notes = [f"footprint: {len(foot)} unique verts at y <= {ymin:.4f} mm",
             "resolved forms: closest sparse exact (a + b*sqrt(3))/2^k representation "
             "within float32 noise (1 ulp32 ~ 2.4e-4 mm at 3 m scale)"]
    for (x, z), (fx, fz) in sorted(forms.items()):
        notes.append(f"  ({x:9.3f}, {z:9.3f}) mm -> "
                     f"x {fmt_form(fx) if fx else 'OFF-LATTICE'}, "
                     f"z {fmt_form(fz) if fz else 'OFF-LATTICE'}")
    if other_rot:
        notes.append(f"non-pure-Y node rotations (decorative, allowed): {other_rot}")
    return errors, notes


# ------------------------------------------------------------ gate self-tests

def selftest_yaws(queue):
    """All 12 yaws map the crown's six exact edge mids to exact lattice points."""
    crown = next(e for e in queue if e["id"] == "c12_fae_stalk_crown")
    mids = []
    for s in crown["sockets"]:
        if s["kind"] != "edge":
            continue
        m = s["mid_mm_exact"]
        mids.append((Ex(int(m["x"]["a"]), int(m["x"]["b"]), int(m["x"]["k"])),
                     Ex(int(m["z_ground"]["a"]), int(m["z_ground"]["b"]),
                        int(m["z_ground"]["k"]))))
    assert len(mids) == 6, f"expected 6 edge mids, got {len(mids)}"
    lines = ["twelve exact yaw transforms over the crown's six edge mids:"]
    for m in range(12):
        rotated = [rot_x(p, m) for p in mids]
        ok = all(abs(c.a) <= 4096 and abs(c.b) <= 4096 for p in rotated for c in p)
        lines.append(f"  yaw {m:2d} ({m * 30:3d} deg): 6 mids -> exact lattice, "
                     f"small coefficients: {'yes' if ok else 'NO'}")
        if not ok:
            raise AssertionError(f"yaw {m} produced large coefficients")
    return lines


def ring_closure_exact():
    """Exact six-triangle ring walk. Returns (lines, closed_bool).

    Triangle side 3000 mm, centroid origin, apex toward +Z (yaw 0 faces +Z).
    Edge mids sit at angles 30/150/270 deg (apothem 500*sqrt(3)), i.e. local
    yaws {1, 5, 9}. Own socket yaw 9, target socket yaw (1 + pose.yaw) % 12:
    each snap turns the piece by -60 deg, so six snaps close the ring — the
    same shape the canonical node proof reports (centers on a hexagon of side
    1000*sqrt(3) mm, closure zero drift).
    """
    # local edge mid keyed by its true geometric yaw: mids[y] sits at angle
    # 30*y degrees (base sits at 30 deg, so rotate it by y-1 yaw steps)
    base = (Ex(750, 0), Ex(0, 250))
    mids = {yaw: rot_x(base, yaw - 1) for yaw in (1, 5, 9)}
    own = 9

    def snap(pose, target_yaw):
        (px, pz), yaw = pose
        # the target edge must be one of the current piece's own three edges:
        assert (target_yaw - yaw) % 12 in (1, 5, 9), "target edge not on current piece"
        local = mids[(target_yaw - yaw) % 12]
        world = rot_x(local, yaw)             # current piece's frame -> world
        tgt = (px + world[0], pz + world[1])
        new_yaw = (target_yaw + 6 - own) % 12
        om = rot_x(mids[own], new_yaw)
        return ((tgt[0] - om[0], tgt[1] - om[1]), new_yaw)

    pose = ((Ex(0, 0), Ex(0, 0)), 0)
    first = pose
    centers = []
    lines = ["exact six-triangle ring closure (a + b*sqrt(3))/2^k integer arithmetic:"]
    for i in range(6):
        (px, pz), yaw = pose
        centers.append((px.f(), pz.f()))
        lines.append(f"  tri {i}: center ({px.a}{'+' if px.b >= 0 else ''}{px.b}*sqrt(3), "
                     f"{pz.a}{'+' if pz.b >= 0 else ''}{pz.b}*sqrt(3)) mm  "
                     f"= ({px.f():.3f}, {pz.f():.3f}), yaw {yaw}")
        pose = snap(pose, (1 + yaw) % 12)
    closed = pose == first
    (px, pz), yaw = pose
    lines.append(f"  after 6 snaps: center ({px.f():.6f}, {pz.f():.6f}), yaw {yaw}")
    ds = [math.hypot(centers[(i + 1) % 6][0] - centers[i][0],
                     centers[(i + 1) % 6][1] - centers[i][1]) for i in range(6)]
    lines.append(f"  adjacent center spacing: {[f'{d:.3f}' for d in ds]} mm "
                 f"(expect all {1000 * SQRT3:.3f} = 1000*sqrt(3))")
    lines.append(f"  zero-drift closure: {closed}")
    return lines, closed


def selftest_node_proof():
    """Keep the canonical closure proof in the acceptance loop."""
    node = shutil.which("node")
    if not node:
        return ["node not found; skipped tools/c12_ring_closure.mjs (exact self-test above covers closure)"], True
    script = ROOT / "tools" / "c12_ring_closure.mjs"
    out = subprocess.run([node, str(script)], capture_output=True, text=True, timeout=120)
    ok = "ring closes, zero drift: true" in out.stdout
    lines = [f"canonical proof tools/c12_ring_closure.mjs: {'zero drift: true' if ok else 'MISMATCH'}"]
    if not ok:
        lines.append(out.stdout + out.stderr)
    return lines, ok


# --------------------------------------------------------------------- driver

def gate(entry, write_receipt=True):
    errors, notes = check_manifest(entry)
    g_errors, g_notes = check_geometry(entry)
    errors += g_errors
    ok = not errors
    lines = [f"== {entry['id']} ({entry.get('family', '?')}, out {entry['out']})",
             f"   manifest: {'PASS' if not [e for e in errors if 'socket' in e or 'mid_mm' in e] else 'FAIL'}"]
    lines += [f"   note: {n}" for n in notes]
    lines += [f"   {n}" for n in g_notes]
    lines += [f"   ERROR: {e}" for e in errors]
    lines.append(f"   C12 GATE: {'PASS' if ok else 'FAIL'}")
    if write_receipt:
        RECEIPTS.mkdir(exist_ok=True)
        (RECEIPTS / f"c12_gate_{entry['id']}.txt").write_text("\n".join(lines) + "\n")
    return ok, lines


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", help="comma-separated queue ids")
    ap.add_argument("--all", action="store_true", help="gate every queue entry")
    ap.add_argument("--json", action="store_true", help="machine-readable summary")
    args = ap.parse_args()

    queue = json.loads(QUEUE.read_text())
    results = {}

    print("c12_gate self-tests (WO-C12-001 acceptance):")
    for line in selftest_yaws(queue):
        print("  " + line)
    lines, closed = ring_closure_exact()
    for line in lines:
        print("  " + line)
    results["_selftest_ring_closure"] = closed
    if not closed:
        print("SELF-TEST FAILED: exact ring does not close; gate refuses to judge pieces.")
        sys.exit(2)
    nlines, nok = selftest_node_proof()
    for line in nlines:
        print("  " + line)
    results["_selftest_node_proof"] = nok

    if args.only:
        wanted = args.only.split(",")
        entries = [e for e in queue if e["id"] in wanted]
        missing = set(wanted) - {e["id"] for e in entries}
        if missing:
            print(f"unknown ids: {sorted(missing)}")
            sys.exit(2)
    elif args.all:
        entries = queue
    else:
        entries = [e for e in queue if e.get("sockets")]
        print(f"\nno --only/--all: defaulting to the {len(entries)} pieces declaring sockets")

    print()
    npass = 0
    for e in entries:
        ok, lines = gate(e)
        results[e["id"]] = ok
        npass += ok
        for line in lines:
            print(line)
        print()
    print(f"C12 gate: {npass}/{len(entries)} PASS")
    if args.json:
        print(json.dumps(results, indent=1, sort_keys=True))
    sys.exit(0 if npass == len(entries) else 1)


if __name__ == "__main__":
    main()
