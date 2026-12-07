"""Prototype Vault-88 brass-hub experimental gear bulkhead (3000x880x3000mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7B76")
STEEL = ("painted_metal", "#505A52")
YELLOW = ("painted_metal", "#CFA23A")
DARK = ("steel", "#26292E")
WARN = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold_slab", 3000, 880, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_l", 360, 880, 2820), *CONCRETE), x=-1320, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_r", 360, 880, 2820), *CONCRETE), x=1320, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", 3000, 880, 320), *CONCRETE), z=2680))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_l", 140, 24, 2480), *YELLOW), x=-1320, y=-446, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_r", 140, 24, 2480), *YELLOW), x=1320, y=-446, z=200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.gear("vault_cog_disc", 12, 100, 340, bore=0), *STEEL), y=170, z=1500, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub_ring", 504, 420), *YELLOW), y=210, z=1500, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_lock_cap", 288, 480), *DARK), y=240, z=1500, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_beacon", 140, 80, 90), *WARN), y=-460, z=2820))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_l", 140, 1440), *DARK), x=-1060, y=-320, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_r", 140, 1440), *DARK), x=1060, y=-320, z=180))
    return s3d.assembly("vault_gear_door_prototype_88", *parts)
