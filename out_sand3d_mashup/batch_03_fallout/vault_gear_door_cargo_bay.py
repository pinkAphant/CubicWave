"""Extra-wide twin-piston cargo vault gear gate (3800x1100x3600mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7B76")
STEEL = ("painted_metal", "#4A5258")
YELLOW = ("painted_metal", "#C89D2A")
DARK = ("steel", "#26292E")
WARN = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold_slab", 3800, 1100, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_l", 360, 1100, 3420), *CONCRETE), x=-1720, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_r", 360, 1100, 3420), *CONCRETE), x=1720, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", 3800, 1100, 320), *CONCRETE), z=3280))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_l", 140, 24, 3080), *YELLOW), x=-1720, y=-556, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_r", 140, 24, 3080), *YELLOW), x=1720, y=-556, z=200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.gear("vault_cog_disc", 16, 108, 340, bore=0), *STEEL), y=170, z=1800, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub_ring", 725, 420), *YELLOW), y=210, z=1800, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_lock_cap", 414, 480), *DARK), y=240, z=1800, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_beacon", 140, 80, 90), *WARN), y=-570, z=3420))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_l", 140, 1728), *DARK), x=-1460, y=-430, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_r", 140, 1728), *DARK), x=1460, y=-430, z=180))
    return s3d.assembly("vault_gear_door_cargo_bay", *parts)
