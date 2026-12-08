"""Sporting crossbow resting on a padded gunsmith bench vise."""
import sand3d as s3d

PLASTIC = ("plastic", "#23262C")
STEEL = ("steel", "#585E66")
CHROME = ("chrome", "#D8DEE6")
RED = ("painted_metal", "#D42626")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Gunsmith bench vise seated at z=0
    vise_base = s3d.at(s3d.material(s3d.box("vise_base", 180, 160, 48), *RED), x=-120, z=0)
    vise_jaw = s3d.at(s3d.material(s3d.box("vise_jaw", 160, 48, 110), *RED), x=-120, y=-60, z=48)
    vise_pad = s3d.at(s3d.material(s3d.box("vise_pad", 150, 12, 90), *RUBBER), x=-120, y=-30, z=58)
    parts.extend([vise_base, vise_jaw, vise_pad])

    # Crossbow stock & rail resting on vise jaw at z=158
    stock = s3d.at(s3d.material(s3d.box("crossbow_stock", 260, 48, 56), *PLASTIC), x=-120, z=158)
    cheek_riser = s3d.at(s3d.material(s3d.box("cheek_riser", 120, 40, 24), *PLASTIC), x=-160, z=214)
    rail = s3d.at(s3d.material(s3d.box("crossbow_rail", 420, 44, 28), *PLASTIC), x=40, z=172)
    forend = s3d.at(s3d.material(s3d.box("crossbow_forend", 180, 48, 36), *PLASTIC), x=160, z=158)
    parts.extend([stock, cheek_riser, rail, forend])

    # Split steel limbs & chrome stirrup
    with s3d.facets(8):
        limb_l = s3d.at(s3d.material(s3d.box("split_limb_l", 22, 160, 16), *STEEL), x=240, y=110, z=172)
        limb_r = s3d.at(s3d.material(s3d.box("split_limb_r", 22, 160, 16), *STEEL), x=240, y=-110, z=172)
        stirrup = s3d.at(s3d.material(s3d.torus("chrome_stirrup", 76, 14), *CHROME), x=282, z=172, ry=90)
        parts.extend([limb_l, limb_r, stirrup])

    # Optic scope on rail
    with s3d.facets(8):
        scope = s3d.at(s3d.material(s3d.cylinder("optic_scope", 36, 160), *PLASTIC), x=-40, z=236, ry=90)
        mount_f = s3d.at(s3d.material(s3d.box("scope_mount_f", 20, 24, 36), *STEEL), x=20, z=200)
        mount_r = s3d.at(s3d.material(s3d.box("scope_mount_r", 20, 24, 36), *STEEL), x=-100, z=200)
        parts.extend([scope, mount_f, mount_r])

    return s3d.assembly("hobby_crossbow_target_stand", *parts)
