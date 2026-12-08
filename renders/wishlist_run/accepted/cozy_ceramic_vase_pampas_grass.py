"""Ribbed matte-cream ceramic floor vase holding five tall pampas grass plumes."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F0EBE0")
OAK = ("oak", "#D9C4A0")
FABRIC = ("fabric", "#E8DF00")

VASE_PROFILE = [
    (0, 0),
    (95, 0),
    (130, 120),
    (115, 240),
    (68, 340),
    (58, 420),
    (78, 460),
    (62, 460),
    (44, 420),
    (52, 340),
    (96, 240),
    (108, 120),
    (0, 16),
]


def build():
    parts = []
    with s3d.facets(8):
        vase = s3d.material(s3d.revolve("ribbed_ceramic_vase", s3d.poly(VASE_PROFILE)), *CERAMIC)
        parts.append(vase)

    # 5 tall pampas grass plumes radiating from the vase mouth
    plume_specs = [
        (0, 0, 780, 0, 0),
        (-45, 25, 720, -10, 8),
        (45, -20, 700, 10, -8),
        (-25, -45, 660, -8, -12),
        (30, 40, 640, 8, 12),
    ]
    for idx, (px, py, top_z, rx, ry) in enumerate(plume_specs):
        stem_h = top_z - 420
        with s3d.facets(6):
            stem = s3d.material(
                s3d.at(s3d.cylinder(f"pampas_stem_{idx}", 10, stem_h), x=px, y=py, z=420, rx=rx, ry=ry),
                *OAK,
            )
            plume = s3d.material(
                s3d.at(s3d.cone(f"pampas_plume_{idx}", 48, 140, d2=12), x=px, y=py, z=top_z - 140, rx=rx, ry=ry),
                *FABRIC,
            )
            parts.extend([stem, plume])

    return s3d.assembly("cozy_ceramic_vase_pampas_grass", *parts)
