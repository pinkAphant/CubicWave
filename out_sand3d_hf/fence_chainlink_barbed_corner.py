"""90-degree high-security barbed-wire chainlink corner unit at z=0 (1680x1680x2650mm). Corner steel post (d=90) and two 1500mm chainlink wings along +X and +Y with diagonal mesh bars, topped with mitered outward 45-deg extension arms carrying three parallel barbed wire strands with chunky faceted barb clusters reaching z=2650. Materials: concrete, steel."""
import math

import sand3d as s3d

H_POST = 2200
END = 1295  # end-post centers; outer faces reach 1340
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


def _arm(name, base, out_dir):
    """45-deg cranked bracket from a post top. Returns (arm, shift) where shift
    is the (dx, dy, dz) applied so the outer corner lands on the -340 / z=2650
    envelope."""
    anchor = (base[0], base[1], 2150.0)
    tip = (base[0] + out_dir[0] * 400.0, base[1] + out_dir[1] * 400.0, 2607.6)
    d = [tip[i] - anchor[i] for i in range(3)]
    ln = math.sqrt(sum(v * v for v in d))
    dirv = [v / ln for v in d]
    ry = math.degrees(math.atan2(math.hypot(dirv[0], dirv[1]), dirv[2]))
    rz = math.degrees(math.atan2(dirv[1], dirv[0]))
    arm = s3d.box(name, 56, 56, round(ln + 140))
    arm = s3d.at(arm, ry=ry, rz=rz)
    bx = [anchor[i] - dirv[i] * 70 for i in range(3)]
    arm = s3d.at(arm, x=bx[0], y=bx[1], z=bx[2])
    lo_x = s3d.bbox(arm, "-X").origin[0]
    lo_y = s3d.bbox(arm, "-Y").origin[1]
    hi_z = s3d.bbox(arm, "+Z").origin[2]
    ox = (-340.0 - lo_x) if out_dir[0] < 0 else 0.0
    oy = (-340.0 - lo_y) if out_dir[1] < 0 else 0.0
    oz = 2650.0 - hi_z
    arm = s3d.at(arm, x=bx[0] + ox, y=bx[1] + oy, z=bx[2] + oz)
    return arm, (ox, oy, oz)


def build():
    parts = []

    # Three steel posts on concrete collars: corner + both wing ends.
    posts = (("corner", 0, 0, 0, 0), ("xe", END, 0, -55, 0), ("ye", 0, END, 0, -55))
    for tag, px, py, ix, iy in posts:
        d = 90 if tag == "corner" else 76
        with s3d.facets(10):
            post = s3d.at(s3d.cylinder(f"post_{tag}", d, H_POST - 10), x=px, y=py, z=10)
        parts.append(s3d.material(post, *STEEL))
        collar = s3d.at(s3d.box(f"collar_{tag}", 200, 200, 130), x=px + ix, y=py + iy, z=0)
        parts.append(s3d.material(collar, *CONCRETE))

    # Two chainlink wings along +X and +Y with rails and woven diagonal mesh.
    for wtag, along_x in (("x", True), ("y", False)):
        def pt(s_along, z, yo, _ax=along_x):
            return (s_along, yo, z) if _ax else (yo, s_along, z)

        for rtag, zc, hh in (("bot", 110, 60), ("mid", 1130, 40), ("top", 2110, 60)):
            zoff = 0 if along_x else 4  # keep the two wings' rail planes distinct
            parts.append(_bar(f"rail_{wtag}_{rtag}", pt(0, zc + zoff, 0), pt(END, zc + zoff, 0), hh, STEEL))
        s0, s1, z0, z1 = 60, END - 50, 110, 2110
        idx = 0
        b = z0 - s1
        while b < z1 - s0:
            lo, hi = max(s0, z0 - b), min(s1, z1 - b)
            if hi - lo > 80:
                yo = idx * 0.72 - 8.0
                parts.append(_bar(f"mesh_a_{wtag}_{idx}", pt(lo, lo + b, yo), pt(hi, hi + b, yo), 16, STEEL))
                idx += 1
            b += 340
        b = z0 + s0
        while b < z1 + s1:
            lo, hi = max(s0, b - z1), min(s1, b - z0)
            if hi - lo > 80:
                yo = idx * 0.72 - 8.0
                parts.append(_bar(f"mesh_b_{wtag}_{idx}", pt(lo, b - lo, yo), pt(hi, b - hi, yo), 16, STEEL))
                idx += 1
            b += 340

    # Mitered outward 45-deg extension arms: -Y over the X wing, -X over the Y wing.
    shifts = {}
    for tag, base, out_dir in (("x_corner", (0, 0), (0, -1)), ("x_end", (END, 0), (0, -1)),
                               ("y_corner", (0, 0), (-1, 0)), ("y_end", (0, END), (-1, 0))):
        arm, shift = _arm(f"arm_{tag}", base, out_dir)
        parts.append(s3d.material(arm, *STEEL))
        shifts[tag] = shift

    # Three barbed strands per wing riding the arms, with faceted barb clusters.
    bi = 0
    with s3d.facets(6):
        for k, t in enumerate((0.35, 0.65, 0.95)):
            sh = shifts["x_corner"]
            off = t * -400.0 + sh[1]
            wz = 2150.0 + t * 457.6 + sh[2]
            strand = s3d.at(s3d.cylinder(f"strand_x_{k}", 10, END + 90), x=-45, y=off, z=wz, ry=90)
            parts.append(s3d.material(strand, *STEEL))
            xb = 40
            while xb <= END - 40:
                parts.append(_cbox(f"barb_x_{bi}", 24, 24, 24, xb, off, wz, STEEL, ry=45, rz=45))
                bi += 1
                xb += 350
        for k, t in enumerate((0.35, 0.65, 0.95)):
            sh = shifts["y_corner"]
            off = t * -400.0 + sh[0]
            wz = 2150.0 + t * 457.6 + sh[2]
            strand = s3d.at(s3d.cylinder(f"strand_y_{k}", 10, END + 90), x=off, y=-45, z=wz, rx=-90)
            parts.append(s3d.material(strand, *STEEL))
            yb = 40
            while yb <= END - 40:
                parts.append(_cbox(f"barb_y_{bi}", 24, 24, 24, off, yb, wz, STEEL, ry=45, rz=45))
                bi += 1
                yb += 350

    return s3d.assembly("fence_chainlink_barbed_corner", *parts)
