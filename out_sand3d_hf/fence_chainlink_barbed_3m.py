"""High-security 3000mm chainlink fence topped with outward-angled barbed-wire extension arms at z=0 (3000x480x2650mm). Galvanized steel posts (d=76, z=0..2200 at x=+-1462), top/mid/bottom rails, 16mm diagonal diamond-mesh bars, plus 45-deg cranked steel extension brackets (z=2200..2650) stringing three horizontal barbed steel wire strands studded with chunky 24mm faceted barb diamond knots every 250mm. Materials: concrete, steel, brushed_steel."""
import math

import sand3d as s3d

H_POST = 2200
POST_X = 1462
CONCRETE = ("concrete", "#8d8a80")
STEEL = ("steel", "#5b6570")
WIRE = ("brushed_steel", "#9aa2ab")


def _zaxis(rx, ry, rz):
    """World direction of local +Z under sand3d's Rz@Ry@Rx euler placement."""
    sx, cx = math.sin(math.radians(rx)), math.cos(math.radians(rx))
    sy, cy = math.sin(math.radians(ry)), math.cos(math.radians(ry))
    sz, cz = math.sin(math.radians(rz)), math.cos(math.radians(rz))
    v = (cx * sy, -sx, cx * cy)
    return (v[0] * cz - v[1] * sz, v[0] * sz + v[1] * cz, v[2])


def _cbox(name, w, d, h, x, y, z, mat, rx=0.0, ry=0.0, rz=0.0):
    """Box whose rotated solid is CENTERED on (x, y, z) (frame origin is at the
    base of the local Z extent, so back off along the rotated +Z axis)."""
    v = _zaxis(rx, ry, rz)
    ob = s3d.box(name, w, d, h)
    ob = s3d.at(ob, rx=rx, ry=ry, rz=rz)
    ob = s3d.at(ob, x=x - v[0] * h / 2, y=y - v[1] * h / 2, z=z - v[2] * h / 2)
    return s3d.material(ob, *mat)


def _bar(name, p0, p1, size, mat):
    dx, dy, dz = (p1[i] - p0[i] for i in range(3))
    ln = math.sqrt(dx * dx + dy * dy + dz * dz)
    ry = -math.degrees(math.asin(dz / ln))
    rz = math.degrees(math.atan2(dy, dx))
    return _cbox(name, round(ln), size, size,
                 (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2,
                 mat, ry=ry, rz=rz)


def build():
    parts = []

    # Galvanized posts on concrete collars; collars define the exact +-1500 X faces.
    for tag, sx in (("l", -1), ("r", 1)):
        with s3d.facets(10):
            post = s3d.at(s3d.cylinder(f"fence_post_{tag}", 76, H_POST - 10), x=sx * POST_X, z=10)
        parts.append(s3d.material(post, *STEEL))
        collar = s3d.at(s3d.box(f"post_collar_{tag}", 220, 160, 130), x=sx * 1390, z=0)
        parts.append(s3d.material(collar, *CONCRETE))

    # Top / mid / bottom rails spanning between the posts.
    for rtag, zc, hh in (("bot", 110, 60), ("mid", 1130, 40), ("top", 2110, 60)):
        rail = s3d.at(s3d.box(f"rail_{rtag}", 2 * POST_X, 40, hh), z=zc - hh / 2)
        parts.append(s3d.material(rail, *STEEL))

    # 16mm diagonal diamond-mesh bars, woven with slight per-bar depth offsets.
    x0, x1, z0, z1 = -1424, 1424, 110, 2110
    idx = 0
    b = z0 - x1
    while b < z1 - x0:
        lo, hi = max(x0, z0 - b), min(x1, z1 - b)
        if hi - lo > 80:
            yo = idx * 0.72 - 8.0
            parts.append(_bar(f"mesh_a_{idx}", (lo, yo, lo + b), (hi, yo, hi + b), 16, STEEL))
            idx += 1
        b += 440
    b = z0 + x0
    while b < z1 + x1:
        lo, hi = max(x0, b - z1), min(x1, b - z0)
        if hi - lo > 80:
            yo = idx * 0.72 - 8.0
            parts.append(_bar(f"mesh_b_{idx}", (lo, yo, b - lo), (hi, yo, b - hi), 16, STEEL))
            idx += 1
        b += 440

    # 45-deg cranked extension arms rising from the post tops; each arm is
    # measured and trimmed so its outer corner defines y=-400 / z=2650 exactly
    # (collar face y=+80 completes the 480mm depth).
    shift_y = shift_z = 0.0
    for tag, sx in (("l", -1), ("r", 1)):
        arm = s3d.box(f"barb_arm_{tag}", 56, 56, 600)
        arm = s3d.at(arm, ry=45.0, rz=-90.0)
        arm = s3d.at(arm, x=sx * POST_X, y=44.0, z=2180.0)
        y_lo = s3d.bbox(arm, "-Y").origin[1]
        z_hi = s3d.bbox(arm, "+Z").origin[2]
        shift_y, shift_z = -400.0 - y_lo, 2650.0 - z_hi
        arm = s3d.at(arm, y=44.0 + shift_y, z=2180.0 + shift_z)
        parts.append(s3d.material(arm, *STEEL))

    # Three barbed wire strands riding the arms, with chunky faceted barb knots.
    with s3d.facets(6):
        for k, s_along in enumerate((200.0, 350.0, 500.0)):
            wy = 44.0 + shift_y - s_along * 0.7071
            wz = 2180.0 + shift_z + s_along * 0.7071
            strand = s3d.at(s3d.cylinder(f"barb_strand_{k}", 10, 2 * POST_X), x=-POST_X, y=wy, z=wz, ry=90)
            parts.append(s3d.material(strand, *WIRE))
            xb = -1250
            while xb <= 1251:
                parts.append(_cbox(f"barb_knot_{k}_{int(xb)}", 24, 24, 24, xb, wy, wz, WIRE, ry=45, rz=45))
                xb += 250

    return s3d.assembly("fence_chainlink_barbed_3m", *parts)
