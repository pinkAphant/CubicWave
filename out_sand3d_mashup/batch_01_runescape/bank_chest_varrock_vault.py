"""Varrock heavy ironbound arched-lid bank chest (1120x620x760mm)."""
import sand3d as s3d

BODY_MAT = ('walnut', '#5A3C24')
STRAP_MAT = ('steel', '#2B2E34')
LOCK_MAT = ('brass', '#E0B94E')


def build():
    parts = []
    # Four corner feet seated at z=0
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        ft = s3d.at(s3d.box("chest_foot_%d" % i, 110, 110, 60), x=sx * 480, y=sy * 230, z=0)
        parts.append(s3d.material(ft, *STRAP_MAT))
    body_raw = s3d.at(s3d.box("chest_body_raw", 1120, 620, 471), z=60)
    cavity = s3d.at(s3d.box("chest_cavity", 1030, 530, 411), z=120)
    body = s3d.cut(body_raw, cavity)
    parts.append(s3d.material(body, *BODY_MAT))
    # Vertical reinforcing iron bands
    for i, bx in enumerate((-470, -187, 186, 470)):
        band = s3d.at(s3d.box("chest_band_%d" % i, 44, 640, 481), x=bx, z=58)
        parts.append(s3d.material(band, *STRAP_MAT))
    # Side lifting ring handles
    with s3d.facets(12):
        for i, sx in enumerate((-1, 1)):
            hdl = s3d.at(s3d.torus("side_handle_%d" % i, 120, 22), x=sx * 576, z=295, ry=90)
            parts.append(s3d.material(hdl, *STRAP_MAT))
    with s3d.facets(18):
        arch = s3d.at(s3d.cylinder("arched_lid", 620, 1120), x=-560, z=376, ry=90)
        trim_cut = s3d.at(s3d.box("arch_trim_cut", 1160, 660, 620), z=-89)
        lid = s3d.cut(arch, trim_cut)
        parts.append(s3d.material(lid, *BODY_MAT))
    # Front lock plate and padlock hasp
    plate = s3d.at(s3d.box("lock_plate", 150, 26, 180), y=-324, z=421)
    hasp = s3d.at(s3d.box("lock_hasp", 44, 34, 110), y=-334, z=481)
    parts.extend([s3d.material(plate, *LOCK_MAT), s3d.material(hasp, *STRAP_MAT)])
    return s3d.assembly("bank_chest_varrock_vault", *parts)
