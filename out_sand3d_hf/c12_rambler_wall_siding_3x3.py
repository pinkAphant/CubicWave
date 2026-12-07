"""C12 3000x220x3000 mm contemporary American rambler exterior wall seated at z=0: 200 mm core with 500 mm lower `concrete` (#868885) foundation skirt, 10 stepped overlapping horizontal muted sage `pine` (#95a193) lap siding courses on the -Y exterior face, crisp white `birch` (#f2efe8) top frieze board, and smooth off-white `ceramic` (#efece4) interior wall face with `birch` baseboard."""
import sand3d as s3d

W, T, H = 3000, 220, 3000

CONCRETE = ("concrete", "#868885")
SAGE = ("pine", "#95a193")
WHITE = ("birch", "#f2efe8")
CERAMIC = ("ceramic", "#efece4")


def _sage_course(n, z0, h):
    """One stepped overlapping horizontal muted sage lap siding course on the -Y exterior face."""
    n = str(n)
    w0, w1 = 1000, 1800
    t0, t1 = 40, 220
    z1 = z0 + h
    parts = []
    for i, (w, t) in enumerate(((w0, t0), (w1, t1))):
        part = s3d.material(s3d.at(s3d.box(f"sage_course_{n}_part_{i + 1}", w, t, h),
                                   y=-110 - t / 2, z=z0), *SAGE)
        parts.append(part)
    return s3d.group(f"sage_course_{n}", *parts)


def build():
    foundation_skirt = s3d.material(s3d.at(s3d.box("foundation_skirt", W, T, 500), z=0), *CONCRETE)
    core_wall = s3d.material(s3d.at(s3d.box("core_wall", W, 160, H - 500), y=30, z=500), *CONCRETE)
    interior_baseboard = s3d.material(s3d.at(s3d.box("interior_baseboard", W, 20, 180), y=10, z=500), *WHITE)
    top_frieze = s3d.material(s3d.at(s3d.box("top_frieze", W, 20, 180), y=10, z=H - 180), *WHITE)
    interior_wall = s3d.material(s3d.at(s3d.box("interior_wall", W, 20, H - 500), y=10, z=500), *CERAMIC)
    courses = [_sage_course(i + 1, 500 + i * 230, 230) for i in range(10)]
    return s3d.assembly("c12_rambler_wall_siding_3x3", foundation_skirt, core_wall, interior_baseboard, top_frieze, interior_wall, *courses)
