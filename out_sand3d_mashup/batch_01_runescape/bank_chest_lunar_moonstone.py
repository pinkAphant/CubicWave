"""Lunar Isle pale birch and moonstone rune bank chest (1060x600x740mm)."""
import sand3d as s3d

BODY_MAT = ('birch', '#C9B79C')
STRAP_MAT = ('brushed_steel', '#9AA7BA')
LOCK_MAT = ('light', '#8CE6FF')


def build():
    parts = []
    # Four corner feet seated at z=0
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        ft = s3d.at(s3d.box("chest_foot_%d" % i, 110, 110, 60), x=sx * 450, y=sy * 220, z=0)
        parts.append(s3d.material(ft, *STRAP_MAT))
    body_raw = s3d.at(s3d.box("chest_body_raw", 1060, 600, 458), z=60)
    cavity = s3d.at(s3d.box("chest_cavity", 970, 510, 398), z=120)
    body = s3d.cut(body_raw, cavity)
    parts.append(s3d.material(body, *BODY_MAT))
    # Vertical reinforcing iron bands
    for i, bx in enumerate((-440, -177, 176, 440)):
        band = s3d.at(s3d.box("chest_band_%d" % i, 44, 620, 468), x=bx, z=58)
        parts.append(s3d.material(band, *STRAP_MAT))
    # Side lifting ring handles
    with s3d.facets(12):
        for i, sx in enumerate((-1, 1)):
            hdl = s3d.at(s3d.torus("side_handle_%d" % i, 120, 22), x=sx * 546, z=289, ry=90)
            parts.append(s3d.material(hdl, *STRAP_MAT))
    with s3d.facets(18):
        arch = s3d.at(s3d.cylinder("arched_lid", 600, 1060), x=-530, z=368, ry=90)
        trim_cut = s3d.at(s3d.box("arch_trim_cut", 1100, 640, 600), z=-82)
        lid = s3d.cut(arch, trim_cut)
        parts.append(s3d.material(lid, *BODY_MAT))
    # Front lock plate and padlock hasp
    plate = s3d.at(s3d.box("lock_plate", 150, 26, 180), y=-314, z=408)
    hasp = s3d.at(s3d.box("lock_hasp", 44, 34, 110), y=-324, z=468)
    parts.extend([s3d.material(plate, *LOCK_MAT), s3d.material(hasp, *STRAP_MAT)])
    return s3d.assembly("bank_chest_lunar_moonstone", *parts)
