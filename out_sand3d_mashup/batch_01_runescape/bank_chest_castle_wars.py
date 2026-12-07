"""Castle Wars gilded royal bank chest on lion-paw plinths (1160x640x780mm)."""
import sand3d as s3d

BODY_MAT = ('walnut', '#523222')
STRAP_MAT = ('brass', '#DFB442')
LOCK_MAT = ('light', '#FFE173')


def build():
    parts = []
    # Four corner feet seated at z=0
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        ft = s3d.at(s3d.box("chest_foot_%d" % i, 110, 110, 60), x=sx * 500, y=sy * 240, z=0)
        parts.append(s3d.material(ft, *STRAP_MAT))
    body_raw = s3d.at(s3d.box("chest_body_raw", 1160, 640, 483), z=60)
    cavity = s3d.at(s3d.box("chest_cavity", 1070, 550, 423), z=120)
    body = s3d.cut(body_raw, cavity)
    parts.append(s3d.material(body, *BODY_MAT))
    # Vertical reinforcing iron bands
    for i, bx in enumerate((-490, -194, 193, 490)):
        band = s3d.at(s3d.box("chest_band_%d" % i, 44, 660, 493), x=bx, z=58)
        parts.append(s3d.material(band, *STRAP_MAT))
    # Side lifting ring handles
    with s3d.facets(12):
        for i, sx in enumerate((-1, 1)):
            hdl = s3d.at(s3d.torus("side_handle_%d" % i, 120, 22), x=sx * 596, z=301, ry=90)
            parts.append(s3d.material(hdl, *STRAP_MAT))
    # Open hinged lid tilted back + stacked gold coin mound inside
    lid = s3d.at(s3d.chamfer(s3d.box("open_lid", 1176, 640, 110), 14), y=280, z=563, rx=68)
    parts.append(s3d.material(lid, *BODY_MAT))
    tray = s3d.at(s3d.box("coin_mound_base", 1050, 530, 160), z=403)
    parts.append(s3d.material(tray, *LOCK_MAT))
    with s3d.facets(12):
        for i, (cx, cy, ch) in enumerate(((-260, -80, 90), (-80, 60, 120), (110, -40, 110), (270, 50, 85), (0, -110, 100))):
            stk = s3d.at(s3d.cylinder("coin_stack_%d" % i, 84, ch), x=cx, y=cy, z=533)
            parts.append(s3d.material(stk, *STRAP_MAT))
    # Front lock plate and padlock hasp
    plate = s3d.at(s3d.box("lock_plate", 150, 26, 180), y=-334, z=433)
    hasp = s3d.at(s3d.box("lock_hasp", 44, 34, 110), y=-344, z=493)
    parts.extend([s3d.material(plate, *LOCK_MAT), s3d.material(hasp, *STRAP_MAT)])
    return s3d.assembly("bank_chest_castle_wars", *parts)
