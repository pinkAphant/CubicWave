"""Clan Wars riveted steel military supply bank chest (1100x600x700mm)."""
import sand3d as s3d

BODY_MAT = ('steel', '#454B54')
STRAP_MAT = ('painted_metal', '#2C3038')
LOCK_MAT = ('brass', '#C8A044')


def build():
    parts = []
    # Four corner feet seated at z=0
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        ft = s3d.at(s3d.box("chest_foot_%d" % i, 110, 110, 60), x=sx * 470, y=sy * 220, z=0)
        parts.append(s3d.material(ft, *STRAP_MAT))
    body_raw = s3d.at(s3d.box("chest_body_raw", 1100, 600, 434), z=60)
    cavity = s3d.at(s3d.box("chest_cavity", 1010, 510, 374), z=120)
    body = s3d.cut(body_raw, cavity)
    parts.append(s3d.material(body, *BODY_MAT))
    # Vertical reinforcing iron bands
    for i, bx in enumerate((-460, -184, 183, 460)):
        band = s3d.at(s3d.box("chest_band_%d" % i, 44, 620, 444), x=bx, z=58)
        parts.append(s3d.material(band, *STRAP_MAT))
    # Side lifting ring handles
    with s3d.facets(12):
        for i, sx in enumerate((-1, 1)):
            hdl = s3d.at(s3d.torus("side_handle_%d" % i, 120, 22), x=sx * 566, z=277, ry=90)
            parts.append(s3d.material(hdl, *STRAP_MAT))
    lid = s3d.at(s3d.chamfer(s3d.box("chamfer_lid", 1116, 616, 206), 48), z=494)
    parts.append(s3d.material(lid, *BODY_MAT))
    crest = s3d.at(s3d.box("lid_crest", 960, 80, 26), z=700)
    parts.append(s3d.material(crest, *LOCK_MAT))
    # Front lock plate and padlock hasp
    plate = s3d.at(s3d.box("lock_plate", 150, 26, 180), y=-314, z=384)
    hasp = s3d.at(s3d.box("lock_hasp", 44, 34, 110), y=-324, z=444)
    parts.extend([s3d.material(plate, *LOCK_MAT), s3d.material(hasp, *STRAP_MAT)])
    return s3d.assembly("bank_chest_clan_wars", *parts)
