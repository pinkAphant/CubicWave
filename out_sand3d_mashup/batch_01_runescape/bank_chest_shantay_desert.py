"""Shantay Pass sun-bleached pine desert bank chest (980x560x660mm)."""
import sand3d as s3d

BODY_MAT = ('pine', '#B48B54')
STRAP_MAT = ('copper', '#9C5B34')
LOCK_MAT = ('brass', '#C99F44')


def build():
    parts = []
    # Four corner feet seated at z=0
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        ft = s3d.at(s3d.box("chest_foot_%d" % i, 110, 110, 60), x=sx * 410, y=sy * 200, z=0)
        parts.append(s3d.material(ft, *STRAP_MAT))
    body_raw = s3d.at(s3d.box("chest_body_raw", 980, 560, 409), z=60)
    cavity = s3d.at(s3d.box("chest_cavity", 890, 470, 349), z=120)
    body = s3d.cut(body_raw, cavity)
    parts.append(s3d.material(body, *BODY_MAT))
    # Vertical reinforcing iron bands
    for i, bx in enumerate((-400, -164, 163, 400)):
        band = s3d.at(s3d.box("chest_band_%d" % i, 44, 580, 419), x=bx, z=58)
        parts.append(s3d.material(band, *STRAP_MAT))
    # Side lifting ring handles
    with s3d.facets(12):
        for i, sx in enumerate((-1, 1)):
            hdl = s3d.at(s3d.torus("side_handle_%d" % i, 120, 22), x=sx * 506, z=264, ry=90)
            parts.append(s3d.material(hdl, *STRAP_MAT))
    lid = s3d.at(s3d.chamfer(s3d.box("chest_lid", 1004, 584, 191), 14), z=469)
    parts.append(s3d.material(lid, *BODY_MAT))
    for i, bx in enumerate((-400, 400)):
        lstrap = s3d.at(s3d.box("lid_strap_%d" % i, 48, 596, 203), x=bx, z=467)
        parts.append(s3d.material(lstrap, *STRAP_MAT))
    # Front lock plate and padlock hasp
    plate = s3d.at(s3d.box("lock_plate", 150, 26, 180), y=-294, z=359)
    hasp = s3d.at(s3d.box("lock_hasp", 44, 34, 110), y=-304, z=419)
    parts.extend([s3d.material(plate, *LOCK_MAT), s3d.material(hasp, *STRAP_MAT)])
    return s3d.assembly("bank_chest_shantay_desert", *parts)
