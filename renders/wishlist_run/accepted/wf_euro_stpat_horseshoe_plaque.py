"""Brass lucky horseshoe & shamrock wall plaque on walnut shield."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1D")
BRASS = ("brass", "#D6A84A")


def build():
    parts = []
    # Walnut shield mounting board seated at z=0
    shield = s3d.at(s3d.material(s3d.box("walnut_shield", 280, 24, 320), *WALNUT), y=12, z=0)
    parts.append(shield)

    # Forged brass U-shoe (open at top)
    shoe_bot = s3d.at(s3d.material(s3d.box("horseshoe_base", 180, 16, 24), *BRASS), y=-8, z=60)
    shoe_l = s3d.at(s3d.material(s3d.box("horseshoe_arm_l", 24, 16, 140), *BRASS), x=-78, y=-8, z=84)
    shoe_r = s3d.at(s3d.material(s3d.box("horseshoe_arm_r", 24, 16, 140), *BRASS), x=78, y=-8, z=84)
    parts.extend([shoe_bot, shoe_l, shoe_r])

    # 6 brass nail heads
    with s3d.facets(6):
        for i, (nx, nz) in enumerate(((-78, 100), (-78, 150), (-78, 200), (78, 100), (78, 150), (78, 200))):
            nail = s3d.at(s3d.material(s3d.cylinder(f"nail_head_{i}", 14, 10), *BRASS), x=nx, y=-16, z=nz, rx=90)
            parts.append(nail)

    # Central shamrock emblem
    with s3d.facets(6):
        for i, (sx, sz) in enumerate(((-22, 150), (22, 150), (0, 176))):
            lobe = s3d.at(s3d.material(s3d.sphere(f"shamrock_lobe_{i}", 36), *BRASS), x=sx, y=-16, z=sz)
            parts.append(lobe)
        stem = s3d.at(s3d.material(s3d.box("shamrock_stem", 12, 12, 48), *BRASS), y=-16, z=110)
        parts.append(stem)

    return s3d.assembly("wf_euro_stpat_horseshoe_plaque", *parts)
