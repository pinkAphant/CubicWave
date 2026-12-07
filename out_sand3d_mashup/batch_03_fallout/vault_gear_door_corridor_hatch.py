"""Compact subterranean corridor iris gear blast hatch (2200x700x2200mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7B76")
STEEL = ("painted_metal", "#565E64")
YELLOW = ("painted_metal", "#D2A836")
DARK = ("steel", "#26292E")
WARN = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold_slab", 2200, 700, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_l", 360, 700, 2020), *CONCRETE), x=-920, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_r", 360, 700, 2020), *CONCRETE), x=920, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", 2200, 700, 320), *CONCRETE), z=1880))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_l", 140, 24, 1680), *YELLOW), x=-920, y=-356, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_r", 140, 24, 1680), *YELLOW), x=920, y=-356, z=200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.gear("vault_cog_disc", 10, 88, 340, bore=0), *STEEL), y=170, z=1100, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub_ring", 369, 420), *YELLOW), y=210, z=1100, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_lock_cap", 211, 480), *DARK), y=240, z=1100, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_beacon", 140, 80, 90), *WARN), y=-370, z=2020))
    return s3d.assembly("vault_gear_door_corridor_hatch", *parts)
