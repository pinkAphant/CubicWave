"""C12 30-degree angled chainlink fence bend matching the C12 30-deg yaw grid at z=0 (2898x860x2200mm). Central heavy pivot steel post (d=90, z=0..2200) joining two 1500mm steel-framed chainlink wings angled at 150 deg (30 deg turn from straight) with top/bottom tubular rails, tension bands, and 16mm diagonal steel lattice bars. Materials: concrete, steel."""
import math

import sand3d as s3d

H = 2200
CONCRETE = ("concrete", "#8d8a80")
STEEL = ("steel", "#5b6570")


def _zaxis(rx, ry, rz):
    sx, cx = math.sin(math.radians(rx)), math.cos(math.radians(rx))
    sy, cy = math.sin(math.radians(ry)), math.cos(math.radians(ry))
    sz, cz = math.sin(math.radians(rz)), math.cos(math.radians(rz))
    v = (cx * sy, -sx, cx * cy)
    return (v[0] * cz - v[1] * sz, v[0] * sz + v[1] * cz, v[2])


def _cbox(name, w, d, h, x, y, z, mat, rx=0.0, ry=0.0, rz=0.0):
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


def _solve_east_wing():
    """Wing yaw so the rotated 60mm rail-end corners land exactly on x=1449, y=775."""
    theta = 27.5
    for _ in range(30):
        th = math.radians(theta)
        c, s = math.cos(th), math.sin(th)
        xe = (1449.0 - 30.0 * s) / c
        theta += (775.0 - (xe * s + 30.0 * c)) * 0.03
    th = math.radians(theta)
    return th, (1449.0 - 30.0 * math.sin(th)) / math.cos(th)


def build():
    th, xe_e = _solve_east_wing()
    parts = []

    # Central heavy pivot post on a round concrete collar.
    with s3d.facets(12):
        collar = s3d.at(s3d.cylinder("pivot_collar", 170, 160), z=0)
        post = s3d.at(s3d.cylinder("pivot_post", 90, H - 10), z=10)
    with s3d.facets(8):
        cap = s3d.at(s3d.sphere("pivot_cap", 110), z=2090)
    parts.append(s3d.material(collar, *CONCRETE))
    parts.append(s3d.material(post, *STEEL))
    parts.append(s3d.material(cap, *STEEL))

    # East wing turned ~27.5 deg off the grid line (150-deg interior bend);
    # west wing is the straight continuation along -X.
    wings = (
        ("east", math.cos(th), math.sin(th), xe_e),
        ("west", -1.0, 0.0, 1449.0),
    )
    for wtag, dc, ds, xe in wings:
        def pt(s_along, z, o=0.0, _dc=dc, _ds=ds):
            # o = offset along the wing-plane normal (-ds, dc)
            return (s_along * _dc - o * _ds, s_along * _ds + o * _dc, z)

        for rtag, zc in (("bot", 150), ("top", 2110)):
            parts.append(_bar(f"rail_{wtag}_{rtag}", pt(30, zc), pt(xe, zc), 60, STEEL))
        parts.append(_bar(f"end_stile_{wtag}", pt(xe - 40, 20), pt(xe - 40, H - 20), 52, STEEL))
        # 16mm diagonal lattice bars woven with slight per-bar normal offsets.
        s0, s1, z0, z1 = 90, xe - 60, 150, 2110
        idx = 0
        b = z0 - s1
        while b < z1 - s0:
            lo, hi = max(s0, z0 - b), min(s1, z1 - b)
            if hi - lo > 60:
                o = idx * 0.75 - 9.0
                parts.append(_bar(f"lattice_a_{wtag}_{idx}", pt(lo, lo + b, o), pt(hi, hi + b, o), 16, STEEL))
                idx += 1
            b += 320
        b = z0 + s0
        while b < z1 + s1:
            lo, hi = max(s0, b - z1), min(s1, b - z0)
            if hi - lo > 60:
                o = idx * 0.75 - 9.0
                parts.append(_bar(f"lattice_b_{wtag}_{idx}", pt(lo, b - lo, o), pt(hi, b - hi, o), 16, STEEL))
                idx += 1
            b += 320
        # Tension band clamping the wing rails to the pivot post.
        with s3d.facets(8):
            band = s3d.at(s3d.cylinder(f"tension_band_{wtag}", 112, 40), z=200 if wtag == "east" else 2040)
        parts.append(s3d.material(band, *STEEL))

    return s3d.assembly("fence_chainlink_angled_30", *parts)
