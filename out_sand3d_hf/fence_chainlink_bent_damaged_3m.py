"""Rammed & bent 3000mm chainlink fence section for gritty alleys and highway crash sites at z=0 (3000x820x2120mm). Left post stands straight at x=-1462 while center-right post leans 22 deg backward along -Y out of a cracked concrete collar; top rail snaps and kinks downward near x=+200, with warped sagging steel diamond-mesh lattice bars bent inward so cars or players visually read a fresh vehicle impact. Materials: concrete, steel, painted_metal."""
import math

import sand3d as s3d

H = 2120
CONCRETE = ("concrete", "#8d8a80")
STEEL = ("steel", "#5b6570")
GALV = ("painted_metal", "#7c8b7a")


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


def _warp(x):
    """Inward (+Y) impact bow of the mesh surface, hinging near x=+200."""
    if x <= 200:
        return 0.0
    return 338.0 * (((x - 200.0) / 1300.0) ** 1.2)


def _sag(x):
    """Downward sag of the mesh past the kink."""
    if x <= 200:
        return 0.0
    return 300.0 * (((x - 200.0) / 1300.0) ** 1.5)


def build():
    parts = []

    # Left post stands straight; X envelope is -1500 .. +1500 via posts and rails.
    with s3d.facets(10):
        post_l = s3d.at(s3d.cylinder("post_left", 76, H - 10), x=-1462, z=10)
    parts.append(s3d.material(post_l, *STEEL))
    collar_l = s3d.at(s3d.box("collar_left", 220, 220, 130), x=-1385, z=0)
    parts.append(s3d.material(collar_l, *CONCRETE))

    # Center-right post leaning 22 deg backward along -Y out of its cracked collar
    # (placed after the mesh so the Y envelope closes exactly at 820mm).
    collar_r = s3d.at(s3d.box("collar_right_cracked", 200, 200, 150), x=1100, z=0)
    collar_r = s3d.cut(collar_r, s3d.at(s3d.box("crack_tool", 60, 300, 90), x=1180, y=-80, z=110, rz=30))
    parts.append(s3d.material(collar_r, *CONCRETE))
    # Spalled concrete chunk tumbled against the collar (tilted, no floor plane).
    chunk = _cbox("collar_spall_chunk", 110, 90, 70, 1150, -75, 55, CONCRETE, rx=12, rz=25)
    parts.append(chunk)

    # Bottom rail straight; top rail snapped at x=+200 and kinked down to the right.
    parts.append(_bar("rail_bottom", (-1497, 0, 110), (1500, 0, 110), 60, STEEL))
    parts.append(_bar("rail_top_left", (-1497, 0, 2030), (200, 0, 2030), 60, STEEL))
    parts.append(_bar("rail_top_kinked", (180, 0, 2035), (1484, _warp(1484) * 0.4, 1745), 60, STEEL))
    # Torn stub of rail sagging below the kink.
    parts.append(_bar("rail_torn_stub", (240, 10, 1990), (760, _warp(760), 1700), 40, STEEL))

    # Warped diamond-mesh lattice: bars follow the bowed, sagging impact surface,
    # woven with slight per-bar depth offsets so no two share a plane.
    x0, x1, z0, z1 = -1424, 1462, 110, 2030
    idx = 0
    y_max = 0.0
    b = z0 - x1
    while b < z1 - x0:
        lo, hi = max(x0, z0 - b), min(x1, z1 - b)
        if hi - lo > 80:
            yo = idx * 0.72 - 8.0
            bar = _bar(
                f"mesh_a_{idx}",
                (lo, _warp(lo) + yo, max(60.0, lo + b - _sag(lo))),
                (hi, _warp(hi) + yo, max(60.0, hi + b - _sag(hi))), 16, STEEL)
            parts.append(bar)
            y_max = max(y_max, s3d.bbox(bar, "+Y").origin[1])
            idx += 1
        b += 320
    b = z0 + x0
    while b < z1 + x1:
        lo, hi = max(x0, b - z1), min(x1, b - z0)
        if hi - lo > 80:
            yo = idx * 0.72 - 8.0
            bar = _bar(
                f"mesh_b_{idx}",
                (lo, _warp(lo) + yo, max(60.0, b - lo - _sag(lo))),
                (hi, _warp(hi) + yo, max(60.0, b - hi - _sag(hi))), 16, STEEL)
            parts.append(bar)
            y_max = max(y_max, s3d.bbox(bar, "+Y").origin[1])
            idx += 1
        b += 320

    # Leaning post shifted so the total depth closes exactly at 820mm.
    with s3d.facets(10):
        post_r = s3d.at(s3d.cylinder("post_right_leaning", 76, 1150), rx=22.0)
    post_r = s3d.at(post_r, x=1100, y=0, z=26)
    y_lo = s3d.bbox(post_r, "-Y").origin[1]
    post_r = s3d.at(post_r, y=(y_max - 820.0) - y_lo)
    parts.append(s3d.material(post_r, *GALV))

    return s3d.assembly("fence_chainlink_bent_damaged_3m", *parts)
