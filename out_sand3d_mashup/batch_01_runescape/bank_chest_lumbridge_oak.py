"""Lumbridge oak bank chest with flat ironbound lid (1040x580x680mm)."""
import sand3d as s3d

BODY_MAT = ('oak', '#7C5633')
STRAP_MAT = ('steel', '#34383F')
LOCK_MAT = ('brass', '#D6AE48')


def build():
    parts = []
    # Four corner feet seated at z=0
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        ft = s3d.at(s3d.box("chest_foot_%d" % i, 110, 110, 60), x=sx * 440, y=sy * 210, z=0)
        parts.append(s3d.material(ft, *STRAP_MAT))
    body_raw = s3d.at(s3d.box("chest_body_raw", 1040, 580, 421), z=60)
    cavity = s3d.at(s3d.box("chest_cavity", 950, 490, 361), z=120)
    body = s3d.cut(body_raw, cavity)
    parts.append(s3d.material(body, *BODY_MAT))
    # Vertical reinforcing iron bands
    for i, bx in enumerate((-430, -174, 173, 430)):
        band = s3d.at(s3d.box("chest_band_%d" % i, 44, 600, 431), x=bx, z=58)
        parts.append(s3d.material(band, *STRAP_MAT))
    # Side lifting ring handles
    with s3d.facets(12):
        for i, sx in enumerate((-1, 1)):
            hdl = s3d.at(s3d.torus("side_handle_%d" % i, 120, 22), x=sx * 536, z=270, ry=90)
            parts.append(s3d.material(hdl, *STRAP_MAT))
    lid = s3d.at(s3d.chamfer(s3d.box("chest_lid", 1064, 604, 199), 14), z=481)
    parts.append(s3d.material(lid, *BODY_MAT))
    for i, bx in enumerate((-430, 430)):
        lstrap = s3d.at(s3d.box("lid_strap_%d" % i, 48, 616, 211), x=bx, z=479)
        parts.append(s3d.material(lstrap, *STRAP_MAT))
    # Front lock plate and padlock hasp
    plate = s3d.at(s3d.box("lock_plate", 150, 26, 180), y=-304, z=371)
    hasp = s3d.at(s3d.box("lock_hasp", 44, 34, 110), y=-314, z=431)
    parts.extend([s3d.material(plate, *LOCK_MAT), s3d.material(hasp, *STRAP_MAT)])
    return s3d.assembly("bank_chest_lumbridge_oak", *parts)
