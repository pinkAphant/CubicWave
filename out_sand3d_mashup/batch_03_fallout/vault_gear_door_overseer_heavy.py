"""Double-ring reinforced overseer bulkhead gear door (3400x1000x3400mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7B76")
STEEL = ("painted_metal", "#3E4A56")
YELLOW = ("painted_metal", "#C9A02E")
DARK = ("steel", "#26292E")
WARN = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold_slab", 3400, 1000, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_l", 360, 1000, 3220), *CONCRETE), x=-1520, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_r", 360, 1000, 3220), *CONCRETE), x=1520, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", 3400, 1000, 320), *CONCRETE), z=3080))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_l", 140, 24, 2880), *YELLOW), x=-1520, y=-506, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_r", 140, 24, 2880), *YELLOW), x=1520, y=-506, z=200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.gear("vault_cog_disc", 14, 105, 340, bore=0), *STEEL), y=170, z=1700, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub_ring", 617, 420), *YELLOW), y=210, z=1700, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_lock_cap", 352, 480), *DARK), y=240, z=1700, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_beacon", 140, 80, 90), *WARN), y=-520, z=3220))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_l", 140, 1632), *DARK), x=-1260, y=-380, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_r", 140, 1632), *DARK), x=1260, y=-380, z=180))
    return s3d.assembly("vault_gear_door_overseer_heavy", *parts)
