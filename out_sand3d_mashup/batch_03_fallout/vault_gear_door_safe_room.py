"""Miniature executive safe-room circular gear vault door (1800x620x1800mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7B76")
STEEL = ("painted_metal", "#2F4868")
YELLOW = ("painted_metal", "#D4AE38")
DARK = ("steel", "#26292E")
WARN = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold_slab", 1800, 620, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_l", 360, 620, 1620), *CONCRETE), x=-720, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_r", 360, 620, 1620), *CONCRETE), x=720, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", 1800, 620, 320), *CONCRETE), z=1480))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_l", 140, 24, 1280), *YELLOW), x=-720, y=-316, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_r", 140, 24, 1280), *YELLOW), x=720, y=-316, z=200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.gear("vault_cog_disc", 10, 74, 340, bore=0), *STEEL), y=170, z=900, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub_ring", 310, 420), *YELLOW), y=210, z=900, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_lock_cap", 177, 480), *DARK), y=240, z=900, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_beacon", 140, 80, 90), *WARN), y=-330, z=1620))
    return s3d.assembly("vault_gear_door_safe_room", *parts)
