"""Vertical elevator-lobby armored vault gear gate (2800x840x2800mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7B76")
STEEL = ("painted_metal", "#4D555E")
YELLOW = ("painted_metal", "#C9A238")
DARK = ("steel", "#26292E")
WARN = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold_slab", 2800, 840, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_l", 360, 840, 2620), *CONCRETE), x=-1220, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_r", 360, 840, 2620), *CONCRETE), x=1220, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", 2800, 840, 320), *CONCRETE), z=2480))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_l", 140, 24, 2280), *YELLOW), x=-1220, y=-426, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_r", 140, 24, 2280), *YELLOW), x=1220, y=-426, z=200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.gear("vault_cog_disc", 12, 98, 340, bore=0), *STEEL), y=170, z=1400, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub_ring", 493, 420), *YELLOW), y=210, z=1400, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_lock_cap", 282, 480), *DARK), y=240, z=1400, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_beacon", 140, 80, 90), *WARN), y=-440, z=2620))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_l", 140, 1344), *DARK), x=-960, y=-300, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_r", 140, 1344), *DARK), x=960, y=-300, z=180))
    return s3d.assembly("vault_gear_door_elevator_shaft", *parts)
