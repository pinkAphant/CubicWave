"""Raven-perch iron lamp post with violet lantern and mossy ivy collar."""
import sand3d as s3d

STEEL = ("steel", "#202328")
MOSS = ("moss", "#445E32")
VIOLET = ("light", "#B44CFF")
RAVEN = ("plastic", "#1A1C20")

HEIGHT = 2250


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("lamp_base", 380, 120), *STEEL), z=0)
        collar = s3d.at(s3d.material(s3d.cylinder("ivy_moss_collar", 220, 180), *MOSS), z=120)
        pole = s3d.at(s3d.material(s3d.cylinder("lamp_column", 90, 1720), *STEEL), z=300)
        parts.extend([base, collar, pole])

    # Overhanging gallows hook arm
    arm = s3d.at(s3d.material(s3d.box("gallows_hook_arm", 420, 44, 44), *STEEL), x=180, z=2020)
    hook_drop = s3d.at(s3d.material(s3d.box("gallows_hook_drop", 44, 44, 120), *STEEL), x=368, z=1920)
    parts.extend([arm, hook_drop])

    # Violet lantern cage
    with s3d.facets(6):
        lantern_glow = s3d.at(s3d.material(s3d.cylinder("violet_lantern_glow", 160, 220), *VIOLET), x=368, z=1720)
        lantern_cap = s3d.at(s3d.material(s3d.cone("lantern_cap", 220, 110, d2=40), *STEEL), x=368, z=1940)
        parts.extend([lantern_glow, lantern_cap])

    # Perched raven on the hook arm
    raven_body = s3d.at(s3d.material(s3d.box("raven_body", 110, 70, 90), *RAVEN), x=180, z=2064)
    raven_head = s3d.at(s3d.material(s3d.box("raven_head", 56, 56, 56), *RAVEN), x=220, z=2140)
    raven_beak = s3d.at(s3d.material(s3d.box("raven_beak", 36, 20, 20), *RAVEN), x=260, z=2160)
    parts.extend([raven_body, raven_head, raven_beak])

    return s3d.assembly("sd_spooky_streetlamp_crow_perch_lantern", *parts)
