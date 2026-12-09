"""Crimson Dragon Square Shield 620x150x740 mm seated at z=0."""
import sand3d as s3d

FACE_MAT = ('painted_metal', '#A81C24')
EMBLEM_MAT = ('brass', '#E2B44C')
RIM_MAT = ('steel', '#3A3F45')


def build():
    parts = []
    # Heraldic square-top shield face (620 x 48 x 740)
    face = s3d.at(s3d.box('shield_face', 620, 48, 740), y=10, z=0)
    parts.append(s3d.material(face, *FACE_MAT))

    # Brass winged dragon emblem centered on shield face
    emb_v = s3d.at(s3d.box('dragon_emb_v', 64, 24, 320), y=-24, z=210)
    emb_h = s3d.at(s3d.box('dragon_emb_h', 340, 24, 64), y=-24, z=380)
    emb_wl = s3d.at(s3d.box('dragon_wing_l', 120, 24, 180), x=-150, y=-24, z=340)
    emb_wr = s3d.at(s3d.box('dragon_wing_r', 120, 24, 180), x=150, y=-24, z=340)
    parts.extend([
        s3d.material(emb_v, *EMBLEM_MAT),
        s3d.material(emb_h, *EMBLEM_MAT),
        s3d.material(emb_wl, *EMBLEM_MAT),
        s3d.material(emb_wr, *EMBLEM_MAT),
    ])

    # Corner rivets
    with s3d.facets(6):
        for rx in (-270, 270):
            for rz in (40, 700):
                riv = s3d.at(s3d.cylinder(f'rivet_{rx}_{rz}', 28, 20), x=rx, y=-14, z=rz, rx=90)
                parts.append(s3d.material(riv, *RIM_MAT))

    # Rear leather grip handle
    grip = s3d.at(s3d.box('rear_grip', 40, 80, 160), y=55, z=290)
    parts.append(s3d.material(grip, *RIM_MAT))

    return s3d.assembly('rpg_shield_dragon_sq', *parts)
