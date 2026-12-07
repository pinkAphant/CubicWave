"""Burgh de Rott battered timber bank chest with heavy chains (1000x560x660mm)."""
import sand3d as s3d

BODY_MAT = ('bark', '#544030')
STRAP_MAT = ('steel', '#3C3A38')
LOCK_MAT = ('steel', '#585652')


def build():
    parts = []
    # Four corner feet seated at z=0
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        ft = s3d.at(s3d.box("chest_foot_%d" % i, 110, 110, 60), x=sx * 420, y=sy * 200, z=0)
        parts.append(s3d.material(ft, *STRAP_MAT))
    body_raw = s3d.at(s3d.box("chest_body_raw", 1000, 560, 409), z=60)
    cavity = s3d.at(s3d.box("chest_cavity", 910, 470, 349), z=120)
    body = s3d.cut(body_raw, cavity)
    parts.append(s3d.material(body, *BODY_MAT))
    # Vertical reinforcing iron bands
    for i, bx in enumerate((-410, -167, 166, 410)):
        band = s3d.at(s3d.box("chest_band_%d" % i, 44, 580, 419), x=bx, z=58)
        parts.append(s3d.material(band, *STRAP_MAT))
    # Side lifting ring handles
    with s3d.facets(12):
        for i, sx in enumerate((-1, 1)):
            hdl = s3d.at(s3d.torus("side_handle_%d" % i, 120, 22), x=sx * 516, z=264, ry=90)
            parts.append(s3d.material(hdl, *STRAP_MAT))
    lid = s3d.at(s3d.chamfer(s3d.box("chest_lid", 1020, 580, 191), 16), z=469)
    parts.append(s3d.material(lid, *BODY_MAT))
    with s3d.facets(10):
        for i, cz in enumerate((180, 320, 460)):
            link = s3d.at(s3d.torus("chain_link_%d" % i, 86, 18), x=-220, y=-302, z=cz, rx=90)
            parts.append(s3d.material(link, *STRAP_MAT))
    # Front lock plate and padlock hasp
    plate = s3d.at(s3d.box("lock_plate", 150, 26, 180), y=-294, z=359)
    hasp = s3d.at(s3d.box("lock_hasp", 44, 34, 110), y=-304, z=419)
    parts.extend([s3d.material(plate, *LOCK_MAT), s3d.material(hasp, *STRAP_MAT)])
    return s3d.assembly("bank_chest_burgh_battered", *parts)
